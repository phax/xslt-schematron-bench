# xslt-schematron-bench results 2026-12-31 (valmatik-only)

Machine: Apple M5, 10 CPUs, 24 GiB, macOS-27.2.1-arm64-arm-64bit-Mach-O.
Runtimes: openjdk version "21.0.13.1" 2026-11-17 LTS OpenJDK Runtime Environment Temurin-21.0.13.1+2 (build 21.0.13.1+2-LTS); go version go1.27.5 darwin/arm64; rustc 1.101.0 (4fe83d837 2026-12-22) (Homebrew).
Settings: 5 warm-up and 5 measurement iterations of at least 1000 ms, 5 cold runs per workload; run from 2026-12-31T14:02:57 to 2026-12-31T14:04:28.

| Implementation | Language | Version | Schematron |
|---|---|---|---|
| valmatik | Rust | 1.1.1 (3280471) | native |

## Summary

Geometric mean of the factor to the fastest implementation, over the workloads an implementation passed (1.00 = always the fastest), and the workloads passed of those run.

| Implementation | Warm Schematron | Cold Schematron |
|---|---:|---:|
| valmatik | 1.00 (9/9) | 1.00 (9/9) |

A geometric mean only compares implementations over the same workloads where they passed the same ones (in brackets: passed of run); the tables below give every workload.

## Warm (server case)

Milliseconds per operation after the warm-up, mean of the measurement iterations; in brackets the factor to the fastest (1.00 = fastest).

| Workload | Inputs | valmatik |
|---|---:|---:|
| `xslt/identity/1000` | 1 | - |
| `xslt/identity/10000` | 1 | - |
| `xslt/identity-rule/1000` | 1 | - |
| `xslt/identity-rule/10000` | 1 | - |
| `xslt/dispatch/1000` | 1 | - |
| `xslt/dispatch/10000` | 1 | - |
| `xslt/keys/1000` | 1 | - |
| `xslt/keys/10000` | 1 | - |
| `xslt/muenchian/1000` | 1 | - |
| `xslt/muenchian/10000` | 1 | - |
| `xslt/grouping/1000` | 1 | - |
| `xslt/grouping/10000` | 1 | - |
| `xslt/sort/1000` | 1 | - |
| `xslt/sort/10000` | 1 | - |
| `xslt/iterate/1000` | 1 | - |
| `xslt/iterate/10000` | 1 | - |
| `xslt/recursion/1000` | 1 | - |
| `xslt/recursion/10000` | 1 | - |
| `xslt/serialize-xml/1000` | 1 | - |
| `xslt/serialize-xml/10000` | 1 | - |
| `xslt/serialize-html/1000` | 1 | - |
| `xslt/serialize-html/10000` | 1 | - |
| `xslt/serialize-json/1000` | 1 | - |
| `xslt/serialize-json/10000` | 1 | - |
| `schematron/en16931-ubl/examples` | 19 | **0.750 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | **0.334 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | **0.297 (1.00)** |
| `schematron/en16931-ubl/lines-10` | 1 | **0.560 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | **3.66 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | **35.8 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | **0.432 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | **2.27 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | **20.2 (1.00)** |

## Cold start

Wall time in milliseconds of a new process that compiles the program and runs every input of the workload once (median of the runs); in brackets the factor to the fastest. "(AOT cache)": the JVM with a JDK 25 AOT cache, trained once on the Peppol examples.

| Workload | Inputs | valmatik |
|---|---:|---:|
| `xslt/identity/1000` | 1 | - |
| `xslt/identity/10000` | 1 | - |
| `xslt/identity-rule/1000` | 1 | - |
| `xslt/identity-rule/10000` | 1 | - |
| `xslt/dispatch/1000` | 1 | - |
| `xslt/dispatch/10000` | 1 | - |
| `xslt/keys/1000` | 1 | - |
| `xslt/keys/10000` | 1 | - |
| `xslt/muenchian/1000` | 1 | - |
| `xslt/muenchian/10000` | 1 | - |
| `xslt/grouping/1000` | 1 | - |
| `xslt/grouping/10000` | 1 | - |
| `xslt/sort/1000` | 1 | - |
| `xslt/sort/10000` | 1 | - |
| `xslt/iterate/1000` | 1 | - |
| `xslt/iterate/10000` | 1 | - |
| `xslt/recursion/1000` | 1 | - |
| `xslt/recursion/10000` | 1 | - |
| `xslt/serialize-xml/1000` | 1 | - |
| `xslt/serialize-xml/10000` | 1 | - |
| `xslt/serialize-html/1000` | 1 | - |
| `xslt/serialize-html/10000` | 1 | - |
| `xslt/serialize-json/1000` | 1 | - |
| `xslt/serialize-json/10000` | 1 | - |
| `schematron/en16931-ubl/examples` | 19 | **24.0 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | **16.6 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | **16.3 (1.00)** |
| `schematron/en16931-ubl/lines-10` | 1 | **15.9 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | **16.4 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | **46.4 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | **8.94 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | **8.95 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | **31.4 (1.00)** |

## Peak memory (warm process)

Peak resident set size in MiB of the warm measurement process.

| Workload | valmatik |
|---|---:|
| `xslt/identity/1000` |  |
| `xslt/identity/10000` |  |
| `xslt/identity-rule/1000` |  |
| `xslt/identity-rule/10000` |  |
| `xslt/dispatch/1000` |  |
| `xslt/dispatch/10000` |  |
| `xslt/keys/1000` |  |
| `xslt/keys/10000` |  |
| `xslt/muenchian/1000` |  |
| `xslt/muenchian/10000` |  |
| `xslt/grouping/1000` |  |
| `xslt/grouping/10000` |  |
| `xslt/sort/1000` |  |
| `xslt/sort/10000` |  |
| `xslt/iterate/1000` |  |
| `xslt/iterate/10000` |  |
| `xslt/recursion/1000` |  |
| `xslt/recursion/10000` |  |
| `xslt/serialize-xml/1000` |  |
| `xslt/serialize-xml/10000` |  |
| `xslt/serialize-html/1000` |  |
| `xslt/serialize-html/10000` |  |
| `xslt/serialize-json/1000` |  |
| `xslt/serialize-json/10000` |  |
| `schematron/en16931-ubl/examples` | 11.7 |
| `schematron/en16931-cii/examples` | 7.6 |
| `schematron/peppol-bis-ubl/examples` | 6.4 |
| `schematron/en16931-ubl/lines-10` | 7.8 |
| `schematron/en16931-ubl/lines-100` | 8.4 |
| `schematron/en16931-ubl/lines-1000` | 17.3 |
| `schematron/peppol-bis-ubl/lines-10` | 6.1 |
| `schematron/peppol-bis-ubl/lines-100` | 6.7 |
| `schematron/peppol-bis-ubl/lines-1000` | 11.6 |

## Change since 2026-12-31 (2026-12-31-saxon-only)

Warm milliseconds per operation, then and now, for the implementations and workloads in both runs; changes below 10 % are left out.

| Workload | Implementation | Then | Now | Change |
|---|---|---:|---:|---:|
| (no change of 10 % or more) | | | | |
