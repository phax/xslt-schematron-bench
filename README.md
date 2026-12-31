# xslt-schematron-bench

A fixed benchmark of XSLT processors and Schematron validators across languages.
Every implementation runs the same workloads on the same files through a small driver of its own, in a process of its own, one after the other.
The results are checked against expected results and written to a summary report (Markdown and HTML), which also shows the changes since the previous run.

The workloads and files never change once they are measured: a changed workload gets a new ID, so results stay comparable over time.

## Implementations

| Name | Language | Version (default) | XSLT | Schematron |
|---|---|---|---|---|
| [phoxtrot](https://github.com/phax/phoxtrot) | Java | 0.6.1 | yes | SchXslt2 XSLT |
| [Saxon-HE](https://www.saxonica.com/) | Java | 13.1 | yes | SchXslt2 XSLT |
| [Dagný](https://github.com/lyca/dagny) | Java | 1.0.0 | yes | SchXslt2 XSLT |
| [go-xslt](https://github.com/tim-riep/go-xslt) | Go | v0.6.0 | yes | SchXslt2 XSLT |
| [rustic-xslt](https://github.com/vivainio/rustic-xslt) | Rust | 0.1.0 (`db3565c`) | yes | SchXslt2 XSLT |
| [valmatik](https://github.com/valmatik/valmatik) | Rust | 1.1.1 (`3280471`) | no | native |

The versions are pinned in the driver builds:
`drivers/java/pom.xml` (properties `phoxtrot.version`, `saxon.version`, `dagny.version`), `drivers/go/go.mod` and `drivers/rust/*/Cargo.toml` (git revisions; also change the version constant in `main.rs`).

The XSLT processors run Schematron as the XSLT that SchXslt2 1.11.4 compiled from the schema once (`schema.xsl`, committed), so all of them run exactly the same stylesheet.
valmatik validates against the schema itself (`schema.sch`).

## Workloads

`workloads.json` lists the 46 workloads.

* XSLT (`corpus/xslt`): 16 stylesheets over a generated invoice of 1,000 and 10,000 lines.
  The stylesheets are:
  * `identity`, `identity-rule`
  * `dispatch` (template rules by name)
  * `keys`, `muenchian`, `grouping`, `sort`
  * `iterate` (`xsl:iterate`)
  * `recursion` (recursive functions)
  * `serialize-xml`, `serialize-html`, `serialize-json` (output methods)
  * `text-report-v1`, `text-report-v3` (a plain text report with fixed columns and a block per category, in XSLT 1.0 and in XSLT 3.0)
  * `html-page-v1`, `html-page-v3` (an HTML page with a table per category, in XSLT 1.0 and in XSLT 3.0)

  The first twelve stylesheets, the inputs and their expected outputs come from the benchmark of phoxtrot, where every output is checked against a value computed in Java.
  The expected outputs of the four others were written with Saxon-HE (`bench.py expect saxon --workload ...`) and are the same with phoxtrot, Dagný and go-xslt.
* DocBook (`corpus/docbook`): DocBook 5 to HTML with the DocBook XSL stylesheets 1.79.2 (XSLT 1.0) and with DocBook xslTNG 2.7.1 (XSLT 3.0), both unchanged, over six test documents of xslTNG (19 KB to 54 KB) and over one document with a large CALS table (1.2 MB).
  Small wrapper stylesheets set the parameters that make the output independent of the processor and of the time (consistent IDs, no Dublin Core and generator metadata) and the HTML version of DocBook XSL, whose default is implementation-defined.
* HL7 (`corpus/hl7`): seven C-CDA example documents (62 KB to 249 KB) to XHTML with the HL7 CDA stylesheet 4.1.0-beta.2 (XSLT 1.0), unchanged; the wrapper switches indentation off, since where indentation puts white space is up to the serialiser.

  The expected outputs of DocBook and HL7 were written with Saxon-HE; phoxtrot gives the same.
* Schematron (`corpus/schematron`):
  * three rule sets: CEN EN 16931 UBL and CII 1.3.17 (preprocessed, 982 and 810 assertions) and Peppol BIS Billing 3.1.0 (2026.11, 166 assertions);
  * their official example documents (19, 16 and 10);
  * generated UBL invoices of 10, 100 and 1,000 lines (`tools/generate_scaled.py`, from the Peppol base example), validated against EN 16931 UBL and Peppol BIS.

  Every tenth generated line states a wrong line amount, so line and total rules fire in proportion to the size.
  The expected results are the IDs of all failed assertions and successful reports per document (`expected/*.ids`, written with `bench.py expect saxon`).

One operation is the work of a server for one document that arrives as bytes: parse it, transform or validate it, and serialise the result into a string (SVRL for the XSLT processors; the list of findings for valmatik).
Compiling the program is done once and timed separately.

## Measurement

`bench.py run` measures every implementation on every workload it supports, in two modes:

* **Warm** (the server case): one process, 5 warm-up and 5 measurement iterations of at least one second, each running whole rounds over the inputs of the workload; reported is the mean of the milliseconds per operation of the measurement iterations.
  An implementation that takes more than one second per operation is measured with one warm-up and three measurement rounds instead.
* **Cold** (a new process per request): the wall time of a process that compiles the program and runs each input once, median of 5 runs.
  The JVM implementations are also measured with a JDK 25 AOT cache (`-XX:AOTCache`), trained once per implementation on the Peppol examples.

Each result is checked:

* XSLT: the output equals the expected one up to the choices the specifications leave to the processor.
  XML is compared in canonical form (C14N 2.0: attribute order, empty-element tags), JSON as parsed values, HTML up to the white space in and after the document type declaration, the form of the meta element with the encoding, a space before `/>` and hexadecimal or decimal character references.
* Schematron: the multiset of finding IDs equals the expected one.

A result that differs is `WRONG`, a failure `ERROR` (both with the reason in the report).
The report gives per workload the time and the factor to the fastest implementation, the geometric mean of these factors per implementation (XSLT and Schematron apart), the peak memory of the warm process, and the changes of 10 % or more since the previous results directory.

Fairness notes:

* The XSLT processors produce an SVRL document per validation; valmatik produces its findings directly.
  This is the difference between the two kinds of Schematron implementation, so it is measured as it is.
* The JVM drivers run with `-Xmx3g -Xss8m`, without further tuning.
* Stylesheets with a version below 2.0 run with XSLT 1.0 behaviour (XSLT 3.0 section 3.9) where the processor offers it: phoxtrot and Saxon-HE by default, go-xslt with `Features.BackwardsCompatible` (switched on in its driver on 2026-12-31; the go-xslt results of `muenchian` before that date are without it).
* rustic-xslt has no API for a parsed document, so every implementation parses in each operation.
* All drivers write the results of the first pass only; nothing else is written while timing.

## Usage

Requirements:

* Java 25 and Maven;
* Go 1.25 or later;
* Rust 1.88 or later (edition 2024);
* Python 3.10 or later (standard library only).

```
python3 bench.py build                 # build all drivers
python3 bench.py run                   # everything, about 1.5 hours; results/<date>/
python3 bench.py run --quick --impl phoxtrot --workload 'xslt/keys'   # a smoke test
python3 bench.py run --mode warm --label after-fix                    # results/<date>-after-fix/
python3 bench.py report results/<dir>  # write report.md and report.html again
python3 bench.py run --impl saxon --label saxon-only                  # one implementation at a time ...
python3 bench.py merge results/<date>-*-only                          # ... and one report: results/<date>-merged/
python3 bench.py merge --replace --label all results/<a> results/<b>   # <b> measured an implementation of <a> again
```

Run on a quiet machine: nothing else should run during a measurement.
A run of one implementation at a time leaves breaks for using the machine in between; `merge` combines such runs into one results directory, if they have the same settings, modes and machine and no implementation twice (with `--replace` the last run that measured an implementation gives all its results).
The `results` directory keeps the runs (`results.json`, `report.md`, `report.html`), so later runs report their changes.
The comparison is with the results directory of the latest earlier day that has the most implementations (`--baseline` chooses another one).

## Adding an implementation

Write a driver that follows `docs/DRIVERS.md` and add it to `implementations.json` (with its build).
The driver must not change the workloads: a processor that cannot run one reports an error, which the report shows.

## Licence

The code of this repository is licensed under the Apache License, Version 2.0.
The rule sets and documents of the corpus keep their own licences, see `NOTICE`.
