# xslt-schematron-bench results 2026-12-31 (saxon-only)

Machine: Apple M5, 10 CPUs, 24 GiB, macOS-27.2.1-arm64-arm-64bit-Mach-O.
Runtimes: openjdk version "25.0.5.1" 2026-11-17 LTS OpenJDK Runtime Environment Temurin-25.0.5.1+2 (build 25.0.5.1+2-LTS); go version go1.27.5 darwin/arm64; rustc 1.101.0 (4fe83d837 2026-12-22) (Homebrew).
Settings: 5 warm-up and 5 measurement iterations of at least 1000 ms, 5 cold runs per workload; run from 2026-12-31T13:07:16 to 2026-12-31T13:16:07.

| Implementation | Language | Version | Schematron |
|---|---|---|---|
| Saxon-HE | Java | 13.1 | SchXslt2 XSLT |

## Summary

Geometric mean of the factor to the fastest implementation, over the workloads an implementation passed (1.00 = always the fastest), and the workloads passed of those run.

| Implementation | Warm XSLT | Warm Schematron | Cold XSLT | Cold Schematron |
|---|---:|---:|---:|---:|
| Saxon-HE | 1.00 (24/24) | 1.00 (9/9) | 1.10 (24/24) | 1.07 (9/9) |
| Saxon-HE (AOT cache) | - | - | 1.00 (24/24) | 1.00 (9/9) |

A geometric mean only compares implementations over the same workloads where they passed the same ones (in brackets: passed of run); the tables below give every workload.

## Warm (server case)

Milliseconds per operation after the warm-up, mean of the measurement iterations; in brackets the factor to the fastest (1.00 = fastest).

| Workload | Inputs | Saxon-HE |
|---|---:|---:|
| `xslt/identity/1000` | 1 | **3.66 (1.00)** |
| `xslt/identity/10000` | 1 | **38.0 (1.00)** |
| `xslt/identity-rule/1000` | 1 | **4.37 (1.00)** |
| `xslt/identity-rule/10000` | 1 | **45.0 (1.00)** |
| `xslt/dispatch/1000` | 1 | **2.43 (1.00)** |
| `xslt/dispatch/10000` | 1 | **33.8 (1.00)** |
| `xslt/keys/1000` | 1 | **2.18 (1.00)** |
| `xslt/keys/10000` | 1 | **24.0 (1.00)** |
| `xslt/muenchian/1000` | 1 | **1.95 (1.00)** |
| `xslt/muenchian/10000` | 1 | **19.4 (1.00)** |
| `xslt/grouping/1000` | 1 | **2.02 (1.00)** |
| `xslt/grouping/10000` | 1 | **21.5 (1.00)** |
| `xslt/sort/1000` | 1 | **1.96 (1.00)** |
| `xslt/sort/10000` | 1 | **22.4 (1.00)** |
| `xslt/iterate/1000` | 1 | **3.57 (1.00)** |
| `xslt/iterate/10000` | 1 | **146 (1.00)** |
| `xslt/recursion/1000` | 1 | **2.73 (1.00)** |
| `xslt/recursion/10000` | 1 | **28.2 (1.00)** |
| `xslt/serialize-xml/1000` | 1 | **2.60 (1.00)** |
| `xslt/serialize-xml/10000` | 1 | **28.0 (1.00)** |
| `xslt/serialize-html/1000` | 1 | **2.79 (1.00)** |
| `xslt/serialize-html/10000` | 1 | **28.8 (1.00)** |
| `xslt/serialize-json/1000` | 1 | **2.89 (1.00)** |
| `xslt/serialize-json/10000` | 1 | **29.2 (1.00)** |
| `schematron/en16931-ubl/examples` | 19 | **1.53 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | **1.32 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | **0.465 (1.00)** |
| `schematron/en16931-ubl/lines-10` | 1 | **1.89 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | **12.5 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | **119 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | **0.922 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | **5.68 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | **70.5 (1.00)** |

## Cold start

Wall time in milliseconds of a new process that compiles the program and runs every input of the workload once (median of the runs); in brackets the factor to the fastest. "(AOT cache)": the JVM with a JDK 25 AOT cache, trained once on the Peppol examples.

