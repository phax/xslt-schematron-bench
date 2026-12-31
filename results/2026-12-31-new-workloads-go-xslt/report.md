# xslt-schematron-bench results 2026-12-31 (new-workloads-go-xslt)

Machine: Apple M5, 10 CPUs, 24 GiB, macOS-27.2.1-arm64-arm-64bit-Mach-O.
Runtimes: openjdk version "25.0.5.1" 2026-11-17 LTS OpenJDK Runtime Environment Temurin-25.0.5.1+2 (build 25.0.5.1+2-LTS); go version go1.27.5 darwin/arm64; rustc 1.101.0 (4fe83d837 2026-12-22) (Homebrew).
Settings: 5 warm-up and 5 measurement iterations of at least 1000 ms, 5 cold runs per workload; run from 2026-12-31T17:08:40 to 2026-12-31T17:10:29.

| Implementation | Language | Version | Schematron |
|---|---|---|---|
| go-xslt | Go | v0.6.0 | SchXslt2 XSLT |

## Summary

Geometric mean of the factor to the fastest implementation, over the workloads an implementation passed (1.00 = always the fastest), and the workloads passed of those run.

| Implementation | Warm XSLT | Cold XSLT |
|---|---:|---:|
| go-xslt | 1.00 (9/13) | 1.00 (9/13) |

A geometric mean only compares implementations over the same workloads where they passed the same ones (in brackets: passed of run); the tables below give every workload.

### By group

The same geometric means per group of workloads.

| Implementation | Warm Invoice XSLT | Warm DocBook | Warm HL7 CDA | Cold Invoice XSLT | Cold DocBook | Cold HL7 CDA |
|---|---:|---:|---:|---:|---:|---:|
| go-xslt | 1.00 (8/8) | - (0/4) | 1.00 (1/1) | 1.00 (8/8) | - (0/4) | 1.00 (1/1) |

## Warm (server case)

Milliseconds per operation after the warm-up, mean of the measurement iterations; in brackets the factor to the fastest (1.00 = fastest).

| Workload | Inputs | go-xslt |
|---|---:|---:|
| `xslt/text-report-v1/1000` | 1 | **4.98 (1.00)** |
| `xslt/text-report-v1/10000` | 1 | **53.0 (1.00)** |
| `xslt/text-report-v3/1000` | 1 | **11.8 (1.00)** |
| `xslt/text-report-v3/10000` | 1 | **120 (1.00)** |
| `xslt/html-page-v1/1000` | 1 | **5.23 (1.00)** |
| `xslt/html-page-v1/10000` | 1 | **53.4 (1.00)** |
| `xslt/html-page-v3/1000` | 1 | **6.53 (1.00)** |
| `xslt/html-page-v3/10000` | 1 | **67.7 (1.00)** |
| `docbook/docbook-xsl/documents` | 6 | WRONG |
| `docbook/docbook-xsl/large-table` | 1 | ERROR |
| `docbook/xslTNG/documents` | 6 | ERROR |
| `docbook/xslTNG/large-table` | 1 | ERROR |
| `hl7/cda/documents` | 7 | **4.44 (1.00)** |

Not passed:

* `docbook/docbook-xsl/documents` go-xslt: WRONG - book.001.xml: output differs (47830 against 47610 characters)
* `docbook/docbook-xsl/large-table` go-xslt: ERROR - XPDY0130: err:XPDY0130: evaluation recursion too deep (possible non-terminating stylesheet)
* `docbook/xslTNG/documents` go-xslt: ERROR - XTDE3160: err:XTDE3160: pi-from-list() has visibility "private" and is not in the static context of xsl:evaluate
* `docbook/xslTNG/large-table` go-xslt: ERROR - XTDE3160: err:XTDE3160: pi-from-list() has visibility "private" and is not in the static context of xsl:evaluate

## Cold start

Wall time in milliseconds of a new process that compiles the program and runs every input of the workload once (median of the runs); in brackets the factor to the fastest. "(AOT cache)": the JVM with a JDK 25 AOT cache, trained once on the Peppol examples.

| Workload | Inputs | go-xslt |
|---|---:|---:|
| `xslt/text-report-v1/1000` | 1 | **14.6 (1.00)** |
| `xslt/text-report-v1/10000` | 1 | **70.5 (1.00)** |
| `xslt/text-report-v3/1000` | 1 | **27.1 (1.00)** |
| `xslt/text-report-v3/10000` | 1 | **138 (1.00)** |
| `xslt/html-page-v1/1000` | 1 | **21.2 (1.00)** |
| `xslt/html-page-v1/10000` | 1 | **77.5 (1.00)** |
| `xslt/html-page-v3/1000` | 1 | **21.1 (1.00)** |
| `xslt/html-page-v3/10000` | 1 | **87.3 (1.00)** |
| `docbook/docbook-xsl/documents` | 6 | WRONG |
| `docbook/docbook-xsl/large-table` | 1 | ERROR |
| `docbook/xslTNG/documents` | 6 | ERROR |
| `docbook/xslTNG/large-table` | 1 | ERROR |
| `hl7/cda/documents` | 7 | **50.0 (1.00)** |

Not passed:

* `docbook/docbook-xsl/documents` go-xslt: WRONG - book.001.xml: output differs (47830 against 47610 characters)
* `docbook/docbook-xsl/large-table` go-xslt: ERROR - XPDY0130: err:XPDY0130: evaluation recursion too deep (possible non-terminating stylesheet)
* `docbook/xslTNG/documents` go-xslt: ERROR - XTDE3160: err:XTDE3160: pi-from-list() has visibility "private" and is not in the static context of xsl:evaluate
* `docbook/xslTNG/large-table` go-xslt: ERROR - XTDE3160: err:XTDE3160: pi-from-list() has visibility "private" and is not in the static context of xsl:evaluate

## Peak memory (warm process)

Peak resident set size in MiB of the warm measurement process.

| Workload | go-xslt |
|---|---:|
| `xslt/text-report-v1/1000` | 34.3 |
| `xslt/text-report-v1/10000` | 133.9 |
| `xslt/text-report-v3/1000` | 33.2 |
| `xslt/text-report-v3/10000` | 123.8 |
| `xslt/html-page-v1/1000` | 40.8 |
| `xslt/html-page-v1/10000` | 181.5 |
| `xslt/html-page-v3/1000` | 40.5 |
| `xslt/html-page-v3/10000` | 187.9 |
| `docbook/docbook-xsl/documents` |  |
| `docbook/docbook-xsl/large-table` |  |
| `docbook/xslTNG/documents` |  |
| `docbook/xslTNG/large-table` |  |
| `hl7/cda/documents` | 46.0 |
