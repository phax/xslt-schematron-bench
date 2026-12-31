#!/usr/bin/env python3
# Copyright (C) 2026 Philip Helger (www.helger.com)
# philip[at]helger[dot]com
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#         http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""The runner of xslt-schematron-bench (standard library only).

Commands:
  build [IMPL...]          build the drivers of the given (default: all) implementations
  run [options]            measure, check the results and write a results directory with report
  report RESULTS_DIR       write report.md and report.html of a results directory again
  merge DIR... [options]   combine results directories of separate runs into one with report
  expect IMPL [--workload] write the expected results with one implementation

Every measurement runs in a process of its own, one after the other. See README.md.
"""
import argparse
import datetime
import html
import json
import math
import os
import platform
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SVRL_NS = "{http://purl.oclc.org/dsdl/svrl}"

# A workload whose first pass takes longer than this (seconds per operation) is measured with
# fewer and shorter iterations, so that a slow implementation does not take hours.
SLOW_OPERATION_SECONDS = 1.0

STATUS_OK = "ok"
STATUS_WRONG = "wrong"
STATUS_ERROR = "error"
STATUS_TIMEOUT = "timeout"
STATUS_UNSUPPORTED = "unsupported"


def load_json(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def get_implementations():
    config = load_json("implementations.json")
    return config["builds"], config["implementations"]


def get_workloads():
    return load_json("workloads.json")["workloads"]


def get_label(impl):
    return impl.get("label", impl["name"])


def run_measured(command, timeout):
    """Runs a command from the repository root and returns (exit code, stdout, stderr, wall seconds,
    peak RSS in bytes); the exit code is None on a timeout. The peak RSS comes from wait4."""
    start = time.perf_counter()
    with tempfile.TemporaryFile("w+") as out, tempfile.TemporaryFile("w+") as err:
        process = subprocess.Popen(command, cwd=ROOT, stdout=out, stderr=err, text=True)
        deadline = start + timeout if timeout else None
        status = None
        usage = None
        while True:
            pid, status, usage = os.wait4(process.pid, os.WNOHANG)
            if pid != 0:
                break
            if deadline and time.perf_counter() > deadline:
                process.kill()
                os.wait4(process.pid, 0)
                process.returncode = -9
                out.seek(0)
                err.seek(0)
                return None, out.read(), err.read(), time.perf_counter() - start, 0
            time.sleep(0.005)
        wall = time.perf_counter() - start
        process.returncode = os.waitstatus_to_exitcode(status)
        out.seek(0)
        err.seek(0)
        rss = usage.ru_maxrss if sys.platform == "darwin" else usage.ru_maxrss * 1024
        return process.returncode, out.read(), err.read(), wall, rss


def get_program(impl, workload):
    if workload["kind"] == "xslt":
        return workload["program"]
    name = "schema.sch" if impl["schematron"] == "native" else "schema.xsl"
    return workload["schema"] + "/" + name


def read_ids_from_svrl(text):
    """The IDs of the failed assertions and successful reports of an SVRL document, in document
    order; a finding without ID counts as '(no id)'."""
    root = ET.fromstring(text)
    ids = []
    for element in root.iter():
        if element.tag in (SVRL_NS + "failed-assert", SVRL_NS + "successful-report"):
            ids.append(element.get("id") or "(no id)")
    return ids


def read_ids(impl, text):
    if impl["schematron"] == "native":
        return [line for line in text.splitlines() if line.strip()]
    return read_ids_from_svrl(text)


EMPTY_ELEMENT = re.compile(r"<([A-Za-z_][-A-Za-z0-9_.:]*)((?:\s[^<>]*)?)></\1>")
HTML5_DOCTYPE = re.compile(r"^<!DOCTYPE html>\r?\n?", re.IGNORECASE)
DOCTYPE = re.compile(r"<!DOCTYPE\s([^>]*)>\s*")
META_CHARSET = re.compile(r'<meta (?:http-equiv="Content-Type" content="text/html; ?charset=([^"]+)"|charset="([^"]+)")\s*/?>',
                          re.IGNORECASE)
HEX_CHAR_REF = re.compile(r"&#x([0-9A-Fa-f]+);")


def _canonical_xml(text):
    """The XML canonical form (C14N 2.0) of a serialised document, or None if it is no XML."""
    try:
        return ET.canonicalize(xml_data=text)
    except ET.ParseError:
        return None


def normalise_output(text):
    """The serialisation variants that count as the same result: for XML the canonical form (the
    order of attributes is implementation-dependent in XDM; empty elements, the XML
    declaration and the quotes of attributes are the serialiser's choice); for HTML the white space in
    and after the document type declaration, the form of the meta element with the encoding, a space
    before "/>" and hexadecimal or decimal character references."""
    if text.startswith("<?xml"):
        canonical = _canonical_xml(text)
        return canonical if canonical is not None else EMPTY_ELEMENT.sub(r"<\1\2/>", text)
    if text.startswith("<!DOCTYPE "):
        # White space inside the document type declaration and after it is the serialiser's choice
        text = DOCTYPE.sub(lambda m: "<!DOCTYPE " + " ".join(m.group(1).split()) + ">", text, count=1)
    if HTML5_DOCTYPE.search(text):
        text = HTML5_DOCTYPE.sub("<!DOCTYPE html>", text, count=1)
    if text.startswith("<!DOCTYPE ") or text.lower().startswith("<html"):
        # The form of the meta element with the encoding, a space before "/>", and character
        # references in hexadecimal or decimal are the serialiser's choice
        text = META_CHARSET.sub(lambda m: '<meta charset="' + (m.group(1) or m.group(2)).upper() + '">', text)
        text = text.replace(" />", "/>")
        text = HEX_CHAR_REF.sub(lambda m: "&#" + str(int(m.group(1), 16)) + ";", text)
    return text


def _is_json(text):
    return text.lstrip()[:1] in ("{", "[")


def check_results(impl, workload, result_dir):
    """Compares the results of the first pass with the expected ones. Returns (ok, detail)."""
    for index, expected_file in enumerate(workload["expected"]):
        actual_file = result_dir / (str(index) + ".out")
        if not actual_file.exists():
            return False, "no result for " + workload["inputs"][index]
        actual = actual_file.read_text(encoding="utf-8")
        expected = (ROOT / expected_file).read_text(encoding="utf-8")
        name = Path(workload["inputs"][index]).name
        if workload["kind"] == "xslt":
            if _is_json(expected):
                # The order of the entries of a map is implementation-dependent: compare the values
                try:
                    same = json.loads(actual) == json.loads(expected)
                except ValueError:
                    same = False
                if not same:
                    return False, name + ": JSON output differs"
            elif normalise_output(actual) != normalise_output(expected):
                return False, name + ": output differs (" + str(len(actual)) + " against " + str(len(expected)) + " characters)"
        else:
            try:
                actual_ids = sorted(read_ids(impl, actual))
            except ET.ParseError as ex:
                return False, name + ": no SVRL (" + str(ex) + ")"
            expected_ids = sorted(line for line in expected.splitlines() if line.strip())
            if actual_ids != expected_ids:
                missing = _multiset_difference(expected_ids, actual_ids)
                extra = _multiset_difference(actual_ids, expected_ids)
                return False, name + ": missing " + _summarise(missing) + ", extra " + _summarise(extra)
    return True, ""


def _multiset_difference(a, b):
    rest = list(b)
    out = []
    for item in a:
        if item in rest:
            rest.remove(item)
        else:
            out.append(item)
    return out


def _summarise(ids):
    if not ids:
        return "none"
    counts = {}
    for item in ids:
        counts[item] = counts.get(item, 0) + 1
    parts = [k + ("" if v == 1 else " x" + str(v)) for k, v in sorted(counts.items())]
    if len(parts) > 8:
        parts = parts[:8] + ["... (" + str(len(parts) - 8) + " more)"]
    return ", ".join(parts)


def build(args):
    builds, impls = get_implementations()
    wanted = args.impl or [impl["name"] for impl in impls]
    needed = []
    for impl in impls:
        if impl["name"] in wanted and impl["build"] not in needed:
            needed.append(impl["build"])
    for name in needed:
        print("Building " + name + ": " + " ".join(builds[name]["command"]), flush=True)
        code = subprocess.call(builds[name]["command"], cwd=ROOT)
        if code != 0:
            sys.exit("Build " + name + " failed with exit code " + str(code))


def _command_output(command):
    try:
        out = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=60)
        return (out.stdout + out.stderr).strip()
    except (OSError, subprocess.TimeoutExpired):
        return "unavailable"


def get_machine():
    machine = {"platform": platform.platform(), "machine": platform.machine(), "cpus": os.cpu_count()}
    if sys.platform == "darwin":
        machine["cpu"] = _command_output(["sysctl", "-n", "machdep.cpu.brand_string"])
        memory = _command_output(["sysctl", "-n", "hw.memsize"])
        if memory.isdigit():
            machine["memoryGiB"] = round(int(memory) / 1024 ** 3)
    else:
        try:
            for line in Path("/proc/cpuinfo").read_text().splitlines():
                if line.startswith("model name"):
                    machine["cpu"] = line.split(":", 1)[1].strip()
                    break
        except OSError:
            pass
    machine["java"] = _command_output(["java", "-version"]).splitlines()[0:2]
    machine["go"] = _command_output(["go", "version"])
    machine["rustc"] = _command_output(["rustc", "--version"])
    machine["python"] = platform.python_version()
    return machine


def _write_input_list(work_dir, workload):
    work_dir.mkdir(parents=True, exist_ok=True)
    path = work_dir / "inputs.txt"
    path.write_text("\n".join(str(ROOT / p) for p in workload["inputs"]) + "\n", encoding="utf-8")
    return path


def _driver_command(impl, workload, input_list, result_dir, extra, jvm_options=()):
    command = list(impl["command"])
    if jvm_options:
        command[1:1] = list(jvm_options)
    return command + ["--kind", workload["kind"], "--program", get_program(impl, workload),
                      "--inputs", str(input_list), "--result-dir", str(result_dir)] + extra


def _first_error_line(stderr):
    lines = [line for line in stderr.splitlines() if line.strip() and not line.startswith("SLF4J")]
    return lines[-1][:300] if lines else "no message"


def measure_cold(impl, workload, work_dir, runs, timeout, jvm_options=()):
    """Runs the driver with --cold the given number of times; the wall time of each process."""
    input_list = _write_input_list(work_dir, workload)
    walls = []
    report = None
    for run in range(runs):
        result_dir = work_dir / ("cold-" + str(run))
        code, stdout, stderr, wall, _ = run_measured(
            _driver_command(impl, workload, input_list, result_dir, ["--cold"], jvm_options), timeout)
        if code is None:
            return {"status": STATUS_TIMEOUT, "detail": "cold run longer than " + str(timeout) + " s"}
        if code != 0:
            return {"status": STATUS_ERROR, "detail": _first_error_line(stderr)}
        walls.append(wall * 1000)
        report = json.loads(stdout.strip().splitlines()[-1])
    ok, detail = check_results(impl, workload, work_dir / "cold-0")
    return {"status": STATUS_OK if ok else STATUS_WRONG, "detail": detail, "wallMs": walls,
            "compileMs": report["compileMs"], "firstPassMs": report["firstPassMs"]}


def measure_warm(impl, workload, work_dir, settings, timeout, first_pass_ms):
    input_list = _write_input_list(work_dir, workload)
    warmup, iterations, iteration_ms = settings["warmup"], settings["iterations"], settings["iterationMs"]
    reduced = False
    per_op_seconds = (first_pass_ms or 0) / 1000 / max(1, len(workload["inputs"]))
    if per_op_seconds > SLOW_OPERATION_SECONDS:
        # One round per iteration, one warm-up and three measured
        warmup, iterations, iteration_ms, reduced = 1, 3, 1, True
    result_dir = work_dir / "warm"
    code, stdout, stderr, wall, rss = run_measured(
        _driver_command(impl, workload, input_list, result_dir,
                        ["--warmup", str(warmup), "--iterations", str(iterations), "--iteration-ms", str(iteration_ms)]),
        timeout)
    if code is None:
        return {"status": STATUS_TIMEOUT, "detail": "warm run longer than " + str(timeout) + " s"}
    if code != 0:
        return {"status": STATUS_ERROR, "detail": _first_error_line(stderr)}
    report = json.loads(stdout.strip().splitlines()[-1])
    ok, detail = check_results(impl, workload, result_dir)
    values = report["msPerOp"]
    return {"status": STATUS_OK if ok else STATUS_WRONG, "detail": detail, "msPerOp": values,
            "mean": statistics.fmean(values), "stdev": statistics.stdev(values) if len(values) > 1 else 0.0,
            "warmupMsPerOp": report["warmupMsPerOp"], "compileMs": report["compileMs"],
            "firstPassMs": report["firstPassMs"], "peakRssMiB": round(rss / 1024 ** 2, 1),
            "reduced": reduced, "wallSeconds": round(wall, 1)}


def train_aot(impl, workloads, work_dir, timeout):
    """Creates the AOT cache of a JVM implementation with one cold run of its training workload."""
    training = next(w for w in workloads if w["id"] == "schematron/peppol-bis-ubl/examples")
    cache = work_dir / (impl["name"] + ".aot")
    input_list = _write_input_list(work_dir, training)
    code, _, stderr, _, _ = run_measured(
        _driver_command(impl, training, input_list, work_dir / "training", ["--cold"],
                        ["-XX:AOTCacheOutput=" + str(cache)]), timeout)
    if code != 0 or not cache.exists():
        print("  AOT training of " + impl["name"] + " failed: " + _first_error_line(stderr), flush=True)
        return None
    return cache


def run(args):
    _, impls = get_implementations()
    workloads = get_workloads()
    if args.impl:
        unknown = set(args.impl) - {impl["name"] for impl in impls}
        if unknown:
            sys.exit("Unknown implementations: " + ", ".join(sorted(unknown)))
        impls = [impl for impl in impls if impl["name"] in args.impl]
    if args.workload:
        workloads = [w for w in workloads if any(re.search(p, w["id"]) for p in args.workload)]
    if not workloads:
        sys.exit("No workload selected")
    settings = {"warmup": 5, "iterations": 5, "iterationMs": 1000, "coldRuns": 5}
    if args.quick:
        settings = {"warmup": 1, "iterations": 2, "iterationMs": 300, "coldRuns": 2}
    modes = args.mode.split(",")

    date = datetime.date.today().isoformat()
    out_dir = Path(args.out) if args.out else ROOT / "results" / (date + ("-" + args.label if args.label else ""))
    out_dir.mkdir(parents=True, exist_ok=True)
    work_root = Path(tempfile.mkdtemp(prefix="xsbench-"))

    versions = {}
    for impl in impls:
        code, stdout, stderr, _, _ = run_measured(list(impl["command"]) + ["--version"], 120)
        versions[impl["name"]] = stdout.strip().splitlines()[-1] if code == 0 and stdout.strip() else "unavailable"
    data = {"date": date, "started": datetime.datetime.now().isoformat(timespec="seconds"),
            "machine": get_machine(), "settings": settings, "modes": modes, "label": args.label,
            "implementations": [{"name": i["name"], "label": get_label(i), "language": i["language"],
                                 "version": versions[i["name"]], "schematron": i["schematron"]} for i in impls],
            "workloads": [{"id": w["id"], "kind": w["kind"], "inputs": len(w["inputs"])} for w in workloads],
            "results": {}}

    aot_caches = {}
    if "cold" in modes and not args.no_aot:
        for impl in impls:
            if impl.get("aot"):
                print("AOT training of " + impl["name"], flush=True)
                cache = train_aot(impl, get_workloads(), work_root, args.timeout)
                if cache:
                    aot_caches[impl["name"]] = cache

    total = sum(1 for w in workloads for i in impls if w["kind"] in i["kinds"])
    done = 0
    for workload in workloads:
        for impl in impls:
            key = workload["id"] + "|" + impl["name"]
            if workload["kind"] not in impl["kinds"]:
                data["results"][key] = {"status": STATUS_UNSUPPORTED}
                continue
            done += 1
            work_dir = work_root / impl["name"] / workload["id"].replace("/", "_")
            work_dir.mkdir(parents=True, exist_ok=True)
            entry = {}
            first_pass = None
            if "cold" in modes:
                entry["cold"] = measure_cold(impl, workload, work_dir, settings["coldRuns"], args.timeout)
                first_pass = entry["cold"].get("firstPassMs")
                if impl["name"] in aot_caches and entry["cold"]["status"] == STATUS_OK:
                    entry["coldAot"] = measure_cold(impl, workload, work_dir / "aot", settings["coldRuns"],
                                                    args.timeout, ["-XX:AOTCache=" + str(aot_caches[impl["name"]])])
            if "warm" in modes:
                cold_status = entry.get("cold", {}).get("status")
                if cold_status in (STATUS_ERROR, STATUS_TIMEOUT):
                    entry["warm"] = {"status": cold_status, "detail": entry["cold"]["detail"]}
                else:
                    entry["warm"] = measure_warm(impl, workload, work_dir, settings, args.timeout, first_pass)
            data["results"][key] = entry
            status = entry.get("warm", entry.get("cold", {}))
            shown = (_format_ms(status["mean"]) + " ms/op") if "mean" in status else status["status"]
            print("[" + str(done) + "/" + str(total) + "] " + workload["id"] + " " + impl["name"] + ": " + shown +
                  (" (" + status["detail"] + ")" if status.get("detail") else ""), flush=True)
            # Write as we go, so that an interrupted run keeps what it measured
            (out_dir / "results.json").write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
    data["finished"] = datetime.datetime.now().isoformat(timespec="seconds")
    (out_dir / "results.json").write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
    shutil.rmtree(work_root, ignore_errors=True)
    write_reports(out_dir, args.baseline)
    print("Report: " + str(out_dir / "report.md"))


def _format_ms(value):
    if value is None:
        return ""
    if value >= 100:
        return str(round(value))
    if value >= 10:
        return f"{value:.1f}"
    if value >= 1:
        return f"{value:.2f}"
    return f"{value:.3f}"


def _geomean(values):
    return math.exp(sum(math.log(v) for v in values) / len(values)) if values else None


def _find_baseline(out_dir, data):
    """The results directory of an earlier day to compare with over time: of the latest such day
    the one with the most implementations (a merged one rather than its parts), then the latest
    by name. Directories of the same day are never taken, as they are usually parts of one run."""
    best = None
    for path in (ROOT / "results").glob("*/results.json"):
        if path.parent == out_dir:
            continue
        other = json.loads(path.read_text(encoding="utf-8"))
        if other.get("date", "") >= data["date"]:
            continue
        rank = (other["date"], len(other.get("implementations", [])), path.parent.name)
        if best is None or rank > best[0]:
            best = (rank, path.parent)
    return best[1] if best else None


def _cell_value(entry, mode):
    part = entry.get(mode) if entry else None
    if not part:
        return None, None
    if part["status"] != STATUS_OK:
        return None, part["status"]
    if mode == "warm":
        return part["mean"], STATUS_OK
    return statistics.median(part["wallMs"]), STATUS_OK


def expand_aot(data):
    """The view of the reports: every JVM implementation with an AOT cache measurement gets a
    second implementation "<name>+aot" that has only the cold mode, so that the cold-start table
    compares it with all others."""
    impls = []
    aot = []
    results = dict(data["results"])
    for impl in data["implementations"]:
        impls.append(dict(impl, modes=["warm", "cold"]))
        if any("coldAot" in results.get(w["id"] + "|" + impl["name"], {}) for w in data["workloads"]):
            name = impl["name"] + "+aot"
            aot.append(dict(impl, name=name, label=impl["label"] + " (AOT cache)", modes=["cold"]))
            for workload in data["workloads"]:
                entry = results.get(workload["id"] + "|" + impl["name"], {})
                if entry.get("status") == STATUS_UNSUPPORTED:
                    results[workload["id"] + "|" + name] = entry
                elif "coldAot" in entry:
                    results[workload["id"] + "|" + name] = {"cold": entry["coldAot"]}
                elif "cold" in entry:
                    # The cold run failed, so there was no AOT run
                    results[workload["id"] + "|" + name] = {"cold": entry["cold"]}
    return dict(data, implementations=impls + aot, results=results)


def _impls_of(data, mode):
    return [impl for impl in data["implementations"] if mode in impl.get("modes", ["warm", "cold"])]


SUMMARY_COLUMNS = [("warm", "xslt", "Warm XSLT"), ("warm", "schematron", "Warm Schematron"),
                   ("cold", "xslt", "Cold XSLT"), ("cold", "schematron", "Cold Schematron")]


GROUP_LABELS = {"xslt": "Invoice XSLT", "docbook": "DocBook", "hl7": "HL7 CDA", "schematron": "Schematron"}


def _group_of(workload):
    """The group of a workload: the first segment of its ID."""
    return workload["id"].split("/")[0]


def _groups_of(data):
    groups = []
    for workload in data["workloads"]:
        if _group_of(workload) not in groups:
            groups.append(_group_of(workload))
    return groups


def _summarise_over(data, mode, selected):
    """The geometric mean of the factor to the fastest implementation and the pass counts per
    implementation, over the workloads for which selected (workload) is true."""
    impls = [i["name"] for i in _impls_of(data, mode)]
    per_impl = {name: [] for name in impls}
    counts = {name: {"ok": 0, "total": 0} for name in impls}
    for workload in data["workloads"]:
        if not selected(workload):
            continue
        values = {}
        for name in impls:
            entry = data["results"].get(workload["id"] + "|" + name, {})
            if entry.get("status") == STATUS_UNSUPPORTED or mode not in entry:
                continue
            counts[name]["total"] += 1
            value, status = _cell_value(entry, mode)
            if status == STATUS_OK:
                counts[name]["ok"] += 1
                values[name] = value
        if values:
            fastest = min(values.values())
            for name, value in values.items():
                per_impl[name].append(value / fastest)
    return {name: {"geomeanFactor": _geomean(per_impl[name]), **counts[name]} for name in impls}


def summarise(data):
    """Per mode, kind of workload and implementation: the geometric mean of the factor to the
    fastest implementation over the workloads it passed, plus pass counts; the same per mode and
    group under the keys ("group", mode, group)."""
    summary = {}
    for mode, kind, _ in SUMMARY_COLUMNS:
        summary[(mode, kind)] = _summarise_over(data, mode, lambda w, k=kind: w["kind"] == k)
    for mode in ("warm", "cold"):
        for group in _groups_of(data):
            summary[("group", mode, group)] = _summarise_over(data, mode, lambda w, g=group: _group_of(w) == g)
    return summary


def _group_columns(data, summary):
    """The columns of the summary by group: (key, title) per mode and group with results, only if
    there is more than one group of a kind."""
    groups = _groups_of(data)
    kinds = {}
    for workload in data["workloads"]:
        kinds.setdefault(workload["kind"], set()).add(_group_of(workload))
    if all(len(g) < 2 for g in kinds.values()):
        return []
    return [(("group", mode, group), mode.capitalize() + " " + GROUP_LABELS.get(group, group))
            for mode in ("warm", "cold") for group in groups
            if any(x["total"] for x in summary[("group", mode, group)].values())]


def _summary_cell(x):
    if not x or not x["total"]:
        return "-"
    factor = f"{x['geomeanFactor']:.2f}" if x["geomeanFactor"] else "-"
    return factor + " (" + str(x["ok"]) + "/" + str(x["total"]) + ")"


def _status_mark(status):
    return {STATUS_WRONG: "WRONG", STATUS_ERROR: "ERROR", STATUS_TIMEOUT: "TIMEOUT", STATUS_UNSUPPORTED: "-"}.get(status, status)


def write_reports(out_dir, baseline_arg=None):
    data = json.loads((out_dir / "results.json").read_text(encoding="utf-8"))
    baseline_dir = Path(baseline_arg) if baseline_arg else _find_baseline(out_dir, data)
    baseline = None
    if baseline_dir and (baseline_dir / "results.json").exists():
        baseline = json.loads((baseline_dir / "results.json").read_text(encoding="utf-8"))
    data = expand_aot(data)
    summary = summarise(data)
    (out_dir / "report.md").write_text(render_markdown(data, summary, baseline, baseline_dir), encoding="utf-8")
    (out_dir / "report.html").write_text(render_html(data, summary, baseline, baseline_dir), encoding="utf-8")


def _rows(data, mode):
    """Per workload: [(impl, value or None, status, detail)] for one mode."""
    rows = []
    for workload in data["workloads"]:
        cells = []
        for impl in _impls_of(data, mode):
            entry = data["results"].get(workload["id"] + "|" + impl["name"], {})
            if entry.get("status") == STATUS_UNSUPPORTED:
                cells.append((impl["name"], None, STATUS_UNSUPPORTED, ""))
                continue
            if mode not in entry:
                cells.append((impl["name"], None, None, ""))
                continue
            value, status = _cell_value(entry, mode)
            cells.append((impl["name"], value, status, entry[mode].get("detail", "")))
        rows.append((workload, cells))
    return rows


def _baseline_value(baseline, workload_id, impl_name, mode):
    if not baseline:
        return None
    entry = baseline["results"].get(workload_id + "|" + impl_name)
    value, status = _cell_value(entry, mode) if entry else (None, None)
    return value if status == STATUS_OK else None


MODE_TITLES = {
    "warm": ("Warm (server case)", "Milliseconds per operation after the warm-up, mean of the measurement iterations; "
                                    "in brackets the factor to the fastest (1.00 = fastest)."),
    "cold": ("Cold start", "Wall time in milliseconds of a new process that compiles the program and runs every input of the "
                           "workload once (median of the runs); in brackets the factor to the fastest. "
                           "\"(AOT cache)\": the JVM with a JDK 25 AOT cache, trained once on the Peppol examples."),
}


def render_markdown(data, summary, baseline, baseline_dir):
    impls = data["implementations"]
    lines = ["# xslt-schematron-bench results " + data["date"] + (" (" + data["label"] + ")" if data.get("label") else ""), ""]
    machine = data["machine"]
    lines.append("Machine: " + str(machine.get("cpu", machine["machine"])) + ", " + str(machine.get("cpus")) + " CPUs, " +
                 str(machine.get("memoryGiB", "?")) + " GiB, " + machine["platform"] + ".")
    lines.append("Runtimes: " + "; ".join(str(x) for x in [" ".join(machine["java"]), machine["go"], machine["rustc"]]) + ".")
    settings = data["settings"]
    lines.append("Settings: " + str(settings["warmup"]) + " warm-up and " + str(settings["iterations"]) + " measurement iterations of at least " +
                 str(settings["iterationMs"]) + " ms, " + str(settings["coldRuns"]) + " cold runs per workload; run from " +
                 data["started"] + " to " + data.get("finished", "(interrupted)") + ".")
    lines.append("")
    lines.append("| Implementation | Language | Version | Schematron |")
    lines.append("|---|---|---|---|")
    for impl in _impls_of(data, "warm"):
        lines.append("| " + impl["label"] + " | " + impl["language"] + " | " + impl["version"] + " | " +
                     ("native" if impl["schematron"] == "native" else "SchXslt2 XSLT") + " |")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("Geometric mean of the factor to the fastest implementation, over the workloads an implementation passed "
                 "(1.00 = always the fastest), and the workloads passed of those run.")
    lines.append("")
    columns = [c for c in SUMMARY_COLUMNS if any(x["total"] for x in summary[c[:2]].values())]
    modes = [m for m in ("warm", "cold") if any(c[0] == m for c in columns)]
    lines.append("| Implementation | " + " | ".join(c[2] for c in columns) + " |")
    lines.append("|---|" + "---:|" * len(columns))
    for impl in impls:
        cells = [_summary_cell(summary[column[:2]].get(impl["name"])) for column in columns]
        lines.append("| " + impl["label"] + " | " + " | ".join(cells) + " |")
    lines.append("")
    lines.append("A geometric mean only compares implementations over the same workloads where they passed the same ones "
                 "(in brackets: passed of run); the tables below give every workload.")
    group_columns = _group_columns(data, summary)
    if group_columns:
        lines += ["", "### By group", "", "The same geometric means per group of workloads.", ""]
        lines.append("| Implementation | " + " | ".join(title for _, title in group_columns) + " |")
        lines.append("|---|" + "---:|" * len(group_columns))
        for impl in impls:
            cells = [_summary_cell(summary[key].get(impl["name"])) for key, _ in group_columns]
            if any(c != "-" for c in cells):
                lines.append("| " + impl["label"] + " | " + " | ".join(cells) + " |")
    for mode in modes:
        title, text = MODE_TITLES[mode]
        lines += ["", "## " + title, "", text, ""]
        mode_impls = _impls_of(data, mode)
        lines.append("| Workload | Inputs | " + " | ".join(i["label"] for i in mode_impls) + " |")
        lines.append("|---|---:|" + "---:|" * len(mode_impls))
        problems = []
        for workload, cells in _rows(data, mode):
            values = [v for _, v, s, _ in cells if s == STATUS_OK]
            fastest = min(values) if values else None
            row = []
            for name, value, status, detail in cells:
                if status == STATUS_OK:
                    text_cell = _format_ms(value) + " (" + f"{value / fastest:.2f}" + ")"
                    if value == fastest:
                        text_cell = "**" + text_cell + "**"
                    row.append(text_cell)
                elif status is None:
                    row.append("")
                else:
                    row.append(_status_mark(status))
                    if status != STATUS_UNSUPPORTED:
                        problems.append("`" + workload["id"] + "` " + name + ": " + _status_mark(status) +
                                        (" - " + detail if detail else ""))
            lines.append("| `" + workload["id"] + "` | " + str(workload["inputs"]) + " | " + " | ".join(row) + " |")
        if problems:
            lines += ["", "Not passed:", ""] + ["* " + p for p in problems]
    if "warm" in modes:
        lines += ["", "## Peak memory (warm process)", "", "Peak resident set size in MiB of the warm measurement process.", ""]
        warm_impls = _impls_of(data, "warm")
        lines.append("| Workload | " + " | ".join(i["label"] for i in warm_impls) + " |")
        lines.append("|---|" + "---:|" * len(warm_impls))
        for workload in data["workloads"]:
            row = []
            for impl in warm_impls:
                warm = data["results"].get(workload["id"] + "|" + impl["name"], {}).get("warm", {})
                row.append(str(warm["peakRssMiB"]) if warm.get("status") == STATUS_OK else "")
            lines.append("| `" + workload["id"] + "` | " + " | ".join(row) + " |")
    if baseline:
        lines += ["", "## Change since " + baseline["date"] + " (" + baseline_dir.name + ")", "",
                  "Warm milliseconds per operation, then and now, for the implementations and workloads in both runs; "
                  "changes below 10 % are left out.", ""]
        lines.append("| Workload | Implementation | Then | Now | Change |")
        lines.append("|---|---|---:|---:|---:|")
        changed = 0
        for workload in data["workloads"]:
            for impl in _impls_of(data, "warm"):
                now, status = _cell_value(data["results"].get(workload["id"] + "|" + impl["name"]), "warm")
                then = _baseline_value(baseline, workload["id"], impl["name"], "warm")
                if status == STATUS_OK and then:
                    change = now / then - 1
                    if abs(change) >= 0.10:
                        changed += 1
                        lines.append("| `" + workload["id"] + "` | " + impl["label"] + " | " + _format_ms(then) + " | " +
                                     _format_ms(now) + " | " + f"{change * 100:+.0f} %" + " |")
        if not changed:
            lines.append("| (no change of 10 % or more) | | | | |")
    lines.append("")
    return "\n".join(lines)


def _heat(factor):
    """A background colour for a factor to the fastest: green for the fastest, towards red."""
    if factor is None:
        return "#f3f3f3"
    t = min(1.0, math.log(factor) / math.log(10)) if factor > 1 else 0.0
    red = int(220 * t + 35 * (1 - t))
    green = int(160 * (1 - t) + 60 * t)
    return f"rgba({red},{green},80,{0.18 + 0.35 * t:.2f})"


def render_html(data, summary, baseline, baseline_dir):
    impls = data["implementations"]
    e = html.escape
    out = ["<!DOCTYPE html>", "<html lang=\"en\"><head><meta charset=\"UTF-8\">",
           "<title>xslt-schematron-bench " + e(data["date"]) + "</title>",
           "<style>body{font:14px/1.45 system-ui,-apple-system,sans-serif;margin:2em auto;max-width:1200px;color:#222;padding:0 1em}"
           "table{border-collapse:collapse;margin:1em 0}th,td{padding:4px 9px;border-bottom:1px solid #e4e4e4;text-align:right;white-space:nowrap}"
           "th{background:#fafafa}td:first-child,th:first-child{text-align:left}code{font-size:12px}"
           ".bar{height:10px;background:#4a78c2;border-radius:2px}.small{color:#666;font-size:12px}"
           ".bad{color:#b00020;font-weight:600}.na{color:#aaa}</style></head><body>",
           "<h1>xslt-schematron-bench: " + e(data["date"]) + (" (" + e(data["label"]) + ")" if data.get("label") else "") + "</h1>"]
    machine = data["machine"]
    out.append("<p class=\"small\">" + e(str(machine.get("cpu", machine["machine"]))) + ", " + e(str(machine.get("cpus"))) + " CPUs, " +
               e(str(machine.get("memoryGiB", "?"))) + " GiB, " + e(machine["platform"]) + "<br>" +
               e(" ".join(machine["java"])) + "; " + e(machine["go"]) + "; " + e(machine["rustc"]) + "<br>Run " +
               e(data["started"]) + " to " + e(data.get("finished", "(interrupted)")) + "</p>")
    out.append("<table><tr><th>Implementation</th><th>Language</th><th>Version</th><th>Schematron</th></tr>")
    for impl in _impls_of(data, "warm"):
        out.append("<tr><td>" + e(impl["label"]) + "</td><td>" + e(impl["language"]) + "</td><td>" + e(impl["version"]) +
                   "</td><td>" + ("native" if impl["schematron"] == "native" else "SchXslt2 XSLT") + "</td></tr>")
    out.append("</table>")
    columns = [c for c in SUMMARY_COLUMNS if any(x["total"] for x in summary[c[:2]].values())]
    modes = [m for m in ("warm", "cold") if any(c[0] == m for c in columns)]
    out.append("<h2>Summary</h2><p>Geometric mean of the factor to the fastest implementation over the workloads passed "
               "(1.00 = always the fastest). Shorter bars are better.</p>")
    for column in columns:
        values = [(impl, summary[column[:2]][impl["name"]]) for impl in _impls_of(data, column[0])
                  if summary[column[:2]][impl["name"]]["total"]]
        top = max((x["geomeanFactor"] or 0) for _, x in values) or 1
        out.append("<h3>" + e(column[2]) + "</h3><table>")
        for impl, x in values:
            factor = x["geomeanFactor"]
            width = max(2, int(400 * factor / top)) if factor else 0
            out.append("<tr><td>" + e(impl["label"]) + "</td><td style=\"width:420px;text-align:left\"><div class=\"bar\" style=\"width:" +
                       str(width) + "px\"></div></td><td>" + (f"{factor:.2f}" if factor else "-") + "</td><td class=\"small\">" +
                       str(x["ok"]) + "/" + str(x["total"]) + " passed</td></tr>")
        out.append("</table>")
    group_columns = _group_columns(data, summary)
    if group_columns:
        out.append("<h3>By group</h3><table><tr><th>Implementation</th>" +
                   "".join("<th>" + e(title) + "</th>" for _, title in group_columns) + "</tr>")
        for impl in impls:
            cells = [_summary_cell(summary[key].get(impl["name"])) for key, _ in group_columns]
            if any(c != "-" for c in cells):
                out.append("<tr><td>" + e(impl["label"]) + "</td>" + "".join("<td>" + e(c) + "</td>" for c in cells) + "</tr>")
        out.append("</table>")
    for mode in modes:
        title, text = MODE_TITLES[mode]
        out.append("<h2>" + e(title) + "</h2><p>" + e(text) + "</p><table><tr><th>Workload</th><th>Inputs</th>" +
                   "".join("<th>" + e(i["label"]) + "</th>" for i in _impls_of(data, mode)) + "</tr>")
        for workload, cells in _rows(data, mode):
            values = [v for _, v, s, _ in cells if s == STATUS_OK]
            fastest = min(values) if values else None
            row = ["<tr><td><code>" + e(workload["id"]) + "</code></td><td>" + str(workload["inputs"]) + "</td>"]
            for name, value, status, detail in cells:
                if status == STATUS_OK:
                    factor = value / fastest
                    then = _baseline_value(baseline, workload["id"], name, mode)
                    trend = ""
                    if then:
                        change = value / then - 1
                        if abs(change) >= 0.10:
                            trend = " <span class=\"small\">" + f"{change * 100:+.0f}%" + "</span>"
                    row.append("<td style=\"background:" + _heat(factor) + "\" title=\"" + f"{factor:.2f}" + "x\">" +
                               _format_ms(value) + trend + "</td>")
                elif status == STATUS_UNSUPPORTED:
                    row.append("<td class=\"na\">-</td>")
                elif status is None:
                    row.append("<td></td>")
                else:
                    row.append("<td class=\"bad\" title=\"" + e(detail) + "\">" + _status_mark(status) + "</td>")
            out.append("".join(row) + "</tr>")
        out.append("</table>")
    if baseline:
        out.append("<p class=\"small\">Percentages: change of 10 % or more since " + e(baseline["date"]) + " (" +
                   e(baseline_dir.name) + ").</p>")
    out.append("<p class=\"small\">Hover a WRONG/ERROR cell for the reason. Raw data: results.json.</p></body></html>")
    return "\n".join(out) + "\n"


def expect(args):
    """Writes the expected results by running the given implementation once in cold mode: the IDs
    of the Schematron workloads (all of them, or those --workload selects), and the output of the
    XSLT workloads that --workload selects (never all of them: most come from the phoxtrot
    benchmark, which checks them against values computed in Java)."""
    _, impls = get_implementations()
    impl = next((i for i in impls if i["name"] == args.impl), None)
    if not impl:
        sys.exit("Unknown implementation " + args.impl)
    workloads = get_workloads()
    if args.workload:
        workloads = [w for w in workloads if any(re.search(p, w["id"]) for p in args.workload)]
    else:
        workloads = [w for w in workloads if w["kind"] == "schematron"]
    if not workloads:
        sys.exit("No workload selected")
    work_root = Path(tempfile.mkdtemp(prefix="xsbench-expect-"))
    for workload in workloads:
        work_dir = work_root / workload["id"].replace("/", "_")
        work_dir.mkdir(parents=True)
        input_list = _write_input_list(work_dir, workload)
        code, _, stderr, _, _ = run_measured(
            _driver_command(impl, workload, input_list, work_dir / "out", ["--cold"]), args.timeout)
        if code != 0:
            sys.exit(workload["id"] + ": " + _first_error_line(stderr))
        for index, expected in enumerate(workload["expected"]):
            output = (work_dir / "out" / (str(index) + ".out")).read_text(encoding="utf-8")
            target = ROOT / expected
            target.parent.mkdir(parents=True, exist_ok=True)
            if workload["kind"] == "schematron":
                target.write_text("".join(i + "\n" for i in sorted(read_ids(impl, output))), encoding="utf-8")
            else:
                target.write_text(output, encoding="utf-8")
        print(workload["id"] + ": written")
    shutil.rmtree(work_root, ignore_errors=True)


def merge(args):
    """Combine the results directories of separate runs (for example one per implementation) into
    one results directory and write its report. The runs must have the same settings and modes and
    must not measure the same implementation, unless --replace takes an implementation from the last
    run that has it (a repeated measurement); the machine of the first run is reported, and a
    different one is refused."""
    parts = []
    for name in args.results_dirs:
        path = Path(name).resolve() / "results.json"
        if not path.exists():
            sys.exit("No results.json in " + name)
        parts.append((path.parent, json.loads(path.read_text(encoding="utf-8"))))
    first = parts[0][1]
    for directory, part in parts[1:]:
        for key in ("settings", "modes"):
            if part[key] != first[key]:
                sys.exit("Different " + key + " in " + str(directory) + ": " + json.dumps(part[key]))
        machine = {k: v for k, v in part["machine"].items() if k in ("platform", "machine", "cpus", "cpu", "memoryGiB")}
        if machine != {k: v for k, v in first["machine"].items() if k in machine}:
            sys.exit("Different machine in " + str(directory))

    # Implementations and workloads in the order of the configuration files, unknown ones after them
    config_order = [impl["name"] for impl in get_implementations()[1]]
    workload_order = [w["id"] for w in get_workloads()]
    impls = {}
    workloads = {}
    results = {}
    for directory, part in parts:
        for impl in part["implementations"]:
            if impl["name"] in impls:
                if not args.replace:
                    sys.exit("Implementation " + impl["name"] + " is in more than one run (" + str(directory) +
                             "); --replace takes it from the last one")
                # The repeated measurement replaces every result of the implementation
                results = {k: v for k, v in results.items() if not k.endswith("|" + impl["name"])}
            impls[impl["name"]] = impl
        for workload in part["workloads"]:
            workloads.setdefault(workload["id"], workload)
        results.update(part["results"])

    def _order(names, order):
        return sorted(names, key=lambda n: (order.index(n) if n in order else len(order), n))

    impl_names = _order(impls, config_order)
    workload_ids = _order(workloads, workload_order)
    for workload_id in workload_ids:
        for name in impl_names:
            # A workload that a run did not contain is not "unsupported": its cell stays empty
            results.setdefault(workload_id + "|" + name, {})
    data = {"date": max(part["date"] for _, part in parts),
            "started": min(part["started"] for _, part in parts),
            "machine": first["machine"], "settings": first["settings"], "modes": first["modes"], "label": args.label,
            "implementations": [impls[n] for n in impl_names],
            "workloads": [workloads[w] for w in workload_ids],
            "results": results,
            "mergedFrom": [directory.name for directory, _ in parts]}
    if all("finished" in part for _, part in parts):
        data["finished"] = max(part["finished"] for _, part in parts)
    out_dir = Path(args.out) if args.out else ROOT / "results" / (data["date"] + ("-" + args.label if args.label else ""))
    if out_dir.resolve() in [directory for directory, _ in parts]:
        sys.exit("The merged directory must not be one of the merged ones: " + str(out_dir))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "results.json").write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
    write_reports(out_dir.resolve(), args.baseline)
    print("Report: " + str(out_dir / "report.md"))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p_build = sub.add_parser("build", help="build the drivers")
    p_build.add_argument("impl", nargs="*")
    p_run = sub.add_parser("run", help="measure and write a results directory")
    p_run.add_argument("--impl", action="append", help="implementation to run (repeatable; default: all)")
    p_run.add_argument("--workload", action="append", help="regular expression on the workload ID (repeatable)")
    p_run.add_argument("--mode", default="warm,cold", help="warm, cold or warm,cold (default)")
    p_run.add_argument("--quick", action="store_true", help="few short iterations, for a smoke test")
    p_run.add_argument("--no-aot", action="store_true", help="no cold-start variant with a JDK AOT cache")
    p_run.add_argument("--label", help="suffix of the results directory and title")
    p_run.add_argument("--out", help="results directory (default: results/<date>[-<label>])")
    p_run.add_argument("--baseline", help="results directory to compare with (default: the latest earlier one)")
    p_run.add_argument("--timeout", type=int, default=900, help="seconds per process (default 900)")
    p_report = sub.add_parser("report", help="write the reports of a results directory again")
    p_report.add_argument("results_dir")
    p_report.add_argument("--baseline")
    p_merge = sub.add_parser("merge", help="combine the results directories of separate runs into one")
    p_merge.add_argument("results_dirs", nargs="+")
    p_merge.add_argument("--replace", action="store_true",
                         help="take an implementation that several runs measured from the last of them")
    p_merge.add_argument("--label", default="merged", help="suffix of the results directory and title (default: merged)")
    p_merge.add_argument("--out", help="results directory (default: results/<date>-<label>)")
    p_merge.add_argument("--baseline", help="results directory to compare with (default: the best of the latest earlier day)")
    p_expect = sub.add_parser("expect", help="write the expected Schematron IDs with one implementation")
    p_expect.add_argument("impl")
    p_expect.add_argument("--workload", action="append",
                          help="regular expression on the workload ID (repeatable; default: all Schematron workloads)")
    p_expect.add_argument("--timeout", type=int, default=900)
    args = parser.parse_args()
    if args.command == "build":
        build(args)
    elif args.command == "run":
        run(args)
    elif args.command == "report":
        write_reports(Path(args.results_dir).resolve(), args.baseline)
    elif args.command == "merge":
        merge(args)
    else:
        expect(args)


if __name__ == "__main__":
    main()
