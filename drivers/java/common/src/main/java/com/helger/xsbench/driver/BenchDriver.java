/*
 * Copyright (C) 2026 Philip Helger (www.helger.com)
 * philip[at]helger[dot]com
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *         http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
package com.helger.xsbench.driver;

import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

/**
 * The command line and measurement loop that every JVM driver shares. The protocol is the same for
 * the drivers of all languages (see <code>docs/DRIVERS.md</code>):
 *
 * <pre>
 * driver --version
 * driver --kind xslt|schematron --program FILE --inputs LIST --result-dir DIR
 *        [--warmup N] [--iterations N] [--iteration-ms MS] [--cold]
 * </pre>
 *
 * The inputs are read into memory first, then the program is compiled (timed), then every input is
 * run once and its result written to <code>DIR/&lt;index&gt;.out</code> (the first pass, timed).
 * Without <code>--cold</code> the warm-up and measurement iterations follow: each runs whole rounds
 * over all inputs until it took at least the iteration time and records the milliseconds per
 * operation. The measurements are printed as one JSON object on stdout.
 *
 * @author Philip Helger
 */
public final class BenchDriver
{
  private static final int DEFAULT_WARMUP = 5;
  private static final int DEFAULT_ITERATIONS = 5;
  private static final long DEFAULT_ITERATION_MS = 1000;

  /** Sum of the result lengths, printed, so that no result can be optimised away. */
  private static long s_nSink;

  /** A failure while compiling or running, as opposed to a wrong command line. */
  private static final class RunFailureException extends Exception
  {
    RunFailureException (final Throwable aCause)
    {
      super (aCause);
    }
  }

  private BenchDriver ()
  {}

  private static String _getRequired (final String sName, final String sValue)
  {
    if (sValue == null)
      throw new IllegalArgumentException ("Missing argument " + sName);
    return sValue;
  }

  private static String _getJsonString (final String s)
  {
    final StringBuilder aSB = new StringBuilder ("\"");
    for (final char c : s.toCharArray ())
    {
      if (c == '"' || c == '\\')
        aSB.append ('\\').append (c);
      else
        if (c < 0x20)
          aSB.append (' ');
        else
          aSB.append (c);
    }
    return aSB.append ('"').toString ();
  }

  private static String _getJsonArray (final List <? extends Number> aValues)
  {
    final StringBuilder aSB = new StringBuilder ("[");
    for (int i = 0; i < aValues.size (); ++i)
    {
      if (i > 0)
        aSB.append (',');
      aSB.append (aValues.get (i));
    }
    return aSB.append (']').toString ();
  }

  private static double _getMillis (final long nNanos)
  {
    return nNanos / 1_000_000.0;
  }

  /**
   * Runs whole rounds over all inputs until at least the iteration time has passed.
   *
   * @return the number of operations; the elapsed nanoseconds go into the first element of the
   *         array argument
   */
  private static long _runIteration (final ICompiledProgram aProgram,
                                     final List <byte []> aInputs,
                                     final List <String> aSystemIDs,
                                     final long nIterationNanos,
                                     final long [] aElapsed) throws Exception
  {
    final long nStart = System.nanoTime ();
    long nOps = 0;
    long nElapsed;
    do
    {
      for (int i = 0; i < aInputs.size (); ++i)
      {
        s_nSink += aProgram.run (aInputs.get (i), aSystemIDs.get (i)).length ();
        nOps++;
      }
      nElapsed = System.nanoTime () - nStart;
    } while (nElapsed < nIterationNanos);
    aElapsed[0] = nElapsed;
    return nOps;
  }

