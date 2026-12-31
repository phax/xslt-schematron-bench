# xslt-schematron-bench results 2026-12-31 (new-workloads)

Machine: Apple M5, 10 CPUs, 24 GiB, macOS-27.2.1-arm64-arm-64bit-Mach-O.
Runtimes: openjdk version "25.0.5.1" 2026-11-17 LTS OpenJDK Runtime Environment Temurin-25.0.5.1+2 (build 25.0.5.1+2-LTS); go version go1.27.5 darwin/arm64; rustc 1.101.0 (4fe83d837 2026-12-22) (Homebrew).
Settings: 5 warm-up and 5 measurement iterations of at least 1000 ms, 5 cold runs per workload; run from 2026-12-31T16:49:37 to 2026-12-31T17:07:59.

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
| phoxtrot | 1.04 (13/13) | 5.03 (13/13) |
| Saxon-HE | 1.23 (13/13) | 7.02 (13/13) |
| Dagný | 1.12 (9/13) | 12.40 (9/13) |
| go-xslt | 1.16 (9/13) | 1.00 (9/13) |
| rustic-xslt | 10.74 (8/13) | 5.27 (8/13) |
| valmatik | - | - |
| phoxtrot (AOT cache) | - | 4.43 (13/13) |
| Saxon-HE (AOT cache) | - | 6.69 (13/13) |
| Dagný (AOT cache) | - | 10.46 (9/13) |

A geometric mean only compares implementations over the same workloads where they passed the same ones (in brackets: passed of run); the tables below give every workload.

### By group

The same geometric means per group of workloads.

| Implementation | Warm Invoice XSLT | Warm DocBook | Warm HL7 CDA | Cold Invoice XSLT | Cold DocBook | Cold HL7 CDA |
|---|---:|---:|---:|---:|---:|---:|
| phoxtrot | 1.03 (8/8) | 1.00 (4/4) | 1.31 (1/1) | 9.84 (8/8) | 1.01 (4/4) | 14.66 (1/1) |
| Saxon-HE | 1.14 (8/8) | 1.40 (4/4) | 1.31 (1/1) | 12.67 (8/8) | 1.66 (4/4) | 20.11 (1/1) |
| Dagný | 1.12 (8/8) | - (0/4) | 1.14 (1/1) | 11.54 (8/8) | - (0/4) | 22.10 (1/1) |
| go-xslt | 1.18 (8/8) | - (0/4) | 1.00 (1/1) | 1.00 (8/8) | - (0/4) | 1.00 (1/1) |
| rustic-xslt | 10.74 (8/8) | - (0/4) | - (0/1) | 5.27 (8/8) | - (0/4) | - (0/1) |
| phoxtrot (AOT cache) | - | - | - | 7.98 (8/8) | 1.06 (4/4) | 12.29 (1/1) |
| Saxon-HE (AOT cache) | - | - | - | 11.96 (8/8) | 1.61 (4/4) | 19.33 (1/1) |
| Dagný (AOT cache) | - | - | - | 9.65 (8/8) | - (0/4) | 20.04 (1/1) |

## Warm (server case)

Milliseconds per operation after the warm-up, mean of the measurement iterations; in brackets the factor to the fastest (1.00 = fastest).

