# -*- coding: utf-8 -*-
"""Locate the context of key claims in the old manuscript."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
text = open(os.path.join(ROOT, "53-pph-mechanism-paper.md"),
            encoding="utf-8").read()
for pat in ["Lai 2015", "Li 2007", "AQP5", "Klaka", "compensatory sweating",
            "74", "92%", "A193V", "Caserta", "Ya-Xian", "Bovell",
            "sofpironium", "umeclidinium", "oxybutynin"]:
    m = re.search(re.escape(pat), text)
    print("###", pat)
    if not m:
        print("   NOT FOUND")
        continue
    lo = max(0, m.start() - 260)
    hi = min(len(text), m.end() + 260)
    print("   ..." + text[lo:hi].replace("\n", " ") + "...")
    print()
