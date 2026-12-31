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
<!-- An HTML invoice page in XSLT 1.0: header, a table per category (Muenchian grouping), striped rows, attribute value templates -->
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="html" version="4.01" encoding="UTF-8" indent="no"
              doctype-public="-//W3C//DTD HTML 4.01//EN" doctype-system="http://www.w3.org/TR/html4/strict.dtd"/>

  <xsl:key name="by-cat" match="line" use="@cat"/>

  <xsl:template match="/invoice">
    <html>
      <head>
        <title>Invoice <xsl:value-of select="@id"/></title>
        <style type="text/css">table { border-collapse: collapse } td.num { text-align: right } tr.odd { background: #eee }</style>
      </head>
      <body>
        <h1>Invoice <xsl:value-of select="@id"/></h1>
        <dl>
          <dt>Date</dt><dd><xsl:value-of select="@date"/></dd>
          <dt>Supplier</dt><dd><xsl:value-of select="supplier/name"/>, <xsl:value-of select="supplier/country"/></dd>
          <dt>Currency</dt><dd><xsl:value-of select="@currency"/></dd>
        </dl>
        <xsl:for-each select="lines/line[generate-id() = generate-id(key('by-cat', @cat)[1])]">
          <xsl:sort select="@cat"/>
          <xsl:variable name="lines" select="key('by-cat', @cat)"/>
          <h2 id="cat-{@cat}">Category <xsl:value-of select="@cat"/></h2>
          <table>
            <thead><tr><th>#</th><th>SKU</th><th>Item</th><th>Qty</th><th>Price</th><th>Tax</th><th>Period</th><th>Note</th></tr></thead>
            <tbody><xsl:apply-templates select="$lines"/></tbody>
            <tfoot><tr><td colspan="3"><xsl:value-of select="count($lines)"/> lines</td><td class="num"><xsl:value-of select="sum($lines/qty)"/></td><td colspan="4"/></tr></tfoot>
          </table>
        </xsl:for-each>
        <p>Total: <xsl:value-of select="count(lines/line)"/> lines, quantity <xsl:value-of select="sum(lines/line/qty)"/>.</p>
      </body>
    </html>
  </xsl:template>

  <xsl:template match="line">
    <tr class="{substring('evenodd', 1 + 4 * (position() mod 2), 4 - (position() mod 2))}">
      <td class="num"><a href="#line-{@id}" id="line-{@id}"><xsl:value-of select="@id"/></a></td>
      <td><code><xsl:value-of select="sku"/></code></td>
      <td><xsl:value-of select="item"/></td>
      <td class="num"><xsl:value-of select="qty"/></td>
      <td class="num"><xsl:value-of select="format-number(price, '#,##0.00')"/></td>
      <td class="num"><xsl:value-of select="tax/@rate"/>%</td>
      <td><xsl:value-of select="period/start"/> to <xsl:value-of select="period/end"/></td>
      <td><xsl:if test="contains(note, 'urgent')"><xsl:attribute name="class">urgent</xsl:attribute></xsl:if><xsl:value-of select="normalize-space(note)"/></td>
    </tr>
  </xsl:template>
</xsl:stylesheet>
