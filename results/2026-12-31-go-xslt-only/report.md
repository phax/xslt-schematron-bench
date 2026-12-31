# xslt-schematron-bench results 2026-12-31 (go-xslt-only)

Machine: Apple M5, 10 CPUs, 24 GiB, macOS-27.2.1-arm64-arm-64bit-Mach-O.
Runtimes: openjdk version "21.0.13.1" 2026-11-17 LTS OpenJDK Runtime Environment Temurin-21.0.13.1+2 (build 21.0.13.1+2-LTS); go version go1.27.5 darwin/arm64; rustc 1.101.0 (4fe83d837 2026-12-22) (Homebrew).
Settings: 5 warm-up and 5 measurement iterations of at least 1000 ms, 5 cold runs per workload; run from 2026-12-31T13:35:05 to 2026-12-31T13:45:42.

| Implementation | Language | Version | Schematron |
|---|---|---|---|
| go-xslt | Go | v0.6.0 | SchXslt2 XSLT |

## Summary

Geometric mean of the factor to the fastest implementation, over the workloads an implementation passed (1.00 = always the fastest), and the workloads passed of those run.

| Implementation | Warm XSLT | Warm Schematron | Cold XSLT | Cold Schematron |
|---|---:|---:|---:|---:|
| go-xslt | 1.00 (24/24) | 1.00 (9/9) | 1.00 (24/24) | 1.00 (9/9) |

A geometric mean only compares implementations over the same workloads where they passed the same ones (in brackets: passed of run); the tables below give every workload.

## Warm (server case)

Milliseconds per operation after the warm-up, mean of the measurement iterations; in brackets the factor to the fastest (1.00 = fastest).

| Workload | Inputs | go-xslt |
|---|---:|---:|
| `xslt/identity/1000` | 1 | **3.08 (1.00)** |
| `xslt/identity/10000` | 1 | **28.4 (1.00)** |
| `xslt/identity-rule/1000` | 1 | **2.75 (1.00)** |
| `xslt/identity-rule/10000` | 1 | **25.5 (1.00)** |
| `xslt/dispatch/1000` | 1 | **184 (1.00)** |
| `xslt/dispatch/10000` | 1 | **21558 (1.00)** |
| `xslt/keys/1000` | 1 | **1.47 (1.00)** |
| `xslt/keys/10000` | 1 | **14.0 (1.00)** |
| `xslt/muenchian/1000` | 1 | **1.20 (1.00)** |
| `xslt/muenchian/10000` | 1 | **11.5 (1.00)** |
| `xslt/grouping/1000` | 1 | **1.52 (1.00)** |
| `xslt/grouping/10000` | 1 | **15.8 (1.00)** |
| `xslt/sort/1000` | 1 | **1.43 (1.00)** |
| `xslt/sort/10000` | 1 | **13.4 (1.00)** |
| `xslt/iterate/1000` | 1 | **1.46 (1.00)** |
| `xslt/iterate/10000` | 1 | **13.5 (1.00)** |
| `xslt/recursion/1000` | 1 | **4.63 (1.00)** |
| `xslt/recursion/10000` | 1 | **46.3 (1.00)** |
| `xslt/serialize-xml/1000` | 1 | **1.92 (1.00)** |
| `xslt/serialize-xml/10000` | 1 | **18.3 (1.00)** |
| `xslt/serialize-html/1000` | 1 | **2.12 (1.00)** |
| `xslt/serialize-html/10000` | 1 | **18.9 (1.00)** |
| `xslt/serialize-json/1000` | 1 | **2.04 (1.00)** |
| `xslt/serialize-json/10000` | 1 | **19.2 (1.00)** |
| `schematron/en16931-ubl/examples` | 19 | **3.33 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | **4.83 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | **13.2 (1.00)** |
| `schematron/en16931-ubl/lines-10` | 1 | **4.22 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | **22.6 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | **203 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | **31.0 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | **274 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | **9603 (1.00)** |

## Cold start

Wall time in milliseconds of a new process that compiles the program and runs every input of the workload once (median of the runs); in brackets the factor to the fastest. "(AOT cache)": the JVM with a JDK 25 AOT cache, trained once on the Peppol examples.

