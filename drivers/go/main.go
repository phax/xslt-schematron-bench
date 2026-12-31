// Copyright (C) 2026 Philip Helger (www.helger.com)
// philip[at]helger[dot]com
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//         http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

// Command driver is the go-xslt driver of xslt-schematron-bench (protocol: docs/DRIVERS.md).
// go-xslt runs Schematron as the XSLT that SchXslt2 compiled from it, so both kinds of workload
// are transformations here. One operation: transform from the source text (parse, run,
// serialise into a string).
package main

import (
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"math"
	"os"
	"path/filepath"
	"runtime/debug"
	"strconv"
	"strings"
	"time"

	"github.com/tim-riep/go-xslt/engine"
)

const modulePath = "github.com/tim-riep/go-xslt"

type report struct {
	Engine          string    `json:"engine"`
	Version         string    `json:"version"`
	Runtime         string    `json:"runtime"`
	Inputs          int       `json:"inputs"`
	CompileMs       float64   `json:"compileMs"`
	FirstPassMs     float64   `json:"firstPassMs"`
	WarmupMsPerOp   []float64 `json:"warmupMsPerOp"`
	MsPerOp         []float64 `json:"msPerOp"`
	OpsPerIteration []int64   `json:"opsPerIteration"`
	Sink            int64     `json:"sink"`
}

// version gives the version of go-xslt this driver was built with.
func version() string {
	if info, ok := debug.ReadBuildInfo(); ok {
		for _, dep := range info.Deps {
			if dep.Path == modulePath {
				if dep.Replace != nil {
					return dep.Version + " (replaced by " + dep.Replace.Path + ")"
				}
				return dep.Version
			}
		}
	}
	return "unknown"
}

func millis(d time.Duration) float64 {
	return float64(d.Nanoseconds()) / 1e6
}

func diagnostics(diags []engine.Diagnostic) error {
	var parts []string
	for _, d := range diags {
		if d.Severity == "error" {
			parts = append(parts, d.Code+": "+d.Message)
		}
	}
	if len(parts) == 0 {
		return errors.New("failed without an error diagnostic")
	}
	return errors.New(strings.Join(parts, "; "))
}

type program struct {
	stylesheet *engine.Stylesheet
}

// run is one operation: transform the source text and return the principal result.
func (p *program) run(source string, uri string) (string, error) {
	result := p.stylesheet.Transform(engine.TransformRequest{
		Source:    source,
		SourceURI: uri,
		Limits:    engine.Limits{MaxSteps: math.MaxInt64},
	})
	if result.HasErrors() {
		return "", diagnostics(result.Diagnostics)
	}
	return result.Output, nil
}

func runIteration(p *program, inputs []string, uris []string, iteration time.Duration, sink *int64) (int64, time.Duration, error) {
	start := time.Now()
	var ops int64
	for {
		for i := range inputs {
			out, err := p.run(inputs[i], uris[i])
			if err != nil {
				return 0, 0, err
			}
			*sink += int64(len(out))
			ops++
		}
		if elapsed := time.Since(start); elapsed >= iteration {
			return ops, elapsed, nil
		}
	}
}