| Workload | Inputs | Saxon-HE | Saxon-HE (AOT cache) |
|---|---:|---:|---:|
| `xslt/identity/1000` | 1 | 284 (1.15) | **247 (1.00)** |
| `xslt/identity/10000` | 1 | 387 (1.04) | **371 (1.00)** |
| `xslt/identity-rule/1000` | 1 | 327 (1.07) | **306 (1.00)** |
| `xslt/identity-rule/10000` | 1 | 485 (1.15) | **422 (1.00)** |
| `xslt/dispatch/1000` | 1 | 365 (1.17) | **311 (1.00)** |
| `xslt/dispatch/10000` | 1 | 423 (1.09) | **387 (1.00)** |
| `xslt/keys/1000` | 1 | 333 (1.11) | **301 (1.00)** |
| `xslt/keys/10000` | 1 | 426 (1.10) | **387 (1.00)** |
| `xslt/muenchian/1000` | 1 | 333 (1.13) | **296 (1.00)** |
| `xslt/muenchian/10000` | 1 | 412 (1.09) | **380 (1.00)** |
| `xslt/grouping/1000` | 1 | 355 (1.14) | **312 (1.00)** |
| `xslt/grouping/10000` | 1 | **470 (1.00)** | 472 (1.00) |
| `xslt/sort/1000` | 1 | 338 (1.17) | **290 (1.00)** |
| `xslt/sort/10000` | 1 | 410 (1.11) | **371 (1.00)** |
| `xslt/iterate/1000` | 1 | 343 (1.10) | **310 (1.00)** |
| `xslt/iterate/10000` | 1 | 579 (1.11) | **524 (1.00)** |
| `xslt/recursion/1000` | 1 | 376 (1.15) | **326 (1.00)** |
| `xslt/recursion/10000` | 1 | 489 (1.10) | **444 (1.00)** |
| `xslt/serialize-xml/1000` | 1 | **346 (1.00)** | 347 (1.00) |
| `xslt/serialize-xml/10000` | 1 | 449 (1.04) | **431 (1.00)** |
| `xslt/serialize-html/1000` | 1 | 374 (1.08) | **346 (1.00)** |
| `xslt/serialize-html/10000` | 1 | 473 (1.10) | **429 (1.00)** |
| `xslt/serialize-json/1000` | 1 | 355 (1.11) | **319 (1.00)** |
| `xslt/serialize-json/10000` | 1 | 492 (1.12) | **441 (1.00)** |
| `schematron/en16931-ubl/examples` | 19 | 1130 (1.11) | **1018 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | 1015 (1.09) | **929 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | 683 (1.07) | **638 (1.00)** |
| `schematron/en16931-ubl/lines-10` | 1 | 937 (1.02) | **915 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | 1047 (1.08) | **974 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | 1346 (1.07) | **1257 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | 649 (1.10) | **592 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | 690 (1.03) | **668 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | 884 (1.09) | **813 (1.00)** |

## Peak memory (warm process)

Peak resident set size in MiB of the warm measurement process.

| Workload | Saxon-HE |
|---|---:|
| `xslt/identity/1000` | 363.0 |
| `xslt/identity/10000` | 405.1 |
| `xslt/identity-rule/1000` | 360.8 |
| `xslt/identity-rule/10000` | 414.4 |
| `xslt/dispatch/1000` | 366.4 |
| `xslt/dispatch/10000` | 371.1 |
| `xslt/keys/1000` | 350.2 |
| `xslt/keys/10000` | 371.4 |
| `xslt/muenchian/1000` | 364.7 |
| `xslt/muenchian/10000` | 369.2 |
| `xslt/grouping/1000` | 364.9 |
| `xslt/grouping/10000` | 352.6 |
| `xslt/sort/1000` | 352.2 |
| `xslt/sort/10000` | 367.6 |
| `xslt/iterate/1000` | 468.5 |
| `xslt/iterate/10000` | 361.4 |
| `xslt/recursion/1000` | 380.6 |
| `xslt/recursion/10000` | 371.7 |
| `xslt/serialize-xml/1000` | 381.8 |
| `xslt/serialize-xml/10000` | 383.0 |
| `xslt/serialize-html/1000` | 351.6 |
| `xslt/serialize-html/10000` | 382.4 |
| `xslt/serialize-json/1000` | 361.7 |
| `xslt/serialize-json/10000` | 378.5 |
| `schematron/en16931-ubl/examples` | 637.2 |
| `schematron/en16931-cii/examples` | 444.4 |
| `schematron/peppol-bis-ubl/examples` | 572.8 |
| `schematron/en16931-ubl/lines-10` | 435.2 |
| `schematron/en16931-ubl/lines-100` | 448.2 |
| `schematron/en16931-ubl/lines-1000` | 518.3 |
| `schematron/peppol-bis-ubl/lines-10` | 494.4 |
| `schematron/peppol-bis-ubl/lines-100` | 411.3 |
| `schematron/peppol-bis-ubl/lines-1000` | 433.4 |

## Change since 2026-12-31 (2026-12-31-phoxtrot-only)

Warm milliseconds per operation, then and now, for the implementations and workloads in both runs; changes below 10 % are left out.

| Workload | Implementation | Then | Now | Change |
|---|---|---:|---:|---:|
| (no change of 10 % or more) | | | | |