| Workload | Inputs | phoxtrot | Saxon-HE | Dagný | go-xslt | rustic-xslt | valmatik |
|---|---:|---:|---:|---:|---:|---:|---:|
| `xslt/text-report-v1/1000` | 1 | **4.05 (1.00)** | 4.92 (1.22) | 4.26 (1.05) | 4.51 (1.12) | 49.4 (12.21) | - |
| `xslt/text-report-v1/10000` | 1 | **44.6 (1.00)** | 53.5 (1.20) | 54.3 (1.22) | 47.3 (1.06) | 3187 (71.48) | - |
| `xslt/text-report-v3/1000` | 1 | **7.46 (1.00)** | 7.91 (1.06) | 9.34 (1.25) | 11.8 (1.58) | 32.7 (4.39) | - |
| `xslt/text-report-v3/10000` | 1 | **82.7 (1.00)** | 82.8 (1.00) | 98.2 (1.19) | 118 (1.43) | 346 (4.18) | - |
| `xslt/html-page-v1/1000` | 1 | 4.78 (1.10) | 5.18 (1.19) | **4.35 (1.00)** | 4.70 (1.08) | 49.4 (11.37) | - |
| `xslt/html-page-v1/10000` | 1 | 56.4 (1.18) | 53.9 (1.12) | 56.4 (1.18) | **47.9 (1.00)** | 3350 (69.90) | - |
| `xslt/html-page-v3/1000` | 1 | **5.81 (1.00)** | 7.26 (1.25) | 5.98 (1.03) | 6.43 (1.11) | 23.1 (3.98) | - |
| `xslt/html-page-v3/10000` | 1 | **68.5 (1.00)** | 76.2 (1.11) | 71.7 (1.05) | 79.4 (1.16) | 240 (3.50) | - |
| `docbook/docbook-xsl/documents` | 6 | **5.15 (1.00)** | 6.48 (1.26) | WRONG | ERROR | ERROR | - |
| `docbook/docbook-xsl/large-table` | 1 | **2011 (1.00)** | 3078 (1.53) | ERROR | ERROR | ERROR | - |
| `docbook/xslTNG/documents` | 6 | **26.7 (1.00)** | 40.2 (1.50) | ERROR | ERROR | ERROR | - |
| `docbook/xslTNG/large-table` | 1 | **3412 (1.00)** | 4592 (1.35) | ERROR | ERROR | ERROR | - |
| `hl7/cda/documents` | 7 | 5.52 (1.31) | 5.53 (1.31) | 4.81 (1.14) | **4.21 (1.00)** | ERROR | - |

Not passed:

* `docbook/docbook-xsl/documents` dagny: WRONG - book.001.xml: output differs (47691 against 47610 characters)
* `docbook/docbook-xsl/documents` go-xslt: ERROR - XTSE0680: err:XTSE0680: xsl:call-template supplies non-tunnel parameter "toc-context", but template "href.target" has no matching non-tunnel xsl:param
* `docbook/docbook-xsl/documents` rustic-xslt: ERROR - XTSE0165 (1:1): XML with DTD detected
* `docbook/docbook-xsl/large-table` dagny: ERROR - de.lyca.dagny.runtime.error.DynamicError: file:/Users/philip/dev/git/xslt-schematron-bench/corpus/docbook/docbook-xsl-1.79.2/common/table.xsl:444:11: [XTDE0640] Exceeded maximum template recursion depth (circular dependency detected)
* `docbook/docbook-xsl/large-table` go-xslt: ERROR - XTSE0680: err:XTSE0680: xsl:call-template supplies non-tunnel parameter "toc-context", but template "href.target" has no matching non-tunnel xsl:param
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
| `xslt/text-report-v1/1000` | 1 | 270 (19.15) | 416 (29.49) | 334 (23.70) | **14.1 (1.00)** | 61.0 (4.32) | - | 194 (13.73) | 367 (26.00) | 248 (17.58) |
| `xslt/text-report-v1/10000` | 1 | 494 (6.84) | 600 (8.31) | 583 (8.07) | **72.2 (1.00)** | 3180 (44.03) | - | 421 (5.83) | 566 (7.84) | 525 (7.28) |
| `xslt/text-report-v3/1000` | 1 | 310 (11.66) | 441 (16.56) | 397 (14.91) | **26.6 (1.00)** | 46.3 (1.74) | - | 241 (9.06) | 410 (15.40) | 322 (12.10) |
| `xslt/text-report-v3/10000` | 1 | 569 (4.09) | 698 (5.02) | 726 (5.22) | **139 (1.00)** | 356 (2.56) | - | 501 (3.60) | 650 (4.67) | 690 (4.96) |
| `xslt/html-page-v1/1000` | 1 | 291 (13.88) | 419 (19.99) | 333 (15.88) | **21.0 (1.00)** | 61.6 (2.93) | - | 212 (10.09) | 394 (18.80) | 248 (11.83) |
| `xslt/html-page-v1/10000` | 1 | 547 (7.89) | 612 (8.83) | 599 (8.64) | **69.3 (1.00)** | 3276 (47.25) | - | 510 (7.36) | 600 (8.65) | 524 (7.55) |
| `xslt/html-page-v3/1000` | 1 | 326 (15.80) | 460 (22.32) | 423 (20.51) | **20.6 (1.00)** | 35.4 (1.71) | - | 257 (12.48) | 456 (22.10) | 308 (14.94) |
| `xslt/html-page-v3/10000` | 1 | 722 (8.14) | 734 (8.27) | 664 (7.49) | **88.7 (1.00)** | 260 (2.93) | - | 604 (6.82) | 705 (7.95) | 648 (7.31) |
| `docbook/docbook-xsl/documents` | 6 | **818 (1.00)** | 1657 (2.03) | WRONG | ERROR | ERROR | - | 826 (1.01) | 1490 (1.82) | WRONG |
| `docbook/docbook-xsl/large-table` | 1 | **3104 (1.00)** | 4852 (1.56) | ERROR | ERROR | ERROR | - | 3300 (1.06) | 4859 (1.57) | ERROR |
| `docbook/xslTNG/documents` | 6 | **1474 (1.00)** | 2236 (1.52) | ERROR | ERROR | ERROR | - | 1717 (1.16) | 2078 (1.41) | ERROR |
| `docbook/xslTNG/large-table` | 1 | 5447 (1.03) | 8290 (1.56) | ERROR | ERROR | ERROR | - | **5300 (1.00)** | 8814 (1.66) | ERROR |
| `hl7/cda/documents` | 7 | 684 (14.66) | 937 (20.11) | 1030 (22.10) | **46.6 (1.00)** | ERROR | - | 573 (12.29) | 901 (19.33) | 934 (20.04) |

