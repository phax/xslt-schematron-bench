# xslt-schematron-bench results 2026-12-31 (new-workloads-merged)

Machine: Apple M5, 10 CPUs, 24 GiB, macOS-27.2.1-arm64-arm-64bit-Mach-O.
Runtimes: openjdk version "25.0.5.1" 2026-11-17 LTS OpenJDK Runtime Environment Temurin-25.0.5.1+2 (build 25.0.5.1+2-LTS); go version go1.27.5 darwin/arm64; rustc 1.101.0 (4fe83d837 2026-12-22) (Homebrew).
Settings: 5 warm-up and 5 measurement iterations of at least 1000 ms, 5 cold runs per workload; run from 2026-12-31T16:49:37 to 2026-12-31T17:10:29.

| Implementation | Language | Version | Schematron |
|---|---|---|---|
| phoxtrot | Java | 0.6.1 | SchXslt2 XSLT |
| Saxon-HE | Java | 13.1 | SchXslt2 XSLT |
| Dagný | Java | 1.0.0 | SchXslt2 XSLT |
| go-xslt | Go | v0.6.0 | SchXslt2 XSLT |
| rustic-xslt | Rust | 0.1.0 (db3565c) | SchXslt2 XSLT |
| valmatik | Rust | 1.1.1 (3280471) | native |

## Summary

Geometric mean of the factor to the fastest implementation, over the workloads an implementation passed (1.00 = always the fastest), and the workloads passed of those run.

| Implementation | Warm XSLT | Cold XSLT |
|---|---:|---:|
| phoxtrot | 1.03 (13/13) | 4.95 (13/13) |
| Saxon-HE | 1.22 (13/13) | 6.90 (13/13) |
| Dagný | 1.10 (9/13) | 12.10 (9/13) |
| go-xslt | 1.18 (9/13) | 1.00 (9/13) |
| rustic-xslt | 10.61 (8/13) | 5.17 (8/13) |
| valmatik | - | - |
| phoxtrot (AOT cache) | - | 4.36 (13/13) |
| Saxon-HE (AOT cache) | - | 6.58 (13/13) |
| Dagný (AOT cache) | - | 10.21 (9/13) |

A geometric mean only compares implementations over the same workloads where they passed the same ones (in brackets: passed of run); the tables below give every workload.

### By group

The same geometric means per group of workloads.

| Implementation | Warm Invoice XSLT | Warm DocBook | Warm HL7 CDA | Cold Invoice XSLT | Cold DocBook | Cold HL7 CDA |
|---|---:|---:|---:|---:|---:|---:|
| phoxtrot | 1.02 (8/8) | 1.00 (4/4) | 1.24 (1/1) | 9.66 (8/8) | 1.01 (4/4) | 13.68 (1/1) |
| Saxon-HE | 1.13 (8/8) | 1.40 (4/4) | 1.24 (1/1) | 12.43 (8/8) | 1.66 (4/4) | 18.76 (1/1) |
| Dagný | 1.10 (8/8) | - (0/4) | 1.08 (1/1) | 11.32 (8/8) | - (0/4) | 20.61 (1/1) |
| go-xslt | 1.21 (8/8) | - (0/4) | 1.00 (1/1) | 1.00 (8/8) | - (0/4) | 1.00 (1/1) |
| rustic-xslt | 10.61 (8/8) | - (0/4) | - (0/1) | 5.17 (8/8) | - (0/4) | - (0/1) |
| phoxtrot (AOT cache) | - | - | - | 7.84 (8/8) | 1.06 (4/4) | 11.47 (1/1) |
| Saxon-HE (AOT cache) | - | - | - | 11.74 (8/8) | 1.61 (4/4) | 18.03 (1/1) |
| Dagný (AOT cache) | - | - | - | 9.47 (8/8) | - (0/4) | 18.69 (1/1) |

## Warm (server case)

Milliseconds per operation after the warm-up, mean of the measurement iterations; in brackets the factor to the fastest (1.00 = fastest).

