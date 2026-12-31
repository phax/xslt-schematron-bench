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
<!-- An HTML 5 invoice page in XSLT 3.0: header, a table per category (xsl:for-each-group) with decimal amounts and subtotals, a summary map -->
<xsl:stylesheet version="3.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:xs="http://www.w3.org/2001/XMLSchema"
                xmlns:f="urn:xsbench:functions" xmlns:map="http://www.w3.org/2005/xpath-functions/map"
                exclude-result-prefixes="#all" expand-text="yes">
  <xsl:output method="html" html-version="5" encoding="UTF-8" indent="no" include-content-type="no"/>

  <xsl:function name="f:amount" as="xs:decimal">
    <xsl:param name="line" as="element(line)"/>
    <xsl:sequence select="xs:decimal($line/qty) * xs:decimal($line/price)"/>
  </xsl:function>

  <xsl:function name="f:money" as="xs:string">
    <xsl:param name="value" as="xs:decimal"/>
    <xsl:sequence select="format-number($value, '#,##0.00')"/>
  </xsl:function>

  <xsl:template match="/invoice">
    <xsl:variable name="totals" as="map(xs:string, xs:decimal)">
      <xsl:map>
        <xsl:for-each-group select="lines/line" group-by="@cat">
          <xsl:map-entry key="string(current-grouping-key())" select="sum(current-group() ! f:amount(.))"/>
        </xsl:for-each-group>
      </xsl:map>
    </xsl:variable>
    <xsl:variable name="currency" select="string(@currency)"/>
    <html lang="en">
      <head>
        <meta charset="UTF-8"/>
        <title>Invoice {@id}</title>
        <style>table {{ border-collapse: collapse }} td.num {{ text-align: right }} tr:nth-child(odd) {{ background: #eee }}</style>
      </head>
      <body>
        <header>
          <h1>Invoice {@id}</h1>
          <p>{format-date(xs:date(@date), '[FNn], [D1o] [MNn] [Y]', 'en', (), ())} &#x2013; {supplier/name}, {supplier/country}</p>
        </header>
        <nav>
          <ul>
            <xsl:for-each select="map:keys($totals)">
              <xsl:sort select="."/>
              <li><a href="#cat-{.}">Category {.}</a>: {f:money($totals(.))} {$currency}</li>
            </xsl:for-each>
          </ul>
        </nav>
        <main>
          <xsl:for-each-group select="lines/line" group-by="@cat">
            <xsl:sort select="current-grouping-key()"/>
            <section id="cat-{current-grouping-key()}">
              <h2>Category {current-grouping-key()}</h2>
              <table>
                <thead><tr><th>#</th><th>SKU</th><th>Item</th><th>Qty</th><th>Price</th><th>Amount</th><th>Tax</th><th>Days</th><th>Note</th></tr></thead>
                <tbody><xsl:apply-templates select="current-group()"/></tbody>
                <tfoot><tr><td colspan="5">{count(current-group())} lines</td><td class="num">{f:money($totals(string(current-grouping-key())))}</td><td colspan="3"/></tr></tfoot>
              </table>
            </section>
          </xsl:for-each-group>
        </main>
        <footer>
          <xsl:variable name="net" select="sum(lines/line ! f:amount(.))"/>
          <xsl:variable name="tax" select="sum(lines/line ! (f:amount(.) * xs:decimal(tax/@rate) div 100))"/>
          <p>Net {f:money($net)}, tax {f:money($tax)}, gross {f:money($net + $tax)} {@currency}</p>
        </footer>
      </body>
    </html>
  </xsl:template>

  <xsl:template match="line">
    <tr>
      <td class="num" id="line-{@id}">{@id}</td>
      <td><code>{sku}</code></td>
      <td>{item}</td>
      <td class="num">{qty}</td>
      <td class="num">{f:money(xs:decimal(price))}</td>
      <td class="num">{f:money(f:amount(.))}</td>
      <td class="num">{tax/@rate}%</td>
      <td class="num">{days-from-duration(xs:date(period/end) - xs:date(period/start))}</td>
      <td>
        <xsl:if test="contains(note, 'urgent')"><xsl:attribute name="class" select="'urgent'"/></xsl:if>
        <xsl:text>{normalize-space(note)}</xsl:text>
      </td>
    </tr>
  </xsl:template>
</xsl:stylesheet>
