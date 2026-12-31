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
package com.helger.xsbench.driver.dagny;

import java.io.ByteArrayInputStream;
import java.io.InputStreamReader;
import java.io.Reader;
import java.io.StringWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;

import com.helger.xsbench.driver.BenchDriver;
import com.helger.xsbench.driver.EKind;
import com.helger.xsbench.driver.ICompiledProgram;
import com.helger.xsbench.driver.IEngine;

import de.lyca.dagny.compiler.codegen.BytecodeCompiler;
import de.lyca.dagny.compiler.xslt.loader.XsltLoader;
import de.lyca.dagny.compiler.xslt.model.Stylesheet;
import de.lyca.dagny.runtime.loader.XmlTreeLoader;
import de.lyca.dagny.runtime.nodestore.FlatNodeStore;
import de.lyca.dagny.runtime.nodestore.NamePool;
import de.lyca.dagny.runtime.serializer.OutputProperties;
import de.lyca.dagny.runtime.serializer.XmlSerializer;
import de.lyca.dagny.runtime.transform.CompiledStylesheet;

/**
 * The driver of Dagny through its own API: <code>XsltLoader</code>, <code>BytecodeCompiler</code>,
 * <code>XmlTreeLoader</code> and <code>CompiledStylesheet.transform</code> to an
 * <code>XmlSerializer</code> over a <code>StringWriter</code>. The inputs are read as UTF-8 (all
 * documents of the corpus are).
 *
 * @author Philip Helger
 */
public final class DagnyDriver implements IEngine
{
  public String getName ()
  {
    return "dagny";
  }

  public String getVersion ()
  {
    // From the Implementation-Version of the jar manifest
    final String sVersion = CompiledStylesheet.class.getPackage ().getImplementationVersion ();
    return sVersion != null ? sVersion : "unknown";
  }

  public ICompiledProgram compile (final EKind eKind, final Path aProgram) throws Exception
  {
    final NamePool aNamePool = NamePool.getDefault ().createChildPool ();
    final Stylesheet aStylesheet;
    try (final Reader aReader = Files.newBufferedReader (aProgram, StandardCharsets.UTF_8))
    {
      // The location of the stylesheet is the base of its imports and of the documents it reads
      aStylesheet = new XsltLoader (aNamePool).load (aReader, aProgram.toAbsolutePath ().toUri ().toString ());
    }
    final CompiledStylesheet aCompiled = new BytecodeCompiler (aNamePool).compile (aStylesheet);
    final OutputProperties aOutputProperties = aStylesheet.effectiveOutputProperties ();
    return (aInput, sSystemID) -> {
      final FlatNodeStore aStore;
      try (final Reader aReader = new InputStreamReader (new ByteArrayInputStream (aInput), StandardCharsets.UTF_8))
      {
        aStore = new XmlTreeLoader (aNamePool).load (aReader, aCompiled.getWhitespaceFilter ());
      }
      final StringWriter aSW = new StringWriter ();
      aCompiled.transform (aStore, new XmlSerializer (aSW, aOutputProperties));
      return aSW.toString ();
    };
  }

  /**
   * @param aArgs
   *        The command line of the driver protocol.
   */
  public static void main (final String [] aArgs)
  {
    BenchDriver.main (new DagnyDriver (), aArgs);
  }
}