| Workload | Inputs | phoxtrot | Saxon-HE | Dagný | go-xslt | rustic-xslt | valmatik |
|---|---:|---:|---:|---:|---:|---:|---:|
| `xslt/text-report-v1/1000` | 1 | **4.05 (1.00)** | 4.92 (1.22) | 4.26 (1.05) | 4.98 (1.23) | 49.4 (12.21) | - |
| `xslt/text-report-v1/10000` | 1 | **44.6 (1.00)** | 53.5 (1.20) | 54.3 (1.22) | 53.0 (1.19) | 3187 (71.48) | - |
| `xslt/text-report-v3/1000` | 1 | **7.46 (1.00)** | 7.91 (1.06) | 9.34 (1.25) | 11.8 (1.59) | 32.7 (4.39) | - |
| `xslt/text-report-v3/10000` | 1 | **82.7 (1.00)** | 82.8 (1.00) | 98.2 (1.19) | 120 (1.45) | 346 (4.18) | - |
| `xslt/html-page-v1/1000` | 1 | 4.78 (1.10) | 5.18 (1.19) | **4.35 (1.00)** | 5.23 (1.20) | 49.4 (11.37) | - |
| `xslt/html-page-v1/10000` | 1 | 56.4 (1.06) | 53.9 (1.01) | 56.4 (1.06) | **53.4 (1.00)** | 3350 (62.74) | - |
| `xslt/html-page-v3/1000` | 1 | **5.81 (1.00)** | 7.26 (1.25) | 5.98 (1.03) | 6.53 (1.12) | 23.1 (3.98) | - |
| `xslt/html-page-v3/10000` | 1 | 68.5 (1.01) | 76.2 (1.13) | 71.7 (1.06) | **67.7 (1.00)** | 240 (3.54) | - |
| `docbook/docbook-xsl/documents` | 6 | **5.15 (1.00)** | 6.48 (1.26) | WRONG | WRONG | ERROR | - |
| `docbook/docbook-xsl/large-table` | 1 | **2011 (1.00)** | 3078 (1.53) | ERROR | ERROR | ERROR | - |
| `docbook/xslTNG/documents` | 6 | **26.7 (1.00)** | 40.2 (1.50) | ERROR | ERROR | ERROR | - |
| `docbook/xslTNG/large-table` | 1 | **3412 (1.00)** | 4592 (1.35) | ERROR | ERROR | ERROR | - |
| `hl7/cda/documents` | 7 | 5.52 (1.24) | 5.53 (1.24) | 4.81 (1.08) | **4.44 (1.00)** | ERROR | - |

Not passed:

* `docbook/docbook-xsl/documents` dagny: WRONG - book.001.xml: output differs (47691 against 47610 characters)
* `docbook/docbook-xsl/documents` go-xslt: WRONG - book.001.xml: output differs (47830 against 47610 characters)
* `docbook/docbook-xsl/documents` rustic-xslt: ERROR - XTSE0165 (1:1): XML with DTD detected
* `docbook/docbook-xsl/large-table` dagny: ERROR - de.lyca.dagny.runtime.error.DynamicError: file:/Users/philip/dev/git/xslt-schematron-bench/corpus/docbook/docbook-xsl-1.79.2/common/table.xsl:444:11: [XTDE0640] Exceeded maximum template recursion depth (circular dependency detected)
* `docbook/docbook-xsl/large-table` go-xslt: ERROR - XPDY0130: err:XPDY0130: evaluation recursion too deep (possible non-terminating stylesheet)
* `docbook/docbook-xsl/large-table` rustic-xslt: ERROR - XTSE0165 (1:1): XML with DTD detected
* `docbook/xslTNG/documents` dagny: ERROR - de.lyca.dagny.runtime.error.StaticError: 1:8: [XPST0008] Variable $v:chunk-renumber-footnotes used in pattern is not declared as a global variable
* `docbook/xslTNG/documents` go-xslt: ERROR - XTDE3160: err:XTDE3160: pi-from-list() has visibility "private" and is not in the static context of xsl:evaluate
* `docbook/xslTNG/documents` rustic-xslt: ERROR - FODC0002 (0:0): the document could not be loaded: file:///Users/philip/dev/git/xslt-schematron-bench/corpus/docbook/xslTNG-2.7.1/xslt/modules/templates.xml
* `docbook/xslTNG/large-table` dagny: ERROR - de.lyca.dagny.runtime.error.StaticError: 1:8: [XPST0008] Variable $v:chunk-renumber-footnotes used in pattern is not declared as a global variable
* `docbook/xslTNG/large-table` go-xslt: ERROR - XTDE3160: err:XTDE3160: pi-from-list() has visibility "private" and is not in the static context of xsl:evaluate
* `docbook/xslTNG/large-table` rustic-xslt: ERROR - FODC0002 (0:0): the document could not be loaded: file:///Users/philip/dev/git/xslt-schematron-bench/corpus/docbook/xslTNG-2.7.1/xslt/modules/templates.xml
* `hl7/cda/documents` rustic-xslt: ERROR - FODC0002 (0:0): the document could not be loaded: file:///Users/philip/dev/git/xslt-schematron-bench/corpus/hl7/cda-4.1.0-beta.2/cda_l10n.xml

