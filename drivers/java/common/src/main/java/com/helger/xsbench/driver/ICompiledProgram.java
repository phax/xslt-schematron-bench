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

/**
 * A compiled program: one operation of the benchmark per call.
 *
 * @author Philip Helger
 */
public interface ICompiledProgram
{
  /**
   * Runs one operation: parse the input from its bytes, transform (or validate) it and serialise
   * the result into a string.
   *
   * @param aInput
   *        The bytes of the input document.
   * @param sSystemID
   *        The system ID of the input document.
   * @return The serialised result (for a Schematron workload of an XSLT processor the SVRL).
   * @throws Exception
   *         if the operation fails
   */
  String run (byte [] aInput, String sSystemID) throws Exception;
}
