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
<!-- A plain text report in XSLT 1.0: fixed-width columns, a block per category (Muenchian grouping) with subtotals -->
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="text" encoding="UTF-8"/>

  <xsl:key name="by-cat" match="line" use="@cat"/>

  <xsl:variable name="spaces" select="'                                        '"/>

  <!-- The value left-aligned in a column of the given width -->
  <xsl:template name="left">
    <xsl:param name="value"/>
    <xsl:param name="width"/>
    <xsl:value-of select="substring(concat($value, $spaces), 1, $width)"/>
  </xsl:template>

  <!-- The value right-aligned in a column of the given width -->
  <xsl:template name="right">
    <xsl:param name="value"/>
    <xsl:param name="width"/>
    <xsl:value-of select="substring(concat($spaces, $value), string-length($value) + 41 - $width)"/>
  </xsl:template>

  <xsl:template match="/invoice">
    <xsl:text>INVOICE </xsl:text>
    <xsl:value-of select="@id"/>
    <xsl:text> of </xsl:text>
    <xsl:value-of select="@date"/>
    <xsl:text>&#10;Supplier: </xsl:text>
    <xsl:value-of select="supplier/name"/>
    <xsl:text> (</xsl:text>
    <xsl:value-of select="supplier/country"/>
    <xsl:text>)&#10;Currency: </xsl:text>
    <xsl:value-of select="@currency"/>
    <xsl:text>&#10;&#10;</xsl:text>
    <xsl:for-each select="lines/line[generate-id() = generate-id(key('by-cat', @cat)[1])]">
      <xsl:sort select="@cat"/>
      <xsl:variable name="lines" select="key('by-cat', @cat)"/>
      <xsl:text>Category </xsl:text>
      <xsl:value-of select="@cat"/>
      <xsl:text>&#10;</xsl:text>
      <xsl:apply-templates select="$lines"/>
      <xsl:text>  Lines: </xsl:text>
      <xsl:value-of select="count($lines)"/>
      <xsl:text>, quantity: </xsl:text>
      <xsl:value-of select="sum($lines/qty)"/>
      <xsl:text>&#10;&#10;</xsl:text>
    </xsl:for-each>
    <xsl:text>Total lines: </xsl:text>
    <xsl:value-of select="count(lines/line)"/>
    <xsl:text>&#10;Total quantity: </xsl:text>
    <xsl:value-of select="sum(lines/line/qty)"/>
    <xsl:text>&#10;</xsl:text>
  </xsl:template>

  <xsl:template match="line">
    <xsl:text>  </xsl:text>
    <xsl:call-template name="right"><xsl:with-param name="value" select="@id"/><xsl:with-param name="width" select="6"/></xsl:call-template>
    <xsl:text>  </xsl:text>
    <xsl:call-template name="left"><xsl:with-param name="value" select="sku"/><xsl:with-param name="width" select="10"/></xsl:call-template>
    <xsl:call-template name="left"><xsl:with-param name="value" select="item"/><xsl:with-param name="width" select="20"/></xsl:call-template>
    <xsl:call-template name="right"><xsl:with-param name="value" select="qty"/><xsl:with-param name="width" select="5"/></xsl:call-template>
    <xsl:call-template name="right"><xsl:with-param name="value" select="format-number(price, '#,##0.00')"/><xsl:with-param name="width" select="10"/></xsl:call-template>
    <xsl:call-template name="right"><xsl:with-param name="value" select="concat(tax/@rate, '%')"/><xsl:with-param name="width" select="5"/></xsl:call-template>
    <xsl:text>  </xsl:text>
    <xsl:value-of select="translate(normalize-space(note), 'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')"/>
    <xsl:text>&#10;</xsl:text>
  </xsl:template>
</xsl:stylesheet>
