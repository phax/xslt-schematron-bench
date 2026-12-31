# xslt-schematron-bench results 2026-12-31 (dagny-only)

Machine: Apple M5, 10 CPUs, 24 GiB, macOS-27.2.1-arm64-arm-64bit-Mach-O.
Runtimes: openjdk version "25.0.5.1" 2026-11-17 LTS OpenJDK Runtime Environment Temurin-25.0.5.1+2 (build 25.0.5.1+2-LTS); go version go1.27.5 darwin/arm64; rustc 1.101.0 (4fe83d837 2026-12-22) (Homebrew).
Settings: 5 warm-up and 5 measurement iterations of at least 1000 ms, 5 cold runs per workload; run from 2026-12-31T13:18:21 to 2026-12-31T13:27:13.

| Implementation | Language | Version | Schematron |
|---|---|---|---|
| Dagný | Java | 1.0.0 | SchXslt2 XSLT |

## Summary

Geometric mean of the factor to the fastest implementation, over the workloads an implementation passed (1.00 = always the fastest), and the workloads passed of those run.

| Implementation | Warm XSLT | Warm Schematron | Cold XSLT | Cold Schematron |
|---|---:|---:|---:|---:|
| Dagný | 1.00 (24/24) | 1.00 (9/9) | 1.44 (24/24) | 1.22 (9/9) |
| Dagný (AOT cache) | - | - | 1.00 (24/24) | 1.00 (9/9) |

A geometric mean only compares implementations over the same workloads where they passed the same ones (in brackets: passed of run); the tables below give every workload.

## Warm (server case)

Milliseconds per operation after the warm-up, mean of the measurement iterations; in brackets the factor to the fastest (1.00 = fastest).

| Workload | Inputs | Dagný |
|---|---:|---:|
| `xslt/identity/1000` | 1 | **2.60 (1.00)** |
| `xslt/identity/10000` | 1 | **28.7 (1.00)** |
| `xslt/identity-rule/1000` | 1 | **3.53 (1.00)** |
| `xslt/identity-rule/10000` | 1 | **36.6 (1.00)** |
| `xslt/dispatch/1000` | 1 | **1.95 (1.00)** |
| `xslt/dispatch/10000` | 1 | **21.7 (1.00)** |
| `xslt/keys/1000` | 1 | **1.37 (1.00)** |
| `xslt/keys/10000` | 1 | **16.3 (1.00)** |
| `xslt/muenchian/1000` | 1 | **1.20 (1.00)** |
| `xslt/muenchian/10000` | 1 | **22.2 (1.00)** |
| `xslt/grouping/1000` | 1 | **1.34 (1.00)** |
| `xslt/grouping/10000` | 1 | **15.3 (1.00)** |
| `xslt/sort/1000` | 1 | **1.24 (1.00)** |
| `xslt/sort/10000` | 1 | **15.4 (1.00)** |
| `xslt/iterate/1000` | 1 | **2.32 (1.00)** |
| `xslt/iterate/10000` | 1 | **119 (1.00)** |
| `xslt/recursion/1000` | 1 | **3.21 (1.00)** |
| `xslt/recursion/10000` | 1 | **33.4 (1.00)** |
| `xslt/serialize-xml/1000` | 1 | **1.83 (1.00)** |
| `xslt/serialize-xml/10000` | 1 | **21.3 (1.00)** |
| `xslt/serialize-html/1000` | 1 | **1.78 (1.00)** |
| `xslt/serialize-html/10000` | 1 | **18.5 (1.00)** |
| `xslt/serialize-json/1000` | 1 | **1.68 (1.00)** |
| `xslt/serialize-json/10000` | 1 | **22.2 (1.00)** |
| `schematron/en16931-ubl/examples` | 19 | **4.62 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | **4.53 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | **0.588 (1.00)** |
| `schematron/en16931-ubl/lines-10` | 1 | **4.66 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | **23.7 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | **199 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | **1.12 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | **12.4 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | **620 (1.00)** |

## Cold start

Wall time in milliseconds of a new process that compiles the program and runs every input of the workload once (median of the runs); in brackets the factor to the fastest. "(AOT cache)": the JVM with a JDK 25 AOT cache, trained once on the Peppol examples.