func measure(kind, programFile, inputList, resultDir string, warmup, iterations int, iterationMs int64, cold bool) (*report, error) {
	if kind != "xslt" && kind != "schematron" {
		return nil, fmt.Errorf("unknown kind '%s'", kind)
	}
	if err := os.MkdirAll(resultDir, 0o755); err != nil {
		return nil, err
	}
	list, err := os.ReadFile(inputList)
	if err != nil {
		return nil, err
	}
	var inputs, uris []string
	for _, line := range strings.Split(string(list), "\n") {
		line = strings.TrimSpace(line)
		if line == "" {
			continue
		}
		abs, err := filepath.Abs(line)
		if err != nil {
			return nil, err
		}
		b, err := os.ReadFile(abs)
		if err != nil {
			return nil, err
		}
		inputs = append(inputs, string(b))
		uris = append(uris, "file://"+filepath.ToSlash(abs))
	}
	if len(inputs) == 0 {
		return nil, errors.New("no inputs")
	}
	absProgram, err := filepath.Abs(programFile)
	if err != nil {
		return nil, err
	}
	text, err := os.ReadFile(absProgram)
	if err != nil {
		return nil, err
	}

	compileStart := time.Now()
	stylesheet, diags := engine.Compile(engine.Request{
		Stylesheet: string(text),
		BaseDir:    filepath.Dir(absProgram),
		Security:   engine.Security{AllowAllFiles: true},
		// XSLT 1.0 behaviour for elements with a version below 2.0, as phoxtrot and Saxon-HE have it
		// by default (XSLT 3.0 section 3.9); without it, XSLT 1.0 stylesheets are processed as 3.0
		Features: engine.Features{BackwardsCompatible: true},
	})
	compileTime := time.Since(compileStart)
	if stylesheet == nil {
		return nil, diagnostics(diags)
	}
	p := &program{stylesheet: stylesheet}

	firstStart := time.Now()
	results := make([]string, len(inputs))
	for i := range inputs {
		if results[i], err = p.run(inputs[i], uris[i]); err != nil {
			return nil, err
		}
	}
	firstTime := time.Since(firstStart)
	for i, r := range results {
		if err := os.WriteFile(filepath.Join(resultDir, strconv.Itoa(i)+".out"), []byte(r), 0o644); err != nil {
			return nil, err
		}
	}

	rep := &report{
		Engine:          "go-xslt",
		Version:         version(),
		Runtime:         goVersion(),
		Inputs:          len(inputs),
		CompileMs:       millis(compileTime),
		FirstPassMs:     millis(firstTime),
		WarmupMsPerOp:   []float64{},
		MsPerOp:         []float64{},
		OpsPerIteration: []int64{},
	}
	if !cold {
		iteration := time.Duration(iterationMs) * time.Millisecond
		for i := 0; i < warmup; i++ {
			ops, elapsed, err := runIteration(p, inputs, uris, iteration, &rep.Sink)
			if err != nil {
				return nil, err
			}
			rep.WarmupMsPerOp = append(rep.WarmupMsPerOp, millis(elapsed)/float64(ops))
		}
		for i := 0; i < iterations; i++ {
			ops, elapsed, err := runIteration(p, inputs, uris, iteration, &rep.Sink)
			if err != nil {
				return nil, err
			}
			rep.MsPerOp = append(rep.MsPerOp, millis(elapsed)/float64(ops))
			rep.OpsPerIteration = append(rep.OpsPerIteration, ops)
		}
	}
	return rep, nil
}

func goVersion() string {
	if info, ok := debug.ReadBuildInfo(); ok {
		return "Go " + strings.TrimPrefix(info.GoVersion, "go")
	}
	return "Go"
}

func main() {
	showVersion := flag.Bool("version", false, "print the go-xslt version")
	kind := flag.String("kind", "", "xslt or schematron")
	programFile := flag.String("program", "", "the stylesheet")
	inputList := flag.String("inputs", "", "a file with one input path per line")
	resultDir := flag.String("result-dir", "", "the directory of the results of the first pass")
	warmup := flag.Int("warmup", 5, "warm-up iterations")
	iterations := flag.Int("iterations", 5, "measurement iterations")
	iterationMs := flag.Int64("iteration-ms", 1000, "minimum milliseconds per iteration")
	cold := flag.Bool("cold", false, "only compile and the first pass")
	flag.Parse()
	if *showVersion {
		fmt.Println(version())
		return
	}
	if *kind == "" || *programFile == "" || *inputList == "" || *resultDir == "" {
		fmt.Fprintln(os.Stderr, "Wrong command line: --kind, --program, --inputs and --result-dir are required")
		os.Exit(2)
	}
	rep, err := measure(*kind, *programFile, *inputList, *resultDir, *warmup, *iterations, *iterationMs, *cold)
	if err != nil {
		fmt.Fprintln(os.Stderr, err.Error())
		os.Exit(3)
	}
	out, err := json.Marshal(rep)
	if err != nil {
		fmt.Fprintln(os.Stderr, err.Error())
		os.Exit(3)
	}
	fmt.Println(string(out))
}
