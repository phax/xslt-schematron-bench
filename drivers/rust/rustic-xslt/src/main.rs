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

//! The rustic-xslt driver of xslt-schematron-bench. rustic-xslt runs Schematron as the XSLT that
//! SchXslt2 compiled from it, so both kinds of workload are transformations. One operation:
//! `Stylesheet::transform_with_options` from the source text (it always parses the text, there is
//! no API for a parsed document), without a step limit.

use rust_xslt::{Diagnostic, Limits, Stylesheet, TransformOptions};
use std::fs;
use std::path::Path;
use std::process::ExitCode;
use xsbench_driver_common::{Engine, Input, Kind};

/// The crate version and the revision of Cargo.toml, reported as the version.
const RUSTIC_XSLT_VERSION: &str = "0.1.0 (db3565c)";

/// The `file:` URI of an absolute path; bytes outside the unreserved set are percent-encoded.
fn file_uri(path: &Path) -> String {
    let mut out = String::from("file://");
    for b in path.to_string_lossy().bytes() {
        if b.is_ascii_alphanumeric() || b"/-._~".contains(&b) {
            out.push(b as char);
        } else {
            out.push_str(&format!("%{b:02X}"));
        }
    }
    out
}

/// The path of a `file:` URI path part, with its percent-encoded bytes decoded.
fn percent_decode(text: &str) -> String {
    let bytes = text.as_bytes();
    let mut out = Vec::with_capacity(bytes.len());
    let mut i = 0;
    while i < bytes.len() {
        if bytes[i] == b'%' && i + 2 < bytes.len() {
            if let Ok(b) = u8::from_str_radix(&text[i + 1..i + 3], 16) {
                out.push(b);
                i += 3;
                continue;
            }
        }
        out.push(bytes[i]);
        i += 1;
    }
    String::from_utf8_lossy(&out).into_owned()
}

struct RusticXslt;

impl Engine for RusticXslt {
    type Program = Stylesheet;

    fn name(&self) -> &str {
        "rustic-xslt"
    }

    fn version(&self) -> String {
        RUSTIC_XSLT_VERSION.into()
    }

    fn supports(&self, _kind: Kind) -> bool {
        true
    }

    fn compile(&self, _kind: Kind, program: &Path) -> Result<Stylesheet, String> {
        let text = fs::read_to_string(program).map_err(|e| e.to_string())?;
        // The location of the stylesheet is the base of its imports and of the documents it reads
        let absolute = fs::canonicalize(program).map_err(|e| e.to_string())?;
        let base_uri = file_uri(&absolute);
        let resolver = |uri: &str| -> Result<String, Diagnostic> {
            let path = uri.strip_prefix("file://").unwrap_or(uri);
            fs::read_to_string(percent_decode(path))
                .map_err(|e| Diagnostic {
                    code: "XTSE0165".into(),
                    message: format!("{uri}: {e}"),
                    phase: "compile",
                    line: 0,
                    column: 0,
                })
        };
        Stylesheet::compile_with_base_uri_and_resolver(&text, &base_uri, &resolver).map_err(|e| e.to_string())
    }

    fn run(&self, program: &Stylesheet, input: &Input) -> Result<String, String> {
        let options = TransformOptions {
            limits: Limits {
                max_steps: u64::MAX,
                max_output_bytes: usize::MAX,
                max_temporary_bytes: usize::MAX,
                ..Limits::default()
            },
            source_uri: fs::canonicalize(&input.path).ok().map(|p| file_uri(&p)),
            ..TransformOptions::default()
        };
        program.transform_with_options(&input.text, &options).map_err(|e| e.to_string())
    }
}

fn main() -> ExitCode {
    xsbench_driver_common::main(&RusticXslt)
}
