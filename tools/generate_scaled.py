#!/usr/bin/env python3
# Copyright (C) 2026 Philip Helger (www.helger.com)
# philip[at]helger[dot]com
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#         http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Writes the scaled UBL invoices of the Schematron corpus.

Each invoice is the Peppol BIS Billing example base-example.xml with its invoice lines replaced by
N copies of the first line (quantities 1 to 9 in turn, price 400) and the totals recomputed. Every
tenth line states a line amount one more than quantity times price (the totals use the right
amount), so that rules on lines (PEPPOL-EN16931-R120) and on the sum of the lines (BR-CO-10) fire
in proportion to the size. The files are committed; run this only to change them.

Usage: generate_scaled.py <base-example.xml> <output-dir> <lines>...
"""
import re
import sys
from decimal import Decimal
from pathlib import Path

PRICE = Decimal("400")
CHARGE = Decimal("25")
RATE = Decimal("0.25")


def _replace_amount(text: str, element: str, value: Decimal) -> str:
    pattern = re.compile(r"(<cbc:" + element + r" currencyID=\"EUR\">)[^<]*(</cbc:" + element + ">)")
    text, count = pattern.subn(lambda m: m.group(1) + str(value) + m.group(2), text)
    if count == 0:
        raise ValueError("No element " + element)
    return text


def create(base: str, lines: int) -> str:
    start = base.index("<cac:InvoiceLine>")
    end = base.index("</cac:InvoiceLine>") + len("</cac:InvoiceLine>")
    template = base[start:end].replace('currencyID= "EUR"', 'currencyID="EUR"')
    parts = []
    total = Decimal("0")
    for index in range(1, lines + 1):
        quantity = (index - 1) % 9 + 1
        amount = PRICE * quantity
        total += amount
        line = re.sub(r"<cbc:ID>1</cbc:ID>", "<cbc:ID>" + str(index) + "</cbc:ID>", template, count=1)
        line = re.sub(r"(<cbc:InvoicedQuantity unitCode=\"DAY\">)[^<]*", r"\g<1>" + str(quantity), line)
        stated = amount + 1 if index % 10 == 0 else amount
        line = re.sub(r"(<cbc:LineExtensionAmount currencyID=\"EUR\">)[^<]*", r"\g<1>" + str(stated), line)
        parts.append(line)
    head = base[:start]
    taxable = total + CHARGE
    tax = (taxable * RATE).quantize(Decimal("0.01"))
    head = _replace_amount(head, "LineExtensionAmount", total)
    head = _replace_amount(head, "TaxExclusiveAmount", taxable)
    head = _replace_amount(head, "TaxableAmount", taxable)
    head = _replace_amount(head, "TaxAmount", tax)
    head = _replace_amount(head, "TaxInclusiveAmount", taxable + tax)
    head = _replace_amount(head, "PayableAmount", taxable + tax)
    return head + "\n".join(parts) + "\n</Invoice>\n"


def main() -> None:
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    base = Path(sys.argv[1]).read_text(encoding="utf-8")
    out_dir = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    for lines in sys.argv[3:]:
        target = out_dir / ("ubl-lines-" + lines + ".xml")
        target.write_text(create(base, int(lines)), encoding="utf-8")
        print(target)


if __name__ == "__main__":
    main()