Not passed:

* `docbook/docbook-xsl/documents` dagny: WRONG - book.001.xml: output differs (47691 against 47610 characters)
* `docbook/docbook-xsl/documents` go-xslt: ERROR - XTSE0680: err:XTSE0680: xsl:call-template supplies non-tunnel parameter "toc-context", but template "href.target" has no matching non-tunnel xsl:param
* `docbook/docbook-xsl/documents` rustic-xslt: ERROR - XTSE0165 (1:1): XML with DTD detected
* `docbook/docbook-xsl/documents` dagny+aot: WRONG - book.001.xml: output differs (47691 against 47610 characters)
* `docbook/docbook-xsl/large-table` dagny: ERROR - de.lyca.dagny.runtime.error.DynamicError: file:/Users/philip/dev/git/xslt-schematron-bench/corpus/docbook/docbook-xsl-1.79.2/common/table.xsl:444:11: [XTDE0640] Exceeded maximum template recursion depth (circular dependency detected)
* `docbook/docbook-xsl/large-table` go-xslt: ERROR - XTSE0680: err:XTSE0680: xsl:call-template supplies non-tunnel parameter "toc-context", but template "href.target" has no matching non-tunnel xsl:param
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
| `xslt/text-report-v1/1000` | 417.1 | 360.3 | 363.0 | 34.5 | 278.7 |  |
| `xslt/text-report-v1/10000` | 984.4 | 451.9 | 713.7 | 126.1 | 142.4 |  |
| `xslt/text-report-v3/1000` | 432.0 | 441.0 | 446.3 | 33.9 | 11.2 |  |
| `xslt/text-report-v3/10000` | 1176.5 | 389.5 | 514.2 | 128.7 | 177.8 |  |
| `xslt/html-page-v1/1000` | 443.1 | 377.2 | 388.8 | 42.1 | 249.8 |  |
| `xslt/html-page-v1/10000` | 1144.9 | 417.1 | 608.2 | 180.4 | 142.2 |  |
| `xslt/html-page-v3/1000` | 482.1 | 442.9 | 377.1 | 40.2 | 11.8 |  |
| `xslt/html-page-v3/10000` | 1150.8 | 510.1 | 611.2 | 187.5 | 190.4 |  |
| `docbook/docbook-xsl/documents` | 483.3 | 701.5 |  |  |  |  |
| `docbook/docbook-xsl/large-table` | 1002.3 | 614.3 |  |  |  |  |
| `docbook/xslTNG/documents` | 777.0 | 434.5 |  |  |  |  |
| `docbook/xslTNG/large-table` | 1434.9 | 776.8 |  |  |  |  |
| `hl7/cda/documents` | 545.9 | 394.1 | 613.5 | 48.2 |  |  |
