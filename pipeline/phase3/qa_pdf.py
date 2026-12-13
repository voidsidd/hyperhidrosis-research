# -*- coding: utf-8 -*-
"""QA the generated PDF: page text, word counts, and image placement."""
import os
import re
from pypdf import PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
pdf = os.path.join(ROOT, "PPH_Shared_Gain_Preprint.pdf")
reader = PdfReader(pdf)
print("pages:", len(reader.pages))
total = 0
for i, page in enumerate(reader.pages, 1):
    text = page.extract_text() or ""
    words = len(re.findall(r"\b\w+\b", text))
    total += words
    imgs = 0
    try:
        imgs = len(page.images)
    except Exception:
        pass
    first = " ".join(text.split())[:110]
    last = " ".join(text.split())[-110:]
    print("page %02d | words %5d | images %d | first: %s | last: %s" % (
        i, words, imgs, first, last))
print("total words:", total)

full = "\n".join((p.extract_text() or "") for p in reader.pages)
full_norm = " ".join(full.split())
for key in ["Drive versus gain: an identifiability problem in primary palmar hyperhidrosis",
            "References", "Table 5", "Table 6", "Data and code availability",
            "P8", "Siddarth D Murthy"]:
    print("%-55s %s" % (key, "FOUND" if key in full_norm else "MISSING"))
print("figure captions:", len(re.findall(r"Figure [1-6]\.", full)))
print("replacement chars:", full.count("\ufffd"))
