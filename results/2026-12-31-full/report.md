# xslt-schematron-bench results 2026-12-31 (full)

Machine: Apple M5, 10 CPUs, 24 GiB, macOS-27.2.1-arm64-arm-64bit-Mach-O.
Runtimes: openjdk version "25.0.5.1" 2026-11-17 LTS OpenJDK Runtime Environment Temurin-25.0.5.1+2 (build 25.0.5.1+2-LTS); go version go1.27.5 darwin/arm64; rustc 1.101.0 (4fe83d837 2026-12-22) (Homebrew).
Settings: 5 warm-up and 5 measurement iterations of at least 1000 ms, 5 cold runs per workload; run from 2026-12-31T18:02:53 to 2026-12-31T19:19:03.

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

| Implementation | Warm XSLT | Warm Schematron | Cold XSLT | Cold Schematron |
|---|---:|---:|---:|---:|
| phoxtrot | 1.17 (37/37) | 1.76 (9/9) | 8.75 (37/37) | 33.97 (9/9) |
| Saxon-HE | 1.48 (37/37) | 2.94 (9/9) | 13.12 (37/37) | 54.49 (9/9) |
| Dagný | 1.20 (33/37) | 7.21 (9/9) | 12.76 (33/37) | 73.34 (9/9) |
| go-xslt | 1.58 (33/37) | 26.11 (9/9) | 1.18 (33/37) | 8.17 (9/9) |
| rustic-xslt | 11.39 (28/37) | 67.33 (9/9) | 4.23 (28/37) | 19.32 (9/9) |
| valmatik | - | 1.01 (9/9) | - | 1.00 (9/9) |
| phoxtrot (AOT cache) | - | - | 6.64 (37/37) | 24.68 (9/9) |
| Saxon-HE (AOT cache) | - | - | 12.28 (37/37) | 50.76 (9/9) |
| Dagný (AOT cache) | - | - | 9.59 (33/37) | 60.19 (9/9) |

A geometric mean only compares implementations over the same workloads where they passed the same ones (in brackets: passed of run); the tables below give every workload.

### By group

The same geometric means per group of workloads.

| Implementation | Warm Invoice XSLT | Warm DocBook | Warm HL7 CDA | Warm Schematron | Cold Invoice XSLT | Cold DocBook | Cold HL7 CDA | Cold Schematron |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| phoxtrot | 1.20 (32/32) | 1.00 (4/4) | 1.13 (1/1) | 1.76 (9/9) | 11.28 (32/32) | 1.03 (4/4) | 13.65 (1/1) | 33.97 (9/9) |
| Saxon-HE | 1.48 (32/32) | 1.57 (4/4) | 1.25 (1/1) | 2.94 (9/9) | 16.77 (32/32) | 1.65 (4/4) | 20.34 (1/1) | 54.49 (9/9) |
| Dagný | 1.20 (32/32) | - (0/4) | 1.16 (1/1) | 7.21 (9/9) | 12.53 (32/32) | - (0/4) | 23.06 (1/1) | 73.34 (9/9) |
| go-xslt | 1.60 (32/32) | - (0/4) | 1.00 (1/1) | 26.11 (9/9) | 1.19 (32/32) | - (0/4) | 1.00 (1/1) | 8.17 (9/9) |
| rustic-xslt | 11.39 (28/32) | - (0/4) | - (0/1) | 67.33 (9/9) | 4.23 (28/32) | - (0/4) | - (0/1) | 19.32 (9/9) |
| valmatik | - | - | - | 1.01 (9/9) | - | - | - | 1.00 (9/9) |
| phoxtrot (AOT cache) | - | - | - | - | 8.21 (32/32) | 1.02 (4/4) | 12.87 (1/1) | 24.68 (9/9) |
| Saxon-HE (AOT cache) | - | - | - | - | 15.57 (32/32) | 1.63 (4/4) | 19.66 (1/1) | 50.76 (9/9) |
| Dagný (AOT cache) | - | - | - | - | 9.39 (32/32) | - (0/4) | 19.19 (1/1) | 60.19 (9/9) |