  private static void _measure (final IEngine aEngine,
                                final EKind eKind,
                                final Path aProgramPath,
                                final Path aInputList,
                                final Path aResultDir,
                                final int nWarmup,
                                final int nIterations,
                                final long nIterationMs,
                                final boolean bCold) throws Exception
  {
    Files.createDirectories (aResultDir);

    // Read all inputs before anything is timed
    final List <byte []> aInputs = new ArrayList <> ();
    final List <String> aSystemIDs = new ArrayList <> ();
    for (final String sLine : Files.readAllLines (aInputList, StandardCharsets.UTF_8))
      if (!sLine.isBlank ())
      {
        final Path aPath = Path.of (sLine.trim ()).toAbsolutePath ();
        aInputs.add (Files.readAllBytes (aPath));
        aSystemIDs.add (aPath.toUri ().toString ());
      }
    if (aInputs.isEmpty ())
      throw new IllegalArgumentException ("No inputs");

    final long nCompileStart = System.nanoTime ();
    final ICompiledProgram aProgram = aEngine.compile (eKind, aProgramPath.toAbsolutePath ());
    final long nCompileNanos = System.nanoTime () - nCompileStart;

    final long nFirstStart = System.nanoTime ();
    final List <String> aResults = new ArrayList <> ();
    for (int i = 0; i < aInputs.size (); ++i)
      aResults.add (aProgram.run (aInputs.get (i), aSystemIDs.get (i)));
    final long nFirstNanos = System.nanoTime () - nFirstStart;
    for (int i = 0; i < aResults.size (); ++i)
      Files.writeString (aResultDir.resolve (i + ".out"), aResults.get (i), StandardCharsets.UTF_8);

    final List <Double> aWarmup = new ArrayList <> ();
    final List <Double> aMeasured = new ArrayList <> ();
    final List <Long> aOps = new ArrayList <> ();
    if (!bCold)
    {
      final long nIterationNanos = nIterationMs * 1_000_000L;
      final long [] aElapsed = new long [1];
      for (int i = 0; i < nWarmup; ++i)
      {
        final long nOps = _runIteration (aProgram, aInputs, aSystemIDs, nIterationNanos, aElapsed);
        aWarmup.add (Double.valueOf (_getMillis (aElapsed[0]) / nOps));
      }
      for (int i = 0; i < nIterations; ++i)
      {
        final long nOps = _runIteration (aProgram, aInputs, aSystemIDs, nIterationNanos, aElapsed);
        aMeasured.add (Double.valueOf (_getMillis (aElapsed[0]) / nOps));
        aOps.add (Long.valueOf (nOps));
      }
    }

    System.out.println ("{\"engine\":" +
                        _getJsonString (aEngine.getName ()) +
                        ",\"version\":" +
                        _getJsonString (aEngine.getVersion ()) +
                        ",\"runtime\":" +
                        _getJsonString ("Java " + Runtime.version ()) +
                        ",\"inputs\":" +
                        aInputs.size () +
                        ",\"compileMs\":" +
                        _getMillis (nCompileNanos) +
                        ",\"firstPassMs\":" +
                        _getMillis (nFirstNanos) +
                        ",\"warmupMsPerOp\":" +
                        _getJsonArray (aWarmup) +
                        ",\"msPerOp\":" +
                        _getJsonArray (aMeasured) +
                        ",\"opsPerIteration\":" +
                        _getJsonArray (aOps) +
                        ",\"sink\":" +
                        s_nSink +
                        "}");
  }

  private static void _run (final IEngine aEngine, final String [] aArgs) throws Exception
  {
    // The arguments are checked here, every failure afterwards is a RunFailureException
    String sKind = null;
    String sProgram = null;
    String sInputs = null;
    String sResultDir = null;
    int nWarmup = DEFAULT_WARMUP;
    int nIterations = DEFAULT_ITERATIONS;
    long nIterationMs = DEFAULT_ITERATION_MS;
    boolean bCold = false;
    for (int i = 0; i < aArgs.length; ++i)
    {
      final String sArg = aArgs[i];
      switch (sArg)
      {
        case "--version":
          System.out.println (aEngine.getVersion ());
          return;
        case "--cold":
          bCold = true;
          break;
        case "--kind":
          sKind = aArgs[++i];
          break;
        case "--program":
          sProgram = aArgs[++i];
          break;
        case "--inputs":
          sInputs = aArgs[++i];
          break;
        case "--result-dir":
          sResultDir = aArgs[++i];
          break;
        case "--warmup":
          nWarmup = Integer.parseInt (aArgs[++i]);
          break;
        case "--iterations":
          nIterations = Integer.parseInt (aArgs[++i]);
          break;
        case "--iteration-ms":
          nIterationMs = Long.parseLong (aArgs[++i]);
          break;
        default:
          throw new IllegalArgumentException ("Unknown argument '" + sArg + "'");
      }
    }
    final EKind eKind = EKind.getFromIDOrNull (_getRequired ("--kind", sKind));
    if (eKind == null)
      throw new IllegalArgumentException ("Unknown kind '" + sKind + "'");
    final String sCheckedProgram = _getRequired ("--program", sProgram);
    final String sCheckedInputs = _getRequired ("--inputs", sInputs);
    _getRequired ("--result-dir", sResultDir);
    try
    {
      _measure (aEngine, eKind, Path.of (sCheckedProgram), Path.of (sCheckedInputs), Path.of (sResultDir), nWarmup, nIterations, nIterationMs, bCold);
    }
    catch (final Exception ex)
    {
      throw new RunFailureException (ex);
    }
  }

  /**
   * Runs the driver for a processor and exits with 0 on success, 2 on a wrong command line and 3
   * if compiling or running fails (the message goes to stderr).
   *
   * @param aEngine
   *        The processor to measure.
   * @param aArgs
   *        The command line.
   */
  public static void main (final IEngine aEngine, final String [] aArgs)
  {
    try
    {
      _run (aEngine, aArgs);
    }
    catch (final IllegalArgumentException | ArrayIndexOutOfBoundsException ex)
    {
      System.err.println ("Wrong command line: " + ex.getMessage ());
      System.exit (2);
    }
    catch (final RunFailureException ex)
    {
      final Throwable aCause = ex.getCause ();
      System.err.println (aCause.getClass ().getName () + ": " + aCause.getMessage ());
      System.exit (3);
    }
    catch (final Throwable t)
    {
      // StackOverflowError, OutOfMemoryError and the like
      System.err.println (t.getClass ().getName () + ": " + t.getMessage ());
      System.exit (3);
    }
  }
}
