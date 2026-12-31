// Copyright (C) 2026 Philip Helger (www.helger.com)
// philip[at]helger[dot]com
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//         http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

//! The command line and measurement loop that every Rust driver shares (protocol:
//! docs/DRIVERS.md). The inputs are read into memory first, then the program is compiled (timed),
//! then every input is run once and its result written to `<result-dir>/<index>.out` (the first
//! pass, timed). Without `--cold` the warm-up and measurement iterations follow: each runs whole
//! rounds over all inputs until it took at least the iteration time and records the milliseconds
//! per operation. The measurements are printed as one JSON object on stdout.

use std::fs;
use std::path::{Path, PathBuf};
use std::process::ExitCode;
use std::time::{Duration, Instant};

/// The kinds of workload.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Kind {
    Xslt,
    Schematron,
}

/// One input document: its text and its absolute path.
pub struct Input {
    pub text: String,
    pub path: PathBuf,
}

/// A processor measured by the benchmark.
pub trait Engine {
    /// The compiled program.
    type Program;

    fn name(&self) -> &str;
    fn version(&self) -> String;
    fn supports(&self, kind: Kind) -> bool;
    /// Compiles the program of a workload once.
    fn compile(&self, kind: Kind, program: &Path) -> Result<Self::Program, String>;
    /// One operation: parse the input from its text, transform or validate it and serialise the
    /// result into a string.
    fn run(&self, program: &Self::Program, input: &Input) -> Result<String, String>;
}

struct Args {
    kind: Kind,
    program: PathBuf,
    inputs: PathBuf,
    result_dir: PathBuf,
    warmup: usize,
    iterations: usize,
    iteration_ms: u64,
    cold: bool,
}

fn parse_args(args: &[String]) -> Result<Option<Args>, String> {
    let mut kind = None;
    let mut program = None;
    let mut inputs = None;
    let mut result_dir = None;
    let mut warmup = 5;
    let mut iterations = 5;
    let mut iteration_ms = 1000;
    let mut cold = false;
    let mut i = 0;
    let value = |i: usize| -> Result<String, String> {
        args.get(i + 1).cloned().ok_or_else(|| format!("Missing value of {}", args[i]))
    };
    while i < args.len() {
        match args[i].as_str() {
            "--version" => return Ok(None),
            "--cold" => cold = true,
            "--kind" => {
                kind = Some(match value(i)?.as_str() {
                    "xslt" => Kind::Xslt,
                    "schematron" => Kind::Schematron,
                    other => return Err(format!("Unknown kind '{other}'")),
                });
                i += 1;
            }
            "--program" => {
                program = Some(PathBuf::from(value(i)?));
                i += 1;
            }
            "--inputs" => {
                inputs = Some(PathBuf::from(value(i)?));
                i += 1;
            }
            "--result-dir" => {
                result_dir = Some(PathBuf::from(value(i)?));
                i += 1;
            }
            "--warmup" => {
                warmup = value(i)?.parse().map_err(|e| format!("--warmup: {e}"))?;
                i += 1;
            }
            "--iterations" => {
                iterations = value(i)?.parse().map_err(|e| format!("--iterations: {e}"))?;
                i += 1;
            }
            "--iteration-ms" => {
                iteration_ms = value(i)?.parse().map_err(|e| format!("--iteration-ms: {e}"))?;
                i += 1;
            }
            other => return Err(format!("Unknown argument '{other}'")),
        }
        i += 1;
    }
    Ok(Some(Args {
        kind: kind.ok_or("Missing argument --kind")?,
        program: program.ok_or("Missing argument --program")?,
        inputs: inputs.ok_or("Missing argument --inputs")?,
        result_dir: result_dir.ok_or("Missing argument --result-dir")?,
        warmup,
        iterations,
        iteration_ms,
        cold,
    }))
}

fn millis(d: Duration) -> f64 {
    d.as_nanos() as f64 / 1e6
}

fn json_string(s: &str) -> String {
    let mut out = String::from("\"");
    for c in s.chars() {
        match c {
            '"' | '\\' => {
                out.push('\\');
                out.push(c);
            }
            c if (c as u32) < 0x20 => out.push(' '),
            c => out.push(c),
        }
    }
    out.push('"');
    out
}

