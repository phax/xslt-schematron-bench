# xslt-schematron-bench results 2026-12-31 (phoxtrot-only)

Machine: Apple M5, 10 CPUs, 24 GiB, macOS-27.2.1-arm64-arm-64bit-Mach-O.
Runtimes: openjdk version "25.0.5.1" 2026-11-17 LTS OpenJDK Runtime Environment Temurin-25.0.5.1+2 (build 25.0.5.1+2-LTS); go version go1.27.5 darwin/arm64; rustc 1.101.0 (4fe83d837 2026-12-22) (Homebrew).
Settings: 5 warm-up and 5 measurement iterations of at least 1000 ms, 5 cold runs per workload; run from 2026-12-31T12:44:24 to 2026-12-31T12:51:55.

| Implementation | Language | Version | Schematron |
|---|---|---|---|
| phoxtrot | Java | 0.6.1 | SchXslt2 XSLT |

## Summary

Geometric mean of the factor to the fastest implementation, over the workloads an implementation passed (1.00 = always the fastest), and the workloads passed of those run.

| Implementation | Warm XSLT | Warm Schematron | Cold XSLT | Cold Schematron |
|---|---:|---:|---:|---:|
| phoxtrot | 1.00 (24/24) | 1.00 (9/9) | 1.49 (24/24) | 1.36 (9/9) |
| phoxtrot (AOT cache) | - | - | 1.00 (24/24) | 1.00 (9/9) |

A geometric mean only compares implementations over the same workloads where they passed the same ones (in brackets: passed of run); the tables below give every workload.

## Warm (server case)

Milliseconds per operation after the warm-up, mean of the measurement iterations; in brackets the factor to the fastest (1.00 = fastest).

| Workload | Inputs | phoxtrot |
|---|---:|---:|
| `xslt/identity/1000` | 1 | **3.43 (1.00)** |
| `xslt/identity/10000` | 1 | **35.4 (1.00)** |
| `xslt/identity-rule/1000` | 1 | **4.25 (1.00)** |
| `xslt/identity-rule/10000` | 1 | **42.3 (1.00)** |
| `xslt/dispatch/1000` | 1 | **2.80 (1.00)** |
| `xslt/dispatch/10000` | 1 | **26.2 (1.00)** |
| `xslt/keys/1000` | 1 | **1.78 (1.00)** |
| `xslt/keys/10000` | 1 | **19.5 (1.00)** |
| `xslt/muenchian/1000` | 1 | **1.51 (1.00)** |
| `xslt/muenchian/10000` | 1 | **17.2 (1.00)** |
| `xslt/grouping/1000` | 1 | **1.61 (1.00)** |
| `xslt/grouping/10000` | 1 | **18.2 (1.00)** |
| `xslt/sort/1000` | 1 | **1.51 (1.00)** |
| `xslt/sort/10000` | 1 | **18.5 (1.00)** |
| `xslt/iterate/1000` | 1 | **1.69 (1.00)** |
| `xslt/iterate/10000` | 1 | **15.7 (1.00)** |
| `xslt/recursion/1000` | 1 | **2.76 (1.00)** |
| `xslt/recursion/10000` | 1 | **31.2 (1.00)** |
| `xslt/serialize-xml/1000` | 1 | **2.00 (1.00)** |
| `xslt/serialize-xml/10000` | 1 | **22.0 (1.00)** |
| `xslt/serialize-html/1000` | 1 | **2.16 (1.00)** |
| `xslt/serialize-html/10000` | 1 | **24.0 (1.00)** |
| `xslt/serialize-json/1000` | 1 | **2.13 (1.00)** |
| `xslt/serialize-json/10000` | 1 | **23.6 (1.00)** |
| `schematron/en16931-ubl/examples` | 19 | **0.874 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | **1.04 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | **0.328 (1.00)** |
| `schematron/en16931-ubl/lines-10` | 1 | **1.09 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | **5.79 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | **56.5 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | **0.533 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | **2.95 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | **29.1 (1.00)** |

## Cold start

Wall time in milliseconds of a new process that compiles the program and runs every input of the workload once (median of the runs); in brackets the factor to the fastest. "(AOT cache)": the JVM with a JDK 25 AOT cache, trained once on the Peppol examples.