## Cold start

Wall time in milliseconds of a new process that compiles the program and runs every input of the workload once (median of the runs); in brackets the factor to the fastest. "(AOT cache)": the JVM with a JDK 25 AOT cache, trained once on the Peppol examples.

| Workload | Inputs | phoxtrot | Saxon-HE | Dagný | go-xslt | rustic-xslt | valmatik | phoxtrot (AOT cache) | Saxon-HE (AOT cache) | Dagný (AOT cache) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `xslt/text-report-v1/1000` | 1 | 270 (18.49) | 416 (28.47) | 334 (22.88) | **14.6 (1.00)** | 61.0 (4.17) | - | 194 (13.26) | 367 (25.11) | 248 (16.98) |
| `xslt/text-report-v1/10000` | 1 | 494 (7.01) | 600 (8.51) | 583 (8.26) | **70.5 (1.00)** | 3180 (45.09) | - | 421 (5.97) | 566 (8.02) | 525 (7.45) |
| `xslt/text-report-v3/1000` | 1 | 310 (11.43) | 441 (16.23) | 397 (14.62) | **27.1 (1.00)** | 46.3 (1.71) | - | 241 (8.88) | 410 (15.10) | 322 (11.86) |
| `xslt/text-report-v3/10000` | 1 | 569 (4.12) | 698 (5.05) | 726 (5.26) | **138 (1.00)** | 356 (2.58) | - | 501 (3.63) | 650 (4.71) | 690 (4.99) |
| `xslt/html-page-v1/1000` | 1 | 291 (13.74) | 419 (19.79) | 333 (15.73) | **21.2 (1.00)** | 61.6 (2.91) | - | 212 (9.99) | 394 (18.61) | 248 (11.71) |
| `xslt/html-page-v1/10000` | 1 | 547 (7.06) | 612 (7.91) | 599 (7.73) | **77.5 (1.00)** | 3276 (42.30) | - | 510 (6.59) | 600 (7.74) | 524 (6.76) |
| `xslt/html-page-v3/1000` | 1 | 326 (15.46) | 460 (21.84) | 423 (20.08) | **21.1 (1.00)** | 35.4 (1.68) | - | 257 (12.21) | 456 (21.63) | 308 (14.62) |
| `xslt/html-page-v3/10000` | 1 | 722 (8.27) | 734 (8.41) | 664 (7.61) | **87.3 (1.00)** | 260 (2.98) | - | 604 (6.93) | 705 (8.08) | 648 (7.43) |
| `docbook/docbook-xsl/documents` | 6 | **818 (1.00)** | 1657 (2.03) | WRONG | WRONG | ERROR | - | 826 (1.01) | 1490 (1.82) | WRONG |
| `docbook/docbook-xsl/large-table` | 1 | **3104 (1.00)** | 4852 (1.56) | ERROR | ERROR | ERROR | - | 3300 (1.06) | 4859 (1.57) | ERROR |
| `docbook/xslTNG/documents` | 6 | **1474 (1.00)** | 2236 (1.52) | ERROR | ERROR | ERROR | - | 1717 (1.16) | 2078 (1.41) | ERROR |
| `docbook/xslTNG/large-table` | 1 | 5447 (1.03) | 8290 (1.56) | ERROR | ERROR | ERROR | - | **5300 (1.00)** | 8814 (1.66) | ERROR |
| `hl7/cda/documents` | 7 | 684 (13.68) | 937 (18.76) | 1030 (20.61) | **50.0 (1.00)** | ERROR | - | 573 (11.47) | 901 (18.03) | 934 (18.69) |

Not passed:

* `docbook/docbook-xsl/documents` dagny: WRONG - book.001.xml: output differs (47691 against 47610 characters)
* `docbook/docbook-xsl/documents` go-xslt: WRONG - book.001.xml: output differs (47830 against 47610 characters)
* `docbook/docbook-xsl/documents` rustic-xslt: ERROR - XTSE0165 (1:1): XML with DTD detected
* `docbook/docbook-xsl/documents` dagny+aot: WRONG - book.001.xml: output differs (47691 against 47610 characters)
* `docbook/docbook-xsl/large-table` dagny: ERROR - de.lyca.dagny.runtime.error.DynamicError: file:/Users/philip/dev/git/xslt-schematron-bench/corpus/docbook/docbook-xsl-1.79.2/common/table.xsl:444:11: [XTDE0640] Exceeded maximum template recursion depth (circular dependency detected)
* `docbook/docbook-xsl/large-table` go-xslt: ERROR - XPDY0130: err:XPDY0130: evaluation recursion too deep (possible non-terminating stylesheet)
* `docbook/docbook-xsl/large-table` rustic-xslt: ERROR - XTSE0165 (1:1): XML with DTD detected
* `docbook/docbook-xsl/large-table` dagny+aot: ERROR - de.lyca.dagny.runtime.error.DynamicError: file:/Users/philip/dev/git/xslt-schematron-bench/corpus/docbook/docbook-xsl-1.79.2/common/table.xsl:444:11: [XTDE0640] Exceeded maximum template recursion depth (circular dependency detected)
* `docbook/xslTNG/documents` dagny: ERROR - de.lyca.dagny.runtime.error.StaticError: 1:8: [XPST0008] Variable $v:chunk-renumber-footnotes used in pattern is not declared as a global variable
* `docbook/xslTNG/documents` go-xslt: ERROR - XTDE3160: err:XTDE3160: pi-from-list() has visibility "private" and is not in the static context of xsl:evaluate
* `docbook/xslTNG/documents` rustic-xslt: ERROR - FODC0002 (0:0): the document could not be loaded: file:///Users/philip/dev/git/xslt-schematron-bench/corpus/docbook/xslTNG-2.7.1/xslt/modules/templates.xml
* `docbook/xslTNG/documents` dagny+aot: ERROR - de.lyca.dagny.runtime.error.StaticError: 1:8: [XPST0008] Variable $v:chunk-renumber-footnotes used in pattern is not declared as a global variable
* `docbook/xslTNG/large-table` dagny: ERROR - de.lyca.dagny.runtime.error.StaticError: 1:8: [XPST0008] Variable $v:chunk-renumber-footnotes used in pattern is not declared as a global variable
* `docbook/xslTNG/large-table` go-xslt: ERROR - XTDE3160: err:XTDE3160: pi-from-list() has visibility "private" and is not in the static context of xsl:evaluate
* `docbook/xslTNG/large-table` rustic-xslt: ERROR - FODC0002 (0:0): the document could not be loaded: file:///Users/philip/dev/git/xslt-schematron-bench/corpus/docbook/xslTNG-2.7.1/xslt/modules/templates.xml
* `docbook/xslTNG/large-table` dagny+aot: ERROR - de.lyca.dagny.runtime.error.StaticError: 1:8: [XPST0008] Variable $v:chunk-renumber-footnotes used in pattern is not declared as a global variable
* `hl7/cda/documents` rustic-xslt: ERROR - FODC0002 (0:0): the document could not be loaded: file:///Users/philip/dev/git/xslt-schematron-bench/corpus/hl7/cda-4.1.0-beta.2/cda_l10n.xml

## Peak memory (warm process)

Peak resident set size in MiB of the warm measurement process.

| Workload | phoxtrot | Saxon-HE | Dagný | go-xslt | rustic-xslt | valmatik |
|---|---:|---:|---:|---:|---:|---:|
| `xslt/text-report-v1/1000` | 417.1 | 360.3 | 363.0 | 34.3 | 278.7 |  |
| `xslt/text-report-v1/10000` | 984.4 | 451.9 | 713.7 | 133.9 | 142.4 |  |
| `xslt/text-report-v3/1000` | 432.0 | 441.0 | 446.3 | 33.2 | 11.2 |  |
| `xslt/text-report-v3/10000` | 1176.5 | 389.5 | 514.2 | 123.8 | 177.8 |  |
| `xslt/html-page-v1/1000` | 443.1 | 377.2 | 388.8 | 40.8 | 249.8 |  |
| `xslt/html-page-v1/10000` | 1144.9 | 417.1 | 608.2 | 181.5 | 142.2 |  |
| `xslt/html-page-v3/1000` | 482.1 | 442.9 | 377.1 | 40.5 | 11.8 |  |
| `xslt/html-page-v3/10000` | 1150.8 | 510.1 | 611.2 | 187.9 | 190.4 |  |
| `docbook/docbook-xsl/documents` | 483.3 | 701.5 |  |  |  |  |
| `docbook/docbook-xsl/large-table` | 1002.3 | 614.3 |  |  |  |  |
| `docbook/xslTNG/documents` | 777.0 | 434.5 |  |  |  |  |
| `docbook/xslTNG/large-table` | 1434.9 | 776.8 |  |  |  |  |
| `hl7/cda/documents` | 545.9 | 394.1 | 613.5 | 46.0 |  |  |
