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
package com.helger.xsbench.driver.phoxtrot;

import java.io.InputStream;
import java.io.StringWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Properties;

import com.helger.phoxtrot.xdm.IXdmNode;
import com.helger.phoxtrot.xdm.XdmParser;
import com.helger.phoxtrot.xslt.XsltCompileOptions;
import com.helger.phoxtrot.xslt.XsltCompiler;
import com.helger.phoxtrot.xslt.XsltExecutable;
import com.helger.phoxtrot.xslt.XsltTransformRequest;
import com.helger.phoxtrot.xslt.compile.FileResourceResolver;
import com.helger.xsbench.driver.BenchDriver;
import com.helger.xsbench.driver.EKind;
import com.helger.xsbench.driver.ICompiledProgram;
import com.helger.xsbench.driver.IEngine;

/**
 * The driver of phoxtrot through its own API: <code>XdmParser</code>, <code>XsltCompiler</code> and
 * <code>XsltExecutable.transform (request, Writer)</code>.
 *
 * @author Philip Helger
 */
public final class PhoxtrotDriver implements IEngine
{
  /** Local files, with external entities (the DocBook XSL stylesheets declare theirs in files) */
  private static final FileResourceResolver RESOLVER = new FileResourceResolver (true);

  public String getName ()
  {
    return "phoxtrot";
  }

  public String getVersion ()
  {
    // From the Maven properties in the jar: CPhoxtrotVersion only exists from 0.7.0 on
    try (final InputStream aIS = XsltCompiler.class.getResourceAsStream ("/META-INF/maven/com.helger.phoxtrot/phoxtrot-xslt/pom.properties"))
    {
      if (aIS == null)
        return "unknown";
      final Properties aProps = new Properties ();
      aProps.load (aIS);
      return aProps.getProperty ("version", "unknown");
    }
    catch (final Exception ex)
    {
      return "unknown";
    }
  }

  public ICompiledProgram compile (final EKind eKind, final Path aProgram) throws Exception
  {
    // The location of the stylesheet is the base of its imports and of the documents it reads; the
    // DocBook XSL stylesheets read entity declarations from external files
    final XsltCompileOptions aOptions = new XsltCompileOptions ().setBaseUri (aProgram.toAbsolutePath ()
                                                                                      .toUri ()
                                                                                      .toString ())
                                                                 .setLoadExternalEntities (true)
                                                                 .setResolver (RESOLVER);
    final XsltExecutable aExecutable = XsltCompiler.compile (Files.readString (aProgram, StandardCharsets.UTF_8),
                                                             aOptions);
    return (aInput, sSystemID) -> {
      final IXdmNode aDoc = new XdmParser ().parse (aInput, sSystemID);
      // No instruction limit: the default limit would stop the large inputs
      final XsltTransformRequest aRequest = new XsltTransformRequest ().setGlobalContextItem (aDoc)
                                                                       .setMaxSteps (Long.MAX_VALUE)
                                                                       .setResolver (RESOLVER);
      final StringWriter aSW = new StringWriter ();
      aExecutable.transform (aRequest, aSW);
      return aSW.toString ();
    };
  }

  /**
   * @param aArgs
   *        The command line of the driver protocol.
   */
  public static void main (final String [] aArgs)
  {
    BenchDriver.main (new PhoxtrotDriver (), aArgs);
  }
}
