# Driver protocol

Every implementation has a driver: a command line program that `bench.py` starts once per measurement.
The drivers of all languages behave alike, so the numbers mean the same.

## Command line

```
driver --version
driver --kind xslt|schematron --program FILE --inputs LIST --result-dir DIR
       [--warmup N] [--iterations N] [--iteration-ms MS] [--cold]
```

* `--version` prints the version of the measured processor (one line) and exits.
* `--kind` is the kind of workload.
  A driver that cannot run a kind exits with an error (the runner does not call it for kinds missing in `implementations.json`).
* `--program` is the stylesheet (XSLT workloads), or for Schematron the compiled `schema.xsl` (implementations with `"schematron": "xslt"`) or the schema `schema.sch` (`"native"`).
* `--inputs` is a text file with the absolute path of one input document per line.
* `--result-dir` is the directory for the results of the first pass.
* `--warmup`, `--iterations`, `--iteration-ms` default to 5, 5 and 1000.
* `--cold` stops after the first pass.

## Steps

1. Read all inputs into memory (not timed).
2. Compile the program once (timed: `compileMs`).
   The absolute `file:` URI of the program is its base URI: imported and included modules and the documents it reads (`doc()`, `document()`) are local files relative to it, which the driver lets the processor read (also external entities declared in a stylesheet module).
   The `file:` URI of an input is its document URI.
3. First pass: run one operation per input (timed together: `firstPassMs`), then write the result of input `i` to `DIR/i.out` as UTF-8.
4. Unless `--cold`: the warm-up iterations, then the measurement iterations.
   An iteration runs whole rounds of one operation per input until at least `--iteration-ms` have passed and records the milliseconds per operation (elapsed time divided by the number of operations).

One operation takes the input from its bytes (or text) in memory: parse it, run the program, and serialise the result into a string in memory.
The result must be used (e.g. its length summed into a value that is printed), so that no compiler can drop the work.

Results:

* XSLT processors write the principal result as serialised by `xsl:output`, also the SVRL of a Schematron workload.
* A native Schematron implementation writes the ID of every finding (failed assertion or successful report), one per line.

## Output

On success, one JSON object on stdout (anything before it is ignored), exit code 0:

```json
{"engine":"phoxtrot","version":"0.6.1","runtime":"Java 25.0.5.1+2-LTS","inputs":10,
 "compileMs":246.8,"firstPassMs":98.7,"warmupMsPerOp":[...],"msPerOp":[...],
 "opsPerIteration":[...],"sink":123456}
```

Errors go to stderr: exit code 2 for a wrong command line, 3 if compiling or running fails (the last line of stderr is the reason shown in the report).