| Workload | Inputs | Dagný | Dagný (AOT cache) |
|---|---:|---:|---:|
| `xslt/identity/1000` | 1 | 212 (1.65) | **128 (1.00)** |
| `xslt/identity/10000` | 1 | 285 (1.37) | **209 (1.00)** |
| `xslt/identity-rule/1000` | 1 | 243 (1.55) | **157 (1.00)** |
| `xslt/identity-rule/10000` | 1 | 372 (1.24) | **300 (1.00)** |
| `xslt/dispatch/1000` | 1 | 265 (1.47) | **180 (1.00)** |
| `xslt/dispatch/10000` | 1 | 352 (1.27) | **277 (1.00)** |
| `xslt/keys/1000` | 1 | 232 (1.63) | **142 (1.00)** |
| `xslt/keys/10000` | 1 | 315 (1.44) | **218 (1.00)** |
| `xslt/muenchian/1000` | 1 | 248 (1.69) | **146 (1.00)** |
| `xslt/muenchian/10000` | 1 | 343 (1.49) | **230 (1.00)** |
| `xslt/grouping/1000` | 1 | 242 (1.65) | **147 (1.00)** |
| `xslt/grouping/10000` | 1 | 314 (1.46) | **215 (1.00)** |
| `xslt/sort/1000` | 1 | 238 (1.65) | **145 (1.00)** |
| `xslt/sort/10000` | 1 | 308 (1.35) | **228 (1.00)** |
| `xslt/iterate/1000` | 1 | 236 (1.49) | **158 (1.00)** |
| `xslt/iterate/10000` | 1 | 583 (1.14) | **513 (1.00)** |
| `xslt/recursion/1000` | 1 | 300 (1.43) | **209 (1.00)** |
| `xslt/recursion/10000` | 1 | 475 (1.26) | **378 (1.00)** |
| `xslt/serialize-xml/1000` | 1 | 247 (1.63) | **151 (1.00)** |
| `xslt/serialize-xml/10000` | 1 | 329 (1.27) | **259 (1.00)** |
| `xslt/serialize-html/1000` | 1 | 238 (1.63) | **146 (1.00)** |
| `xslt/serialize-html/10000` | 1 | 330 (1.17) | **281 (1.00)** |
| `xslt/serialize-json/1000` | 1 | 256 (1.59) | **161 (1.00)** |
| `xslt/serialize-json/10000` | 1 | 321 (1.32) | **243 (1.00)** |
| `schematron/en16931-ubl/examples` | 19 | 1423 (1.17) | **1215 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | 1395 (1.11) | **1257 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | 877 (1.35) | **652 (1.00)** |
| `schematron/en16931-ubl/lines-10` | 1 | 1206 (1.17) | **1029 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | 1413 (1.25) | **1127 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | 1887 (1.12) | **1683 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | 802 (1.43) | **562 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | 914 (1.34) | **681 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | 1761 (1.06) | **1666 (1.00)** |

## Peak memory (warm process)

Peak resident set size in MiB of the warm measurement process.

| Workload | Dagný |
|---|---:|
| `xslt/identity/1000` | 322.7 |
| `xslt/identity/10000` | 334.4 |
| `xslt/identity-rule/1000` | 359.9 |
| `xslt/identity-rule/10000` | 403.7 |
| `xslt/dispatch/1000` | 339.4 |
| `xslt/dispatch/10000` | 346.5 |
| `xslt/keys/1000` | 325.0 |
| `xslt/keys/10000` | 416.0 |
| `xslt/muenchian/1000` | 336.4 |
| `xslt/muenchian/10000` | 699.6 |
| `xslt/grouping/1000` | 340.4 |
| `xslt/grouping/10000` | 444.1 |
| `xslt/sort/1000` | 333.4 |
| `xslt/sort/10000` | 422.9 |
| `xslt/iterate/1000` | 324.9 |
| `xslt/iterate/10000` | 321.5 |
| `xslt/recursion/1000` | 350.6 |
| `xslt/recursion/10000` | 477.8 |
| `xslt/serialize-xml/1000` | 329.7 |
| `xslt/serialize-xml/10000` | 403.5 |
| `xslt/serialize-html/1000` | 332.0 |
| `xslt/serialize-html/10000` | 464.9 |
| `xslt/serialize-json/1000` | 328.4 |
| `xslt/serialize-json/10000` | 522.5 |
| `schematron/en16931-ubl/examples` | 561.7 |
| `schematron/en16931-cii/examples` | 610.0 |
| `schematron/peppol-bis-ubl/examples` | 516.9 |
| `schematron/en16931-ubl/lines-10` | 648.8 |
| `schematron/en16931-ubl/lines-100` | 498.4 |
| `schematron/en16931-ubl/lines-1000` | 512.0 |
| `schematron/peppol-bis-ubl/lines-10` | 604.1 |
| `schematron/peppol-bis-ubl/lines-100` | 577.8 |
| `schematron/peppol-bis-ubl/lines-1000` | 636.5 |
