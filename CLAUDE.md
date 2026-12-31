# xslt-schematron-bench - notes for Claude

A fixed cross-language benchmark of XSLT processors and Schematron validators (README.md).

- Layout: `corpus/` (fixed files), `workloads.json` (the 46 workloads), `implementations.json` (drivers and builds),
  `drivers/{java,go,rust}` (one driver per implementation, protocol in `docs/DRIVERS.md`), `bench.py` (runner and
  reports, Python standard library only), `results/<date>[-label]/` (committed runs: `results.json`, `report.md`,
  `report.html`), `tools/generate_scaled.py` (the scaled UBL invoices).
- Never change a measured workload or corpus file: results must stay comparable over time. A changed workload gets a
  new ID in `workloads.json` (and new files).
- Expected results: the outputs of the first twelve XSLT cases come from the phoxtrot benchmark (checked there against
  values computed in Java); those of `text-report-*`, `html-page-*`, DocBook and HL7 from `bench.py expect saxon
  --workload <regex>` (accepted only if phoxtrot and at least one more processor give the same); Schematron
  `expected/*.ids` from `bench.py expect saxon`. Vendor stylesheets (DocBook, CDA) stay unchanged: what makes their
  output depend on the processor or the time is switched off by parameters in a wrapper stylesheet. Only add an accepted serialisation variant to
  `normalise_output` when the specification leaves the choice to the processor.
- Java 25 only for the JVM drivers (`j25`); Maven project `drivers/java` (modules `common`, `phoxtrot`, `saxon`,
  `dagny`; `target/driver.jar` with `target/lib`). Java code follows the phax style (Hungarian notation, `final`
  parameters, space before parentheses, no `String.format`).
- Pinned versions: `drivers/java/pom.xml` properties, `drivers/go/go.mod`, git revisions in
  `drivers/rust/*/Cargo.toml` plus the version constant in their `main.rs`. Update README "Implementations" with them.
- Measurements only on a quiet machine, and only after asking the user (they quieten it); never build while a
  run is going.
- Corpus licences are in NOTICE; keep it in sync when adding files.
- `bench.py merge` combines runs of single implementations (`--label <impl>-only`) into `results/<date>-merged/`;
  the comparison over time takes the earlier day's directory with the most implementations, never one of the same day.
- Commits and pushes to `main` are allowed (the owner's permission), without any assistant signature in the message.
- phoxtrot findings from this repo (bugs, missing features, performance) go into `../phoxtrot/docs/SUGGESTIONS.md`.