## Warm (server case)

Milliseconds per operation after the warm-up, mean of the measurement iterations; in brackets the factor to the fastest (1.00 = fastest).

| Workload | Inputs | phoxtrot | Saxon-HE | Dagný | go-xslt | rustic-xslt | valmatik |
|---|---:|---:|---:|---:|---:|---:|---:|
| `xslt/identity/1000` | 1 | 3.38 (1.27) | 3.60 (1.36) | **2.65 (1.00)** | 3.11 (1.17) | 6.55 (2.47) | - |
| `xslt/identity/10000` | 1 | 35.3 (1.23) | 39.2 (1.37) | 29.1 (1.01) | **28.7 (1.00)** | 68.8 (2.40) | - |
| `xslt/identity-rule/1000` | 1 | 4.51 (1.61) | 4.52 (1.61) | 3.71 (1.32) | **2.80 (1.00)** | 20.5 (7.30) | - |
| `xslt/identity-rule/10000` | 1 | 42.2 (1.64) | 47.9 (1.86) | 38.9 (1.51) | **25.7 (1.00)** | 213 (8.31) | - |
| `xslt/dispatch/1000` | 1 | 2.49 (1.21) | 2.48 (1.21) | **2.06 (1.00)** | 188 (91.63) | 603 (293.20) | - |
| `xslt/dispatch/10000` | 1 | 27.8 (1.25) | 27.7 (1.25) | **22.2 (1.00)** | 21510 (968.87) | 61907 (2788.43) | - |
| `xslt/keys/1000` | 1 | 1.85 (1.30) | 2.37 (1.67) | **1.42 (1.00)** | 1.51 (1.06) | 13.6 (9.55) | - |
| `xslt/keys/10000` | 1 | 19.9 (1.41) | 24.6 (1.74) | 16.3 (1.15) | **14.2 (1.00)** | 663 (46.80) | - |
| `xslt/muenchian/1000` | 1 | 1.66 (1.29) | 2.02 (1.58) | 1.33 (1.03) | **1.28 (1.00)** | 35.5 (27.67) | - |
| `xslt/muenchian/10000` | 1 | 18.4 (1.52) | 20.8 (1.72) | 22.7 (1.87) | **12.1 (1.00)** | 3143 (259.19) | - |
| `xslt/grouping/1000` | 1 | 1.76 (1.33) | 2.14 (1.62) | **1.32 (1.00)** | 1.60 (1.21) | 3.48 (2.64) | - |
| `xslt/grouping/10000` | 1 | 18.5 (1.20) | 22.7 (1.48) | **15.3 (1.00)** | 17.1 (1.11) | 38.6 (2.52) | - |
| `xslt/sort/1000` | 1 | 1.58 (1.21) | 2.08 (1.60) | **1.30 (1.00)** | 1.40 (1.07) | 2.33 (1.78) | - |
| `xslt/sort/10000` | 1 | 19.2 (1.29) | 22.6 (1.51) | 16.0 (1.07) | **14.9 (1.00)** | 27.9 (1.87) | - |
| `xslt/iterate/1000` | 1 | 1.84 (1.20) | 3.68 (2.40) | 2.48 (1.62) | **1.53 (1.00)** | 12.2 (7.96) | - |
| `xslt/iterate/10000` | 1 | 17.3 (1.17) | 174 (11.81) | 126 (8.53) | **14.8 (1.00)** | 944 (63.94) | - |
| `xslt/recursion/1000` | 1 | 3.02 (1.07) | **2.82 (1.00)** | 3.35 (1.19) | 5.08 (1.80) | 14.5 (5.16) | - |
| `xslt/recursion/10000` | 1 | 32.0 (1.10) | **29.0 (1.00)** | 35.3 (1.22) | 48.7 (1.68) | 161 (5.54) | - |
| `xslt/serialize-xml/1000` | 1 | **2.12 (1.00)** | 2.75 (1.30) | 2.16 (1.02) | 2.15 (1.02) | 5.76 (2.72) | - |
| `xslt/serialize-xml/10000` | 1 | 23.0 (1.19) | 27.8 (1.43) | 20.5 (1.06) | **19.4 (1.00)** | 58.6 (3.02) | - |
| `xslt/serialize-html/1000` | 1 | 2.22 (1.15) | 2.96 (1.53) | **1.93 (1.00)** | 2.16 (1.12) | WRONG | - |
| `xslt/serialize-html/10000` | 1 | 27.3 (1.44) | 31.7 (1.68) | **18.9 (1.00)** | 20.0 (1.06) | WRONG | - |
| `xslt/serialize-json/1000` | 1 | 2.25 (1.33) | 2.89 (1.70) | **1.69 (1.00)** | 2.24 (1.32) | ERROR | - |
| `xslt/serialize-json/10000` | 1 | 23.9 (1.14) | 30.7 (1.46) | 24.3 (1.16) | **21.0 (1.00)** | ERROR | - |
| `xslt/text-report-v1/1000` | 1 | **4.59 (1.00)** | 5.58 (1.22) | 4.75 (1.03) | 5.24 (1.14) | 53.3 (11.61) | - |
| `xslt/text-report-v1/10000` | 1 | 54.6 (1.00) | **54.4 (1.00)** | 55.9 (1.03) | 64.0 (1.18) | 3604 (66.29) | - |
| `xslt/text-report-v3/1000` | 1 | **8.99 (1.00)** | 9.29 (1.03) | 9.84 (1.09) | 13.4 (1.49) | 48.3 (5.37) | - |
| `xslt/text-report-v3/10000` | 1 | 100 (1.13) | **88.4 (1.00)** | 171 (1.93) | 146 (1.65) | 352 (3.98) | - |
| `xslt/html-page-v1/1000` | 1 | 5.04 (1.03) | 5.27 (1.08) | **4.90 (1.00)** | 5.59 (1.14) | 50.0 (10.21) | - |
| `xslt/html-page-v1/10000` | 1 | 58.7 (1.02) | **57.4 (1.00)** | 59.7 (1.04) | 60.4 (1.05) | 3482 (60.70) | - |
| `xslt/html-page-v3/1000` | 1 | **6.55 (1.00)** | 7.94 (1.21) | 7.03 (1.07) | 7.13 (1.09) | 25.0 (3.82) | - |
| `xslt/html-page-v3/10000` | 1 | **67.7 (1.00)** | 80.6 (1.19) | 70.7 (1.04) | 72.4 (1.07) | 268 (3.95) | - |
| `docbook/docbook-xsl/documents` | 6 | **5.13 (1.00)** | 7.67 (1.49) | WRONG | WRONG | ERROR | - |
| `docbook/docbook-xsl/large-table` | 1 | **2018 (1.00)** | 3161 (1.57) | ERROR | ERROR | ERROR | - |
| `docbook/xslTNG/documents` | 6 | **25.4 (1.00)** | 42.0 (1.65) | ERROR | ERROR | ERROR | - |
| `docbook/xslTNG/large-table` | 1 | **3647 (1.00)** | 5657 (1.55) | ERROR | ERROR | ERROR | - |
| `hl7/cda/documents` | 7 | 5.16 (1.13) | 5.71 (1.25) | 5.29 (1.16) | **4.55 (1.00)** | ERROR | - |
| `schematron/en16931-ubl/examples` | 19 | 1.00 (1.33) | 1.61 (2.15) | 5.30 (7.06) | 3.39 (4.51) | 13.3 (17.70) | **0.751 (1.00)** |
| `schematron/en16931-cii/examples` | 16 | 1.16 (3.35) | 1.42 (4.11) | 5.97 (17.27) | 5.49 (15.89) | 17.3 (49.95) | **0.346 (1.00)** |
| `schematron/peppol-bis-ubl/examples` | 10 | **0.311 (1.00)** | 0.575 (1.85) | 0.651 (2.09) | 14.2 (45.61) | 29.1 (93.59) | 0.348 (1.12) |
| `schematron/en16931-ubl/lines-10` | 1 | 1.37 (2.45) | 2.03 (3.64) | 5.82 (10.42) | 4.65 (8.31) | 22.0 (39.39) | **0.559 (1.00)** |
| `schematron/en16931-ubl/lines-100` | 1 | 6.06 (1.69) | 12.7 (3.54) | 25.6 (7.12) | 24.2 (6.73) | 130 (36.12) | **3.59 (1.00)** |
| `schematron/en16931-ubl/lines-1000` | 1 | 60.0 (1.67) | 120 (3.33) | 212 (5.90) | 219 (6.09) | 1773 (49.29) | **36.0 (1.00)** |
| `schematron/peppol-bis-ubl/lines-10` | 1 | 0.938 (2.12) | 0.980 (2.21) | 1.12 (2.52) | 35.6 (80.37) | 57.0 (128.65) | **0.443 (1.00)** |
| `schematron/peppol-bis-ubl/lines-100` | 1 | 3.40 (1.56) | 6.34 (2.90) | 11.3 (5.17) | 286 (130.85) | 386 (176.98) | **2.18 (1.00)** |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | 33.2 (1.59) | 75.4 (3.61) | 753 (36.02) | 10046 (480.67) | 4497 (215.16) | **20.9 (1.00)** |

