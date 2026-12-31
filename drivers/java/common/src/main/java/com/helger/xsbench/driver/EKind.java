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
 * The kinds of workload.
 *
 * @author Philip Helger
 */
public enum EKind
{
  /** A stylesheet that transforms a document. */
  XSLT ("xslt"),
  /** A Schematron schema that validates a document. */
  SCHEMATRON ("schematron");

  private final String m_sID;

  EKind (final String sID)
  {
    m_sID = sID;
  }

  /**
   * @return The ID used on the command line.
   */
  public String getID ()
  {
    return m_sID;
  }

  /**
   * @param sID
   *        The ID to look up.
   * @return The kind with the ID or <code>null</code>.
   */
  public static EKind getFromIDOrNull (final String sID)
  {
    for (final EKind e : values ())
      if (e.m_sID.equals (sID))
        return e;
    return null;
  }
}