fn json_array<T: ToString>(values: &[T]) -> String {
    let parts: Vec<String> = values.iter().map(ToString::to_string).collect();
    format!("[{}]", parts.join(","))
}

/// Runs whole rounds over all inputs until at least the iteration time has passed.
fn run_iteration<E: Engine>(
    engine: &E,
    program: &E::Program,
    inputs: &[Input],
    iteration: Duration,
    sink: &mut u64,
) -> Result<(u64, Duration), String> {
    let start = Instant::now();
    let mut ops = 0u64;
    loop {
        for input in inputs {
            *sink += engine.run(program, input)?.len() as u64;
            ops += 1;
        }
        let elapsed = start.elapsed();
        if elapsed >= iteration {
            return Ok((ops, elapsed));
        }
    }
}

fn measure<E: Engine>(engine: &E, args: &Args) -> Result<String, String> {
    if !engine.supports(args.kind) {
        return Err(format!("{} does not support this kind of workload", engine.name()));
    }
    fs::create_dir_all(&args.result_dir).map_err(|e| e.to_string())?;
    let list = fs::read_to_string(&args.inputs).map_err(|e| format!("{}: {e}", args.inputs.display()))?;
    let mut inputs = Vec::new();
    for line in list.lines().map(str::trim).filter(|l| !l.is_empty()) {
        let path = fs::canonicalize(line).map_err(|e| format!("{line}: {e}"))?;
        let text = fs::read_to_string(&path).map_err(|e| format!("{line}: {e}"))?;
        inputs.push(Input { text, path });
    }
    if inputs.is_empty() {
        return Err("No inputs".into());
    }
    let program_path = fs::canonicalize(&args.program).map_err(|e| format!("{}: {e}", args.program.display()))?;

    let compile_start = Instant::now();
    let program = engine.compile(args.kind, &program_path)?;
    let compile_time = compile_start.elapsed();

    let first_start = Instant::now();
    let mut results = Vec::with_capacity(inputs.len());
    for input in &inputs {
        results.push(engine.run(&program, input)?);
    }
    let first_time = first_start.elapsed();
    for (i, result) in results.iter().enumerate() {
        fs::write(args.result_dir.join(format!("{i}.out")), result).map_err(|e| e.to_string())?;
    }

    let mut warmup = Vec::new();
    let mut measured = Vec::new();
    let mut ops_per_iteration = Vec::new();
    let mut sink = 0u64;
    if !args.cold {
        let iteration = Duration::from_millis(args.iteration_ms);
        for _ in 0..args.warmup {
            let (ops, elapsed) = run_iteration(engine, &program, &inputs, iteration, &mut sink)?;
            warmup.push(millis(elapsed) / ops as f64);
        }
        for _ in 0..args.iterations {
            let (ops, elapsed) = run_iteration(engine, &program, &inputs, iteration, &mut sink)?;
            measured.push(millis(elapsed) / ops as f64);
            ops_per_iteration.push(ops);
        }
    }
    Ok(format!(
        "{{\"engine\":{},\"version\":{},\"runtime\":{},\"inputs\":{},\"compileMs\":{},\"firstPassMs\":{},\"warmupMsPerOp\":{},\"msPerOp\":{},\"opsPerIteration\":{},\"sink\":{}}}",
        json_string(engine.name()),
        json_string(&engine.version()),
        json_string(concat!("Rust (rustc ", env!("XSBENCH_RUSTC_VERSION"), ")")),
        inputs.len(),
        millis(compile_time),
        millis(first_time),
        json_array(&warmup),
        json_array(&measured),
        json_array(&ops_per_iteration),
        sink
    ))
}

/// Runs the driver for a processor: exit code 0 on success, 2 on a wrong command line and 3 if
/// compiling or running fails (the message goes to stderr).
pub fn main<E: Engine>(engine: &E) -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    match parse_args(&args) {
        Ok(None) => {
            println!("{}", engine.version());
            ExitCode::SUCCESS
        }
        Ok(Some(args)) => match measure(engine, &args) {
            Ok(json) => {
                println!("{json}");
                ExitCode::SUCCESS
            }
            Err(message) => {
                eprintln!("{message}");
                ExitCode::from(3)
            }
        },
        Err(message) => {
            eprintln!("Wrong command line: {message}");
            ExitCode::from(2)
        }
    }
}