Not passed:

* `xslt/serialize-html/1000` rustic-xslt: WRONG - invoice-1000.xml: output differs (83778 against 83793 characters)
* `xslt/serialize-html/10000` rustic-xslt: WRONG - invoice-10000.xml: output differs (846178 against 846193 characters)
* `xslt/serialize-json/1000` rustic-xslt: ERROR - RUST_XSLT_UNSUPPORTED (0:0): unsupported output method
* `xslt/serialize-json/10000` rustic-xslt: ERROR - RUST_XSLT_UNSUPPORTED (0:0): unsupported output method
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
| `xslt/identity/1000` | 1 | 207 (14.30) | 291 (20.13) | 220 (15.20) | **14.5 (1.00)** | 15.9 (1.10) | - | 135 (9.35) | 255 (17.64) | 132 (9.14) |
| `xslt/identity/10000` | 1 | 317 (6.59) | 402 (8.35) | 303 (6.29) | **48.1 (1.00)** | 82.6 (1.72) | - | 256 (5.31) | 386 (8.02) | 215 (4.47) |
| `xslt/identity-rule/1000` | 1 | 237 (16.97) | 364 (26.05) | 256 (18.29) | **14.0 (1.00)** | 33.6 (2.41) | - | 154 (10.99) | 323 (23.11) | 164 (11.70) |
| `xslt/identity-rule/10000` | 1 | 398 (8.68) | 523 (11.40) | 389 (8.48) | **45.9 (1.00)** | 227 (4.96) | - | 306 (6.67) | 438 (9.55) | 313 (6.81) |
| `xslt/dispatch/1000` | 1 | 234 (1.68) | 358 (2.57) | 268 (1.93) | 199 (1.43) | 615 (4.42) | - | **139 (1.00)** | 322 (2.31) | 177 (1.27) |
| `xslt/dispatch/10000` | 1 | 335 (1.32) | 483 (1.90) | 385 (1.51) | 20939 (82.28) | 62098 (244.03) | - | **254 (1.00)** | 406 (1.59) | 283 (1.11) |
| `xslt/keys/1000` | 1 | 212 (14.66) | 355 (24.56) | 241 (16.64) | **14.5 (1.00)** | 24.2 (1.67) | - | 123 (8.49) | 322 (22.23) | 158 (10.91) |
| `xslt/keys/10000` | 1 | 317 (10.95) | 469 (16.19) | 316 (10.91) | **29.0 (1.00)** | 710 (24.51) | - | 221 (7.63) | 444 (15.31) | 228 (7.85) |
| `xslt/muenchian/1000` | 1 | 215 (14.33) | 388 (25.84) | 245 (16.32) | **15.0 (1.00)** | 46.5 (3.09) | - | 139 (9.27) | 368 (24.45) | 148 (9.86) |
| `xslt/muenchian/10000` | 1 | 340 (11.64) | 485 (16.60) | 375 (12.83) | **29.2 (1.00)** | 3281 (112.33) | - | 237 (8.10) | 449 (15.37) | 287 (9.84) |
| `xslt/grouping/1000` | 1 | 213 (14.12) | 409 (27.04) | 279 (18.44) | **15.1 (1.00)** | 16.5 (1.09) | - | 129 (8.55) | 389 (25.73) | 169 (11.18) |
| `xslt/grouping/10000` | 1 | 383 (11.88) | 526 (16.32) | 349 (10.82) | **32.2 (1.00)** | 61.0 (1.89) | - | 271 (8.41) | 537 (16.66) | 269 (8.34) |
| `xslt/sort/1000` | 1 | 222 (24.86) | 422 (47.35) | 255 (28.59) | 14.5 (1.63) | **8.92 (1.00)** | - | 153 (17.10) | 353 (39.60) | 165 (18.49) |
| `xslt/sort/10000` | 1 | 369 (12.30) | 504 (16.79) | 364 (12.14) | **30.0 (1.00)** | 46.6 (1.55) | - | 250 (8.31) | 451 (15.01) | 314 (10.44) |
| `xslt/iterate/1000` | 1 | 299 (21.10) | 426 (30.12) | 277 (19.55) | **14.1 (1.00)** | 24.2 (1.71) | - | 161 (11.36) | 389 (27.52) | 223 (15.77) |
| `xslt/iterate/10000` | 1 | 363 (12.41) | 753 (25.73) | 661 (22.59) | **29.3 (1.00)** | 891 (30.43) | - | 260 (8.87) | 680 (23.25) | 561 (19.15) |
| `xslt/recursion/1000` | 1 | 262 (17.12) | 477 (31.19) | 361 (23.61) | **15.3 (1.00)** | 24.1 (1.58) | - | 202 (13.22) | 432 (28.24) | 290 (18.99) |
| `xslt/recursion/10000` | 1 | 588 (8.98) | 639 (9.77) | 580 (8.87) | **65.4 (1.00)** | 171 (2.62) | - | 442 (6.76) | 620 (9.48) | 524 (8.01) |
| `xslt/serialize-xml/1000` | 1 | 256 (15.55) | 465 (28.28) | 328 (19.91) | 22.4 (1.36) | **16.5 (1.00)** | - | 157 (9.52) | 503 (30.55) | 193 (11.70) |
| `xslt/serialize-xml/10000` | 1 | 450 (12.95) | 590 (16.98) | 401 (11.53) | **34.8 (1.00)** | 98.3 (2.83) | - | 355 (10.23) | 522 (15.02) | 345 (9.93) |
| `xslt/serialize-html/1000` | 1 | 256 (17.25) | 439 (29.50) | 310 (20.83) | **14.9 (1.00)** | WRONG | - | 182 (12.25) | 454 (30.53) | 187 (12.60) |
| `xslt/serialize-html/10000` | 1 | 465 (12.66) | 629 (17.11) | 385 (10.47) | **36.7 (1.00)** | WRONG | - | 386 (10.50) | 532 (14.49) | 341 (9.29) |
| `xslt/serialize-json/1000` | 1 | 260 (17.92) | 504 (34.70) | 281 (19.36) | **14.5 (1.00)** | ERROR | - | 188 (12.96) | 415 (28.55) | 183 (12.58) |
| `xslt/serialize-json/10000` | 1 | 389 (11.20) | 727 (20.90) | 478 (13.75) | **34.8 (1.00)** | ERROR | - | 340 (9.76) | 579 (16.65) | 329 (9.45) |
| `xslt/text-report-v1/1000` | 1 | 318 (14.07) | 509 (22.53) | 416 (18.42) | **22.6 (1.00)** | 70.4 (3.11) | - | 269 (11.92) | 622 (27.50) | 328 (14.52) |
| `xslt/text-report-v1/10000` | 1 | 691 (9.46) | 801 (10.97) | 781 (10.70) | **73.0 (1.00)** | 3463 (47.44) | - | 546 (7.48) | 752 (10.30) | 621 (8.51) |
| `xslt/text-report-v3/1000` | 1 | 404 (13.82) | 588 (20.10) | 547 (18.70) | **29.2 (1.00)** | 47.0 (1.61) | - | 345 (11.79) | 662 (22.66) | 455 (15.56) |
| `xslt/text-report-v3/10000` | 1 | 809 (5.77) | 959 (6.83) | 952 (6.78) | **140 (1.00)** | 369 (2.63) | - | 727 (5.18) | 847 (6.03) | 922 (6.56) |
| `xslt/html-page-v1/1000` | 1 | 359 (16.37) | 525 (23.94) | 445 (20.32) | **21.9 (1.00)** | 69.2 (3.16) | - | 287 (13.11) | 521 (23.77) | 315 (14.35) |
| `xslt/html-page-v1/10000` | 1 | 770 (10.57) | 775 (10.64) | 733 (10.06) | **72.9 (1.00)** | 3407 (46.75) | - | 585 (8.03) | 742 (10.18) | 707 (9.70) |
| `xslt/html-page-v3/1000` | 1 | 398 (18.14) | 583 (26.57) | 460 (20.99) | **21.9 (1.00)** | 39.1 (1.79) | - | 347 (15.81) | 584 (26.64) | 408 (18.59) |
| `xslt/html-page-v3/10000` | 1 | 877 (9.52) | 1009 (10.95) | 831 (9.02) | **92.1 (1.00)** | 282 (3.06) | - | 724 (7.86) | 854 (9.27) | 732 (7.95) |
| `docbook/docbook-xsl/documents` | 6 | 920 (1.09) | 1850 (2.19) | WRONG | WRONG | ERROR | - | **845 (1.00)** | 1686 (1.99) | WRONG |
| `docbook/docbook-xsl/large-table` | 1 | **3198 (1.00)** | 5026 (1.57) | ERROR | ERROR | ERROR | - | 3429 (1.07) | 4885 (1.53) | ERROR |
| `docbook/xslTNG/documents` | 6 | 1641 (1.03) | 2281 (1.43) | ERROR | ERROR | ERROR | - | **1594 (1.00)** | 2275 (1.43) | ERROR |
| `docbook/xslTNG/large-table` | 1 | **5613 (1.00)** | 8431 (1.50) | ERROR | ERROR | ERROR | - | 5768 (1.03) | 9114 (1.62) | ERROR |
| `hl7/cda/documents` | 7 | 637 (13.65) | 948 (20.34) | 1075 (23.06) | **46.6 (1.00)** | ERROR | - | 600 (12.87) | 917 (19.66) | 895 (19.19) |
| `schematron/en16931-ubl/examples` | 19 | 976 (31.04) | 1553 (49.41) | 1867 (59.39) | 102 (3.24) | 368 (11.71) | **31.4 (1.00)** | 720 (22.91) | 1364 (43.39) | 1575 (50.12) |
| `schematron/en16931-cii/examples` | 16 | 951 (41.13) | 1332 (57.61) | 1785 (77.17) | 107 (4.65) | 333 (14.41) | **23.1 (1.00)** | 853 (36.89) | 1247 (53.93) | 1632 (70.59) |
| `schematron/peppol-bis-ubl/examples` | 10 | 516 (33.56) | 856 (55.66) | 1126 (73.20) | 168 (10.90) | 337 (21.89) | **15.4 (1.00)** | 360 (23.44) | 858 (55.82) | 785 (51.02) |
| `schematron/en16931-ubl/lines-10` | 1 | 743 (45.17) | 1190 (72.34) | 1509 (91.71) | 35.0 (2.13) | 114 (6.95) | **16.4 (1.00)** | 468 (28.43) | 1153 (70.08) | 1262 (76.74) |
| `schematron/en16931-ubl/lines-100` | 1 | 792 (48.19) | 1364 (83.04) | 1690 (102.88) | 55.3 (3.37) | 214 (13.04) | **16.4 (1.00)** | 590 (35.90) | 1216 (74.01) | 1459 (88.81) |
| `schematron/en16931-ubl/lines-1000` | 1 | 1238 (26.41) | 1705 (36.37) | 2442 (52.09) | 253 (5.39) | 1932 (41.21) | **46.9 (1.00)** | 843 (17.99) | 1616 (34.46) | 2134 (45.51) |
| `schematron/peppol-bis-ubl/lines-10` | 1 | 467 (36.97) | 804 (63.71) | 978 (77.46) | 52.4 (4.15) | 96.5 (7.64) | **12.6 (1.00)** | 332 (26.29) | 726 (57.53) | 712 (56.42) |
| `schematron/peppol-bis-ubl/lines-100` | 1 | 494 (30.01) | 854 (51.91) | 1237 (75.17) | 300 (18.21) | 409 (24.86) | **16.4 (1.00)** | 359 (21.85) | 821 (49.89) | 836 (50.82) |
| `schematron/peppol-bis-ubl/lines-1000` | 1 | 697 (22.03) | 1171 (37.01) | 2023 (63.96) | 10708 (338.47) | 4520 (142.89) | **31.6 (1.00)** | 515 (16.27) | 1056 (33.37) | 2044 (64.60) |

