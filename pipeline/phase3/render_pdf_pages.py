# -*- coding: utf-8 -*-
"""Render PDF pages to PNG for visual QA."""
import os
import pypdfium2 as pdfium

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PDF = os.path.join(ROOT, "PPH_Shared_Gain_Preprint.pdf")
OUT = os.path.join(os.environ.get("TEMP", r"C:\Users\sidzy\AppData\Local\Temp"),
                   "opencode", "pph_pdf_pages")
os.makedirs(OUT, exist_ok=True)

doc = pdfium.PdfDocument(PDF)
for i in range(len(doc)):
    page = doc[i]
    image = page.render(scale=1.35).to_pil()
    path = os.path.join(OUT, "page_%02d.png" % (i + 1))
    image.save(path)
print("rendered", len(doc), "pages to", OUT)
