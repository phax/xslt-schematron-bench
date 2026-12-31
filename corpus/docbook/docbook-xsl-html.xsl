<?xml version="1.0" encoding="UTF-8"?>
<!--

    Copyright (C) 2026 Philip Helger (www.helger.com)
    philip[at]helger[dot]com

    Licensed under the Apache License, Version 2.0 (the "License");
    you may not use this file except in compliance with the License.
    You may obtain a copy of the License at

            http://www.apache.org/licenses/LICENSE-2.0

    Unless required by applicable law or agreed to in writing, software
    distributed under the License is distributed on an "AS IS" BASIS,
    WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
    See the License for the specific language governing permissions and
    limitations under the License.

-->
<!-- DocBook 5 to HTML with the DocBook XSL stylesheets 1.79.2 (XSLT 1.0), unchanged in docbook-xsl-1.79.2 -->
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:import href="docbook-xsl-1.79.2/html/docbook.xsl"/>

  <!-- The default HTML version of the html output method is implementation-defined (XSLT 3.0 section 26): HTML 4.01,
       which the stylesheets write, without a document type declaration as before -->
  <xsl:output version="4.01"/>

  <!-- IDs from the position of an element instead of generate-id(), which differs between processors -->
  <xsl:param name="generate.consistent.ids" select="1"/>
</xsl:stylesheet>
