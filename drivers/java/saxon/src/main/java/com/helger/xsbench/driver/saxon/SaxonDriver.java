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
package com.helger.xsbench.driver.saxon;

import java.io.ByteArrayInputStream;
import java.io.StringWriter;
import java.nio.file.Path;

import javax.xml.transform.stream.StreamSource;

import com.helger.xsbench.driver.BenchDriver;
import com.helger.xsbench.driver.EKind;
import com.helger.xsbench.driver.ICompiledProgram;
import com.helger.xsbench.driver.IEngine;

import net.sf.saxon.Version;
import net.sf.saxon.s9api.Processor;
import net.sf.saxon.s9api.XdmNode;
import net.sf.saxon.s9api.Xslt30Transformer;
import net.sf.saxon.s9api.XsltExecutable;

/**
 * The driver of Saxon-HE through s9api: <code>DocumentBuilder</code>, <code>XsltCompiler</code> and
 * <code>Xslt30Transformer.applyTemplates</code> to a serializer over a <code>StringWriter</code>.
 *
 * @author Philip Helger
 */
public final class SaxonDriver implements IEngine
{
  public String getName ()
  {
    return "saxon";
  }

  public String getVersion ()
  {
    return Version.getProductVersion ();
  }

  public ICompiledProgram compile (final EKind eKind, final Path aProgram) throws Exception
  {
    final Processor aProcessor = new Processor (false);
    final XsltExecutable aExecutable = aProcessor.newXsltCompiler ().compile (new StreamSource (aProgram.toFile ()));
    return (aInput, sSystemID) -> {
      final XdmNode aDoc = aProcessor.newDocumentBuilder ()
                                     .build (new StreamSource (new ByteArrayInputStream (aInput), sSystemID));
      final Xslt30Transformer aTransformer = aExecutable.load30 ();
      aTransformer.setGlobalContextItem (aDoc);
      final StringWriter aSW = new StringWriter ();
      aTransformer.applyTemplates (aDoc, aTransformer.newSerializer (aSW));
      return aSW.toString ();
    };
  }

  /**
   * @param aArgs
   *        The command line of the driver protocol.
   */
  public static void main (final String [] aArgs)
  {
    BenchDriver.main (new SaxonDriver (), aArgs);
  }
}