| Workload | Inputs | phoxtrot | phoxtrot (AOT cache) |
|---|---:|---:|---:|
| `xslt/identity/1000` | 1 | 204 (1.61) | **126 (1.00)** |
| `xslt/identity/10000` | 1 | 291 (1.21) | **241 (1.00)** |
| `xslt/identity-rule/1000` | 1 | 228 (1.59) | **143 (1.00)** |
| `xslt/identity-rule/10000` | 1 | 349 (1.23) | **282 (1.00)** |
| `xslt/dispatch/1000` | 1 | 219 (1.69) | **130 (1.00)** |
| `xslt/dispatch/10000` | 1 | 342 (1.40) | **244 (1.00)** |
| `xslt/keys/1000` | 1 | 200 (1.64) | **122 (1.00)** |
| `xslt/keys/10000` | 1 | 300 (1.46) | **206 (1.00)** |
| `xslt/muenchian/1000` | 1 | 210 (1.66) | **126 (1.00)** |
| `xslt/muenchian/10000` | 1 | 292 (1.42) | **206 (1.00)** |
| `xslt/grouping/1000` | 1 | 202 (1.69) | **119 (1.00)** |
| `xslt/grouping/10000` | 1 | 294 (1.43) | **206 (1.00)** |
| `xslt/sort/1000` | 1 | 205 (1.69) | **122 (1.00)** |
| `xslt/sort/10000` | 1 | 290 (1.38) | **210 (1.00)** |
| `xslt/iterate/1000` | 1 | 206 (1.60) | **128 (1.00)** |
| `xslt/iterate/10000` | 1 | 278 (1.50) | **185 (1.00)** |
| `xslt/recursion/1000` | 1 | 237 (1.57) | **152 (1.00)** |
| `xslt/recursion/10000` | 1 | 382 (1.29) | **297 (1.00)** |
| `xslt/serialize-xml/1000` | 1 | 223 (1.72) | **130 (1.00)** |
| `xslt/serialize-xml/10000` | 1 | 332 (1.25) | **265 (1.00)** |
| `xslt/serialize-html/1000` | 1 | 230 (1.55) | **148 (1.00)** |
| `xslt/serialize-html/10000` | 1 | 369 (1.36) | **270 (1.00)** |
| `xslt/serialize-json/1000` | 1 | 220 (1.68) | **131 (1.00)** |
| `xslt/serialize-json/10000` | 1 | 326 (1.29) | **253 (1.00)** |
| `schematron/en16931-ubl/examples` | 19 | 670 (1.26) | **530 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | 815 (1.18) | **692 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | 403 (1.43) | **283 (1.00)** |
| `schematron/en16931-ubl/lines-10` | 1 | 548 (1.40) | **392 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | 618 (1.42) | **435 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | 895 (1.31) | **684 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | 367 (1.50) | **244 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | 420 (1.54) | **273 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | 548 (1.26) | **435 (1.00)** |

## Peak memory (warm process)

Peak resident set size in MiB of the warm measurement process.

| Workload | phoxtrot |
|---|---:|
| `xslt/identity/1000` | 422.7 |
| `xslt/identity/10000` | 1118.5 |
| `xslt/identity-rule/1000` | 428.8 |
| `xslt/identity-rule/10000` | 1120.8 |
| `xslt/dispatch/1000` | 361.8 |
| `xslt/dispatch/10000` | 993.7 |
| `xslt/keys/1000` | 358.7 |
| `xslt/keys/10000` | 715.7 |
| `xslt/muenchian/1000` | 388.1 |
| `xslt/muenchian/10000` | 682.7 |
| `xslt/grouping/1000` | 473.9 |
| `xslt/grouping/10000` | 863.0 |
| `xslt/sort/1000` | 467.9 |
| `xslt/sort/10000` | 719.4 |
| `xslt/iterate/1000` | 388.8 |
| `xslt/iterate/10000` | 882.9 |
| `xslt/recursion/1000` | 434.4 |
| `xslt/recursion/10000` | 977.7 |
| `xslt/serialize-xml/1000` | 463.6 |
| `xslt/serialize-xml/10000` | 1043.8 |
| `xslt/serialize-html/1000` | 389.4 |
| `xslt/serialize-html/10000` | 1035.1 |
| `xslt/serialize-json/1000` | 474.8 |
| `xslt/serialize-json/10000` | 956.1 |
| `schematron/en16931-ubl/examples` | 544.1 |
| `schematron/en16931-cii/examples` | 438.6 |
| `schematron/peppol-bis-ubl/examples` | 1080.4 |
| `schematron/en16931-ubl/lines-10` | 498.8 |
| `schematron/en16931-ubl/lines-100` | 426.7 |
| `schematron/en16931-ubl/lines-1000` | 690.7 |
| `schematron/peppol-bis-ubl/lines-10` | 677.1 |
| `schematron/peppol-bis-ubl/lines-100` | 548.2 |
| `schematron/peppol-bis-ubl/lines-1000` | 585.3 |
