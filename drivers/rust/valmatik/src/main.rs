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

//! The valmatik driver of xslt-schematron-bench. valmatik validates against the Schematron schema
//! itself (no XSLT), so it takes part in the Schematron workloads only. One operation:
//! `ValMatikPipeline::validate_xml_bytes` of the source text; the result is the ID of every
//! finding (failed assertions and successful reports), one per line, which the runner compares
//! with the IDs in the SVRL of the XSLT processors.

use std::path::Path;
use std::process::ExitCode;
use valmatik::ValMatikPipeline;
use xsbench_driver_common::{Engine, Input, Kind};

/// The crate version and the revision of Cargo.toml, reported as the version.
const VALMATIK_VERSION: &str = "1.1.1 (3280471)";

struct Valmatik;

impl Engine for Valmatik {
    type Program = ValMatikPipeline;

    fn name(&self) -> &str {
        "valmatik"
    }

    fn version(&self) -> String {
        VALMATIK_VERSION.into()
    }

    fn supports(&self, kind: Kind) -> bool {
        kind == Kind::Schematron
    }

    fn compile(&self, _kind: Kind, program: &Path) -> Result<ValMatikPipeline, String> {
        let mut pipeline = ValMatikPipeline::new("xslt-schematron-bench");
        pipeline.add_sch_file(program, "schema", "schema")?;
        Ok(pipeline)
    }

    fn run(&self, program: &ValMatikPipeline, input: &Input) -> Result<String, String> {
        let report = program.validate_xml_bytes(input.text.as_bytes())?;
        let mut out = String::new();
        for violation in &report.violations {
            out.push_str(&violation.id);
            out.push('\n');
        }
        Ok(out)
    }
}

fn main() -> ExitCode {
    xsbench_driver_common::main(&Valmatik)
}