Not passed:

* `xslt/serialize-html/1000` rustic-xslt: WRONG - invoice-1000.xml: output differs (83778 against 83793 characters)
* `xslt/serialize-html/10000` rustic-xslt: WRONG - invoice-10000.xml: output differs (846178 against 846193 characters)
* `xslt/serialize-json/1000` rustic-xslt: ERROR - RUST_XSLT_UNSUPPORTED (0:0): unsupported output method
* `xslt/serialize-json/10000` rustic-xslt: ERROR - RUST_XSLT_UNSUPPORTED (0:0): unsupported output method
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
| `xslt/identity/1000` | 430.1 | 367.0 | 329.3 | 39.6 | 12.9 |  |
| `xslt/identity/10000` | 1126.3 | 403.4 | 335.4 | 199.9 | 502.9 |  |
| `xslt/identity-rule/1000` | 417.3 | 369.0 | 362.2 | 41.4 | 11.5 |  |
| `xslt/identity-rule/10000` | 1100.0 | 406.8 | 403.2 | 189.1 | 348.2 |  |
| `xslt/dispatch/1000` | 353.8 | 374.5 | 342.2 | 32.2 | 10.0 |  |
| `xslt/dispatch/10000` | 799.2 | 375.5 | 345.9 | 117.5 | 213.1 |  |
| `xslt/keys/1000` | 353.2 | 360.8 | 332.0 | 34.2 | 283.3 |  |
| `xslt/keys/10000` | 611.1 | 371.6 | 408.7 | 101.2 | 153.4 |  |
| `xslt/muenchian/1000` | 403.5 | 362.0 | 335.6 | 35.2 | 277.7 |  |
| `xslt/muenchian/10000` | 669.6 | 368.3 | 641.3 | 102.3 | 123.9 |  |
| `xslt/grouping/1000` | 345.2 | 362.4 | 343.9 | 34.3 | 14.6 |  |
| `xslt/grouping/10000` | 786.6 | 374.0 | 445.1 | 104.3 | 237.4 |  |
| `xslt/sort/1000` | 389.8 | 364.2 | 332.4 | 35.9 | 9.3 |  |
| `xslt/sort/10000` | 808.4 | 370.2 | 426.7 | 124.5 | 244.6 |  |
| `xslt/iterate/1000` | 388.9 | 448.6 | 325.7 | 33.0 | 10.1 |  |
| `xslt/iterate/10000` | 555.2 | 366.5 | 327.1 | 134.0 | 47.1 |  |
| `xslt/recursion/1000` | 424.5 | 377.5 | 359.1 | 32.7 | 9.9 |  |
| `xslt/recursion/10000` | 996.9 | 373.2 | 470.7 | 122.0 | 235.3 |  |
| `xslt/serialize-xml/1000` | 452.3 | 374.5 | 333.0 | 37.0 | 11.3 |  |
| `xslt/serialize-xml/10000` | 943.7 | 385.1 | 392.3 | 125.8 | 243.8 |  |
| `xslt/serialize-html/1000` | 457.1 | 361.2 | 333.9 | 33.9 |  |  |
| `xslt/serialize-html/10000` | 1057.1 | 382.9 | 358.6 | 129.7 |  |  |
| `xslt/serialize-json/1000` | 480.0 | 366.0 | 331.8 | 34.0 |  |  |
| `xslt/serialize-json/10000` | 976.7 | 376.7 | 524.0 | 127.3 |  |  |
| `xslt/text-report-v1/1000` | 419.5 | 363.9 | 361.5 | 34.8 | 278.6 |  |
| `xslt/text-report-v1/10000` | 993.5 | 453.6 | 682.8 | 134.8 | 137.5 |  |
| `xslt/text-report-v3/1000` | 433.6 | 450.2 | 443.3 | 36.7 | 12.6 |  |
| `xslt/text-report-v3/10000` | 1113.0 | 407.4 | 417.7 | 122.1 | 169.3 |  |
| `xslt/html-page-v1/1000` | 532.6 | 376.7 | 378.9 | 40.2 | 262.4 |  |
| `xslt/html-page-v1/10000` | 1083.4 | 421.4 | 589.4 | 181.4 | 142.2 |  |
| `xslt/html-page-v3/1000` | 486.3 | 366.9 | 373.5 | 40.4 | 11.9 |  |
| `xslt/html-page-v3/10000` | 1173.2 | 410.0 | 594.0 | 185.3 | 183.8 |  |
| `docbook/docbook-xsl/documents` | 451.5 | 510.8 |  |  |  |  |
| `docbook/docbook-xsl/large-table` | 998.1 | 624.4 |  |  |  |  |
| `docbook/xslTNG/documents` | 657.4 | 418.8 |  |  |  |  |
| `docbook/xslTNG/large-table` | 1430.1 | 807.8 |  |  |  |  |
| `hl7/cda/documents` | 556.9 | 392.9 | 631.6 | 46.0 |  |  |
| `schematron/en16931-ubl/examples` | 558.7 | 655.9 | 526.6 | 63.2 | 88.7 | 11.6 |
| `schematron/en16931-cii/examples` | 605.2 | 439.7 | 577.8 | 51.3 | 66.7 | 7.7 |
| `schematron/peppol-bis-ubl/examples` | 672.4 | 576.4 | 510.9 | 33.5 | 28.3 | 6.4 |
| `schematron/en16931-ubl/lines-10` | 574.6 | 436.4 | 574.8 | 55.2 | 83.4 | 7.9 |
| `schematron/en16931-ubl/lines-100` | 439.1 | 440.5 | 481.2 | 62.8 | 89.8 | 8.6 |
| `schematron/en16931-ubl/lines-1000` | 689.1 | 525.1 | 565.3 | 120.8 | 690.5 | 17.5 |
| `schematron/peppol-bis-ubl/lines-10` | 997.2 | 495.0 | 608.3 | 32.9 | 27.0 | 6.1 |
| `schematron/peppol-bis-ubl/lines-100` | 548.2 | 416.2 | 435.8 | 35.6 | 31.1 | 6.5 |
| `schematron/peppol-bis-ubl/lines-1000` | 581.8 | 426.7 | 540.8 | 68.5 | 320.4 | 11.6 |
