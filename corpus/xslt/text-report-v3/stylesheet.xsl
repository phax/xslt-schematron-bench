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
<!-- A plain text report in XSLT 3.0: fixed-width columns, a block per category (xsl:for-each-group) with decimal subtotals -->
<xsl:stylesheet version="3.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:xs="http://www.w3.org/2001/XMLSchema"
                xmlns:f="urn:xsbench:functions" exclude-result-prefixes="#all" expand-text="yes">
  <xsl:output method="text" encoding="UTF-8"/>

  <!-- The value left-aligned in a column of the given width -->
  <xsl:function name="f:left" as="xs:string">
    <xsl:param name="value" as="xs:string"/>
    <xsl:param name="width" as="xs:integer"/>
    <xsl:sequence select="substring($value || string-join((1 to $width) ! ' '), 1, $width)"/>
  </xsl:function>

  <!-- The value right-aligned in a column of the given width -->
  <xsl:function name="f:right" as="xs:string">
    <xsl:param name="value" as="xs:string"/>
    <xsl:param name="width" as="xs:integer"/>
    <xsl:variable name="padded" select="string-join((1 to $width) ! ' ') || $value"/>
    <xsl:sequence select="substring($padded, string-length($padded) - $width + 1)"/>
  </xsl:function>

  <xsl:function name="f:amount" as="xs:decimal">
    <xsl:param name="line" as="element(line)"/>
    <xsl:sequence select="xs:decimal($line/qty) * xs:decimal($line/price)"/>
  </xsl:function>

  <xsl:template match="/invoice">
    <xsl:text>INVOICE {@id} of {format-date(xs:date(@date), '[D1] [MNn] [Y0001]', 'en', (), ())}&#10;</xsl:text>
    <xsl:text>Supplier: {supplier/name} ({supplier/country})&#10;Currency: {@currency}&#10;&#10;</xsl:text>
    <xsl:for-each-group select="lines/line" group-by="@cat">
      <xsl:sort select="current-grouping-key()"/>
      <xsl:text>Category {current-grouping-key()}&#10;</xsl:text>
      <xsl:apply-templates select="current-group()"/>
      <xsl:text>  Lines: {count(current-group())}, quantity: {sum(current-group()/qty ! xs:integer(.))}, net: {format-number(sum(current-group() ! f:amount(.)), '#,##0.00')}&#10;&#10;</xsl:text>
    </xsl:for-each-group>
    <xsl:variable name="net" select="sum(lines/line ! f:amount(.))"/>
    <xsl:variable name="tax" select="sum(lines/line ! (f:amount(.) * xs:decimal(tax/@rate) div 100))"/>
    <xsl:text>Total lines: {count(lines/line)}&#10;</xsl:text>
    <xsl:text>Net: {format-number($net, '#,##0.00')}&#10;Tax: {format-number($tax, '#,##0.00')}&#10;Gross: {format-number($net + $tax, '#,##0.00')}&#10;</xsl:text>
  </xsl:template>

  <xsl:template match="line">
    <xsl:variable name="days" select="days-from-duration(xs:date(period/end) - xs:date(period/start))"/>
    <xsl:text>  {f:right(@id, 6)}  {f:left(sku, 10)}{f:left(item, 20)}{f:right(qty, 5)}{f:right(format-number(xs:decimal(price), '#,##0.00'), 10)}{f:right(format-number(f:amount(.), '#,##0.00'), 12)}{f:right(tax/@rate || '%', 5)}{f:right(string($days), 5)}d  {upper-case(normalize-space(note))}&#10;</xsl:text>
  </xsl:template>
</xsl:stylesheet>
