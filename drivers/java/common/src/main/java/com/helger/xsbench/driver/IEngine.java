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

import java.nio.file.Path;

/**
 * A processor measured by the benchmark. The JVM processors all run Schematron as the XSLT that
 * SchXslt2 compiled from it, so they treat both kinds of workload alike.
 *
 * @author Philip Helger
 */
public interface IEngine
{
  /**
   * @return The name of the processor, as the runner knows it.
   */
  String getName ();

  /**
   * @return The version of the processor on the class path.
   */
  String getVersion ();

  /**
   * Compiles the program of a workload once.
   *
   * @param eKind
   *        The kind of the workload.
   * @param aProgram
   *        The stylesheet (or, for a processor with its own Schematron support, the schema).
   * @return The compiled program, which runs many inputs one after the other.
   * @throws Exception
   *         if compiling fails
   */
  ICompiledProgram compile (EKind eKind, Path aProgram) throws Exception;
}
