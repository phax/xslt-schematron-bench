# xslt-schematron-bench results 2026-12-31 (rustic-xslt-only)

Machine: Apple M5, 10 CPUs, 24 GiB, macOS-27.2.1-arm64-arm-64bit-Mach-O.
Runtimes: openjdk version "21.0.13.1" 2026-11-17 LTS OpenJDK Runtime Environment Temurin-21.0.13.1+2 (build 21.0.13.1+2-LTS); go version go1.27.5 darwin/arm64; rustc 1.101.0 (4fe83d837 2026-12-22) (Homebrew).
Settings: 5 warm-up and 5 measurement iterations of at least 1000 ms, 5 cold runs per workload; run from 2026-12-31T13:45:42 to 2026-12-31T14:02:56.

| Implementation | Language | Version | Schematron |
|---|---|---|---|
| rustic-xslt | Rust | 0.1.0 (db3565c) | SchXslt2 XSLT |

## Summary

Geometric mean of the factor to the fastest implementation, over the workloads an implementation passed (1.00 = always the fastest), and the workloads passed of those run.

| Implementation | Warm XSLT | Warm Schematron | Cold XSLT | Cold Schematron |
|---|---:|---:|---:|---:|
| rustic-xslt | 1.00 (20/24) | 1.00 (9/9) | 1.00 (20/24) | 1.00 (9/9) |

A geometric mean only compares implementations over the same workloads where they passed the same ones (in brackets: passed of run); the tables below give every workload.

## Warm (server case)

Milliseconds per operation after the warm-up, mean of the measurement iterations; in brackets the factor to the fastest (1.00 = fastest).

| Workload | Inputs | rustic-xslt |
|---|---:|---:|
| `xslt/identity/1000` | 1 | **6.47 (1.00)** |
| `xslt/identity/10000` | 1 | **68.7 (1.00)** |
| `xslt/identity-rule/1000` | 1 | **20.1 (1.00)** |
| `xslt/identity-rule/10000` | 1 | **205 (1.00)** |
| `xslt/dispatch/1000` | 1 | **608 (1.00)** |
| `xslt/dispatch/10000` | 1 | **62286 (1.00)** |
| `xslt/keys/1000` | 1 | **13.5 (1.00)** |
| `xslt/keys/10000` | 1 | **633 (1.00)** |
| `xslt/muenchian/1000` | 1 | **34.3 (1.00)** |
| `xslt/muenchian/10000` | 1 | **3076 (1.00)** |
| `xslt/grouping/1000` | 1 | **3.74 (1.00)** |
| `xslt/grouping/10000` | 1 | **36.9 (1.00)** |
| `xslt/sort/1000` | 1 | **2.43 (1.00)** |
| `xslt/sort/10000` | 1 | **25.7 (1.00)** |
| `xslt/iterate/1000` | 1 | **11.5 (1.00)** |
| `xslt/iterate/10000` | 1 | **853 (1.00)** |
| `xslt/recursion/1000` | 1 | **13.0 (1.00)** |
| `xslt/recursion/10000` | 1 | **139 (1.00)** |
| `xslt/serialize-xml/1000` | 1 | **5.30 (1.00)** |
| `xslt/serialize-xml/10000` | 1 | **57.6 (1.00)** |
| `xslt/serialize-html/1000` | 1 | WRONG |
| `xslt/serialize-html/10000` | 1 | WRONG |
| `xslt/serialize-json/1000` | 1 | ERROR |
| `xslt/serialize-json/10000` | 1 | ERROR |
| `schematron/en16931-ubl/examples` | 19 | **12.5 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | **14.6 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | **27.2 (1.00)** |
| `schematron/en16931-ubl/lines-10` | 1 | **17.3 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | **117 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | **1707 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | **51.6 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | **362 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | **4177 (1.00)** |

Not passed:

* `xslt/serialize-html/1000` rustic-xslt: WRONG - invoice-1000.xml: output differs (83778 against 83793 characters)
* `xslt/serialize-html/10000` rustic-xslt: WRONG - invoice-10000.xml: output differs (846178 against 846193 characters)
* `xslt/serialize-json/1000` rustic-xslt: ERROR - RUST_XSLT_UNSUPPORTED (0:0): unsupported output method
* `xslt/serialize-json/10000` rustic-xslt: ERROR - RUST_XSLT_UNSUPPORTED (0:0): unsupported output method

## Cold start

Wall time in milliseconds of a new process that compiles the program and runs every input of the workload once (median of the runs); in brackets the factor to the fastest. "(AOT cache)": the JVM with a JDK 25 AOT cache, trained once on the Peppol examples.