| Workload | Inputs | go-xslt |
|---|---:|---:|
| `xslt/identity/1000` | 1 | **14.6 (1.00)** |
| `xslt/identity/10000` | 1 | **48.0 (1.00)** |
| `xslt/identity-rule/1000` | 1 | **14.3 (1.00)** |
| `xslt/identity-rule/10000` | 1 | **49.9 (1.00)** |
| `xslt/dispatch/1000` | 1 | **194 (1.00)** |
| `xslt/dispatch/10000` | 1 | **21106 (1.00)** |
| `xslt/keys/1000` | 1 | **14.8 (1.00)** |
| `xslt/keys/10000` | 1 | **29.8 (1.00)** |
| `xslt/muenchian/1000` | 1 | **14.7 (1.00)** |
| `xslt/muenchian/10000` | 1 | **29.7 (1.00)** |
| `xslt/grouping/1000` | 1 | **13.9 (1.00)** |
| `xslt/grouping/10000` | 1 | **29.6 (1.00)** |
| `xslt/sort/1000` | 1 | **14.4 (1.00)** |
| `xslt/sort/10000` | 1 | **28.5 (1.00)** |
| `xslt/iterate/1000` | 1 | **14.4 (1.00)** |
| `xslt/iterate/10000` | 1 | **28.6 (1.00)** |
| `xslt/recursion/1000` | 1 | **14.4 (1.00)** |
| `xslt/recursion/10000` | 1 | **65.7 (1.00)** |
| `xslt/serialize-xml/1000` | 1 | **14.1 (1.00)** |
| `xslt/serialize-xml/10000` | 1 | **29.6 (1.00)** |
| `xslt/serialize-html/1000` | 1 | **14.8 (1.00)** |
| `xslt/serialize-html/10000` | 1 | **37.3 (1.00)** |
| `xslt/serialize-json/1000` | 1 | **14.0 (1.00)** |
| `xslt/serialize-json/10000` | 1 | **36.0 (1.00)** |
| `schematron/en16931-ubl/examples` | 19 | **95.7 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | **106 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | **150 (1.00)** |
| `schematron/en16931-ubl/lines-10` | 1 | **29.3 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | **50.6 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | **230 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | **46.7 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | **284 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | **9586 (1.00)** |

## Peak memory (warm process)

Peak resident set size in MiB of the warm measurement process.

| Workload | go-xslt |
|---|---:|
| `xslt/identity/1000` | 40.0 |
| `xslt/identity/10000` | 199.2 |
| `xslt/identity-rule/1000` | 42.9 |
| `xslt/identity-rule/10000` | 188.7 |
| `xslt/dispatch/1000` | 31.9 |
| `xslt/dispatch/10000` | 113.0 |
| `xslt/keys/1000` | 33.1 |
| `xslt/keys/10000` | 100.5 |
| `xslt/muenchian/1000` | 34.6 |
| `xslt/muenchian/10000` | 156.2 |
| `xslt/grouping/1000` | 35.5 |
| `xslt/grouping/10000` | 104.5 |
| `xslt/sort/1000` | 33.4 |
| `xslt/sort/10000` | 101.3 |
| `xslt/iterate/1000` | 34.8 |
| `xslt/iterate/10000` | 110.2 |
| `xslt/recursion/1000` | 32.5 |
| `xslt/recursion/10000` | 119.0 |
| `xslt/serialize-xml/1000` | 36.6 |
| `xslt/serialize-xml/10000` | 182.4 |
| `xslt/serialize-html/1000` | 35.8 |
| `xslt/serialize-html/10000` | 128.5 |
| `xslt/serialize-json/1000` | 32.9 |
| `xslt/serialize-json/10000` | 127.8 |
| `schematron/en16931-ubl/examples` | 63.2 |
| `schematron/en16931-cii/examples` | 51.1 |
| `schematron/peppol-bis-ubl/examples` | 32.7 |
| `schematron/en16931-ubl/lines-10` | 55.5 |
| `schematron/en16931-ubl/lines-100` | 62.9 |
| `schematron/en16931-ubl/lines-1000` | 120.1 |
| `schematron/peppol-bis-ubl/lines-10` | 32.9 |
| `schematron/peppol-bis-ubl/lines-100` | 35.2 |
| `schematron/peppol-bis-ubl/lines-1000` | 64.4 |

## Change since 2026-12-31 (2026-12-31-dagny-only)

Warm milliseconds per operation, then and now, for the implementations and workloads in both runs; changes below 10 % are left out.

| Workload | Implementation | Then | Now | Change |
|---|---|---:|---:|---:|
| (no change of 10 % or more) | | | | |