| Workload | Inputs | rustic-xslt |
|---|---:|---:|
| `xslt/identity/1000` | 1 | **16.6 (1.00)** |
| `xslt/identity/10000` | 1 | **83.1 (1.00)** |
| `xslt/identity-rule/1000` | 1 | **31.5 (1.00)** |
| `xslt/identity-rule/10000` | 1 | **215 (1.00)** |
| `xslt/dispatch/1000` | 1 | **609 (1.00)** |
| `xslt/dispatch/10000` | 1 | **61817 (1.00)** |
| `xslt/keys/1000` | 1 | **21.7 (1.00)** |
| `xslt/keys/10000` | 1 | **675 (1.00)** |
| `xslt/muenchian/1000` | 1 | **45.1 (1.00)** |
| `xslt/muenchian/10000` | 1 | **3066 (1.00)** |
| `xslt/grouping/1000` | 1 | **8.84 (1.00)** |
| `xslt/grouping/10000` | 1 | **54.0 (1.00)** |
| `xslt/sort/1000` | 1 | **8.82 (1.00)** |
| `xslt/sort/10000` | 1 | **77.9 (1.00)** |
| `xslt/iterate/1000` | 1 | **21.1 (1.00)** |
| `xslt/iterate/10000` | 1 | **883 (1.00)** |
| `xslt/recursion/1000` | 1 | **23.9 (1.00)** |
| `xslt/recursion/10000` | 1 | **150 (1.00)** |
| `xslt/serialize-xml/1000` | 1 | **14.8 (1.00)** |
| `xslt/serialize-xml/10000` | 1 | **74.1 (1.00)** |
| `xslt/serialize-html/1000` | 1 | WRONG |
| `xslt/serialize-html/10000` | 1 | WRONG |
| `xslt/serialize-json/1000` | 1 | ERROR |
| `xslt/serialize-json/10000` | 1 | ERROR |
| `schematron/en16931-ubl/examples` | 19 | **335 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | **309 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | **308 (1.00)** |
| `schematron/en16931-ubl/lines-10` | 1 | **116 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | **219 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | **1773 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | **84.2 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | **416 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | **4262 (1.00)** |

Not passed:

* `xslt/serialize-html/1000` rustic-xslt: WRONG - invoice-1000.xml: output differs (83778 against 83793 characters)
* `xslt/serialize-html/10000` rustic-xslt: WRONG - invoice-10000.xml: output differs (846178 against 846193 characters)
* `xslt/serialize-json/1000` rustic-xslt: ERROR - RUST_XSLT_UNSUPPORTED (0:0): unsupported output method
* `xslt/serialize-json/10000` rustic-xslt: ERROR - RUST_XSLT_UNSUPPORTED (0:0): unsupported output method

## Peak memory (warm process)

Peak resident set size in MiB of the warm measurement process.

| Workload | rustic-xslt |
|---|---:|
| `xslt/identity/1000` | 11.8 |
| `xslt/identity/10000` | 489.4 |
| `xslt/identity-rule/1000` | 10.8 |
| `xslt/identity-rule/10000` | 322.4 |
| `xslt/dispatch/1000` | 10.3 |
| `xslt/dispatch/10000` | 208.8 |
| `xslt/keys/1000` | 286.5 |
| `xslt/keys/10000` | 152.5 |
| `xslt/muenchian/1000` | 276.8 |
| `xslt/muenchian/10000` | 122.4 |
| `xslt/grouping/1000` | 17.9 |
| `xslt/grouping/10000` | 234.4 |
| `xslt/sort/1000` | 10.2 |
| `xslt/sort/10000` | 243.8 |
| `xslt/iterate/1000` | 9.4 |
| `xslt/iterate/10000` | 48.3 |
| `xslt/recursion/1000` | 9.4 |
| `xslt/recursion/10000` | 236.7 |
| `xslt/serialize-xml/1000` | 9.1 |
| `xslt/serialize-xml/10000` | 243.1 |
| `xslt/serialize-html/1000` |  |
| `xslt/serialize-html/10000` |  |
| `xslt/serialize-json/1000` |  |
| `xslt/serialize-json/10000` |  |
| `schematron/en16931-ubl/examples` | 84.4 |
| `schematron/en16931-cii/examples` | 64.9 |
| `schematron/peppol-bis-ubl/examples` | 27.1 |
| `schematron/en16931-ubl/lines-10` | 80.0 |
| `schematron/en16931-ubl/lines-100` | 86.8 |
| `schematron/en16931-ubl/lines-1000` | 705.0 |
| `schematron/peppol-bis-ubl/lines-10` | 27.0 |
| `schematron/peppol-bis-ubl/lines-100` | 29.6 |
| `schematron/peppol-bis-ubl/lines-1000` | 318.9 |

## Change since 2026-12-31 (2026-12-31-phoxtrot-only)

Warm milliseconds per operation, then and now, for the implementations and workloads in both runs; changes below 10 % are left out.

| Workload | Implementation | Then | Now | Change |
|---|---|---:|---:|---:|
| (no change of 10 % or more) | | | | |
