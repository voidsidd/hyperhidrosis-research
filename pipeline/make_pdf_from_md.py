#!/usr/bin/env python3
"""
Render 53-pph-mechanism-paper.md -> Unified_Theory_of_Hyperhidrosis.pdf.

The markdown file is the single source of truth for the paper's content; this
script only typesets it. (The older pipeline/make_paper.py embeds a stale,
differently-structured copy of the text and is retired for that reason.)
"""
import argparse
import os
import re

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.lib.colors import HexColor
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame,
                                Paragraph, Spacer, Table, TableStyle,
                                HRFlowable, Image as RLImage)
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "53-pph-mechanism-paper.md")
OUT = os.path.join(ROOT, "Unified_Theory_of_Hyperhidrosis.pdf")
DOC_TITLE = "Unified Theory of Hyperhidrosis"

def _find_font(candidates):
    for p in candidates:
        if p and os.path.exists(p):
            return p
    raise FileNotFoundError("none of the candidate fonts exist: %s" % (candidates,))


def _mpl_font(name):
    try:
        import matplotlib
        return os.path.join(os.path.dirname(matplotlib.__file__),
                            "mpl-data", "fonts", "ttf", name)
    except Exception:
        return None


_SERIF = [
    "C:/Windows/Fonts/times.ttf",
    "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    _mpl_font("DejaVuSerif.ttf"),
]
_SERIF_B = [
    "C:/Windows/Fonts/timesbd.ttf",
    "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman_Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    _mpl_font("DejaVuSerif-Bold.ttf"),
]
_SERIF_I = [
    "C:/Windows/Fonts/timesi.ttf",
    "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman_Italic.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
    _mpl_font("DejaVuSerif-Oblique.ttf"),
]
_SERIF_BI = [
    "C:/Windows/Fonts/timesbi.ttf",
    "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman_Bold_Italic.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf",
    _mpl_font("DejaVuSerif-BoldOblique.ttf"),
]
_MONO = [
    "C:/Windows/Fonts/cour.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
    _mpl_font("DejaVuSansMono.ttf"),
]
pdfmetrics.registerFont(TTFont("TNR", _find_font(_SERIF)))
pdfmetrics.registerFont(TTFont("TNR-Bold", _find_font(_SERIF_B)))
pdfmetrics.registerFont(TTFont("TNR-Italic", _find_font(_SERIF_I)))
pdfmetrics.registerFont(TTFont("TNR-BoldItalic", _find_font(_SERIF_BI)))
pdfmetrics.registerFont(TTFont("Courier-PDF", _find_font(_MONO)))
addMapping("TNR", 0, 0, "TNR")
addMapping("TNR", 1, 0, "TNR-Bold")
addMapping("TNR", 0, 1, "TNR-Italic")
addMapping("TNR", 1, 1, "TNR-BoldItalic")

DARK = HexColor("#1a1a1a")
NAVY = HexColor("#1a237e")
SLATE = HexColor("#37474f")
MUTED = HexColor("#555555")
RULE = HexColor("#b0bec5")

S = {}
S["title"] = ParagraphStyle("title", fontName="TNR-Bold", fontSize=14.5,
                            leading=18.5, textColor=DARK, alignment=TA_CENTER,
                            spaceAfter=6)
S["author"] = ParagraphStyle("author", fontName="TNR-Italic", fontSize=9,
                             leading=12, textColor=MUTED, alignment=TA_CENTER,
                             spaceAfter=10)
S["h2"] = ParagraphStyle("h2", fontName="TNR-Bold", fontSize=12, leading=15,
                        textColor=NAVY, spaceBefore=12, spaceAfter=4,
                         keepWithNext=1)
S["h3"] = ParagraphStyle("h3", fontName="TNR-Bold", fontSize=10.5, leading=13,
                         textColor=SLATE, spaceBefore=9, spaceAfter=3,
                          keepWithNext=1)
S["body"] = ParagraphStyle("body", fontName="TNR", fontSize=9.2, leading=11.8,
                           textColor=DARK, alignment=TA_JUSTIFY, spaceAfter=4.6)
S["code"] = ParagraphStyle("code", parent=S["body"], fontName="TNR",
                           fontSize=8.7, leading=11.0, leftIndent=12,
                           spaceBefore=2.5, spaceAfter=5, alignment=TA_LEFT)
S["bullet"] = ParagraphStyle("bullet", parent=S["body"], leftIndent=14,
                             bulletIndent=3, spaceAfter=3.5)
S["numbered"] = ParagraphStyle("numbered", parent=S["body"], leftIndent=17,
                              bulletIndent=2, spaceAfter=4)
S["cell"] = ParagraphStyle("cell", fontName="TNR", fontSize=7.2, leading=8.6,
                           textColor=DARK, alignment=TA_LEFT)
S["cellh"] = ParagraphStyle("cellh", parent=S["cell"], fontName="TNR-Bold")
S["figure"] = ParagraphStyle("figure", parent=S["body"], alignment=TA_CENTER,
                             spaceBefore=7, spaceAfter=3)
S["caption"] = ParagraphStyle("caption", fontName="TNR-Italic", fontSize=7.8,
                              leading=10.0, textColor=MUTED,
                              alignment=TA_LEFT, spaceAfter=7)

# ---------------------------------------------------------------- inline
BOLD_RE = re.compile(r"\*\*(.+?)\*\*", re.S)
CODE_RE = re.compile(r"`([^`]+)`")
ITAL_RE = re.compile(r"(?<![\w*])\*(?=\S)(.+?)(?<=\S)\*(?![\w*])", re.S)


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def inline(t):
    t = esc(t)
    t = CODE_RE.sub(r"<i>\1</i>", t)
    t = BOLD_RE.sub(r"<b>\1</b>", t)
    t = ITAL_RE.sub(r"<i>\1</i>", t)
    return t


# ---------------------------------------------------------------- blocks
SEP_ROW = re.compile(r"^\|[\s:\-\|]+\|$")


def parse_blocks(lines):
    blocks, i, first_h1 = [], 0, True
    n = len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1
            continue
        if s == "---":
            blocks.append(("rule", None))
            i += 1
            continue
        mimg = re.match(r"^!\[[^\]]*\]\(([^)]+)\)$", s)
        if mimg:
            blocks.append(("image", mimg.group(1).strip()))
            i += 1
            continue
        if s.startswith("**Figure ") or s.startswith("**Table "):
            blocks.append(("caption", s))
            i += 1
            continue
        if s.startswith("### "):
            blocks.append(("h3", s[4:].strip()))
            i += 1
            continue
        if s.startswith("## "):
            blocks.append(("h2", s[3:].strip()))
            i += 1
            continue
        if s.startswith("# ") and first_h1:
            blocks.append(("title", s[2:].strip()))
            first_h1 = False
            i += 1
            continue
        if s.startswith("```"):
            i += 1
            code_lines = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i].rstrip())
                i += 1
            if i < n:
                i += 1
            blocks.append(("code", "\n".join(code_lines)))
            continue
        if s.startswith("|"):
            tbl = []
            while i < n and lines[i].strip().startswith("|"):
                row = lines[i].strip()
                if not SEP_ROW.match(row):
                    cells = [c.strip() for c in row.strip("|").split("|")]
                    tbl.append(cells)
                i += 1
            blocks.append(("table", tbl))
            continue
        if s.startswith("- "):
            item = s[2:]
            i += 1
            while i < n and lines[i].strip() and not re.match(
                    r"^(\||#|-\s|\d+\.\s|---$|```)", lines[i].strip()):
                item += " " + lines[i].strip()
                i += 1
            blocks.append(("bullet", item))
            continue
        m = re.match(r"^(\d+)\.\s+(.*)$", s)
        if m:
            num, item = m.group(1), m.group(2)
            i += 1
            while i < n and lines[i].strip() and not re.match(
                    r"^(\||#|-\s|\d+\.\s|---$|```)", lines[i].strip()):
                item += " " + lines[i].strip()
                i += 1
            blocks.append(("numbered", (num, item)))
            continue
        # plain paragraph
        para = s
        i += 1
        while i < n and lines[i].strip() and not re.match(
                r"^(\||#{1,3}\s|-\s|\d+\.\s|---$|```)", lines[i].strip()):
            para += " " + lines[i].strip()
            i += 1
        if para.startswith("*") and para.endswith("*") and not para.startswith("**"):
            blocks.append(("authorline", para[1:-1]))
        else:
            blocks.append(("para", para))
    return blocks


def build_table(tbl, avail):
    ncol = max(len(r) for r in tbl)
    rows = [r + [""] * (ncol - len(r)) for r in tbl]
    def _toklen(cell):
        toks = [t.strip("*` ") for t in re.split(r"\s+", cell)]
        return max([len(t) for t in toks] + [3])

    meas = [max(_toklen(r[c]) for r in rows) for c in range(ncol)]
    total = sum(meas)
    widths = [avail * m / total for m in meas]
    cap = 0.55 * avail
    widths = [min(w, cap) for w in widths]
    MINW = 32.0  # keep every column wider than its longest word plus padding
    widths = [max(w, MINW) for w in widths]
    diff = avail - sum(widths)
    if abs(diff) > 1e-6:
        base = [w - MINW for w in widths]
        tot = sum(base)
        if tot > 0:
            widths = [w + diff * b / tot for w, b in zip(widths, base)]
        else:
            widths = [w + diff / ncol] * ncol
    data = []
    for ri, r in enumerate(rows):
        st = S["cellh"] if ri == 0 else S["cell"]
        data.append([Paragraph(inline(c), st) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.35, RULE),
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#eceff1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    return t


# ---------------------------------------------------------------- page deco
def on_page(canv, doc):
    canv.saveState()
    canv.setFont("TNR-Italic", 7.5)
    canv.setFillColor(MUTED)
    if doc.page > 1:
        canv.drawCentredString(A4[0] / 2.0, 10 * mm,
                               "%d" % doc.page)
    canv.restoreState()


def main():
    global SRC, OUT, DOC_TITLE

    ap = argparse.ArgumentParser(description="Render the paper markdown to PDF.")
    ap.add_argument("--src", default=SRC, help="markdown source")
    ap.add_argument("--out", default=OUT, help="output PDF")
    ap.add_argument("--title", default=DOC_TITLE, help="PDF document title")
    args = ap.parse_args()

    SRC = os.path.abspath(args.src)
    OUT = os.path.abspath(args.out)
    DOC_TITLE = args.title

    lines = open(SRC, encoding="utf-8").read().splitlines()
    blocks = parse_blocks(lines)
    src_dir = os.path.dirname(SRC)

    doc = BaseDocTemplate(OUT, pagesize=A4,
                          leftMargin=20 * mm, rightMargin=20 * mm,
                          topMargin=20 * mm, bottomMargin=18 * mm,
                          title=DOC_TITLE,
                          author="Siddarth D Murthy")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height,
                  id="main")
    doc.addPageTemplates([PageTemplate(id="paper", frames=[frame],
                                       onPage=on_page)])

    story = []
    for kind, payload in blocks:
        if kind == "title":
            story.append(Paragraph(inline(payload), S["title"]))
        elif kind == "authorline":
            story.append(Paragraph(inline(payload), S["author"]))
        elif kind == "h2":
            story.append(Paragraph(inline(payload), S["h2"]))
        elif kind == "h3":
            story.append(Paragraph(inline(payload), S["h3"]))
        elif kind == "para":
            story.append(Paragraph(inline(payload), S["body"]))
        elif kind == "code":
            story.append(Paragraph(esc(payload).replace("\n", "<br/>"), S["code"]))
        elif kind == "bullet":
            story.append(Paragraph(inline(payload), S["bullet"],
                                  bulletText="\u2022"))
        elif kind == "numbered":
            num, item = payload
            story.append(Paragraph(inline(item), S["numbered"],
                                  bulletText=num + "."))
        elif kind == "image":
            image_path = payload
            if not os.path.isabs(image_path):
                image_path = os.path.join(src_dir, image_path)
            if not os.path.exists(image_path):
                raise FileNotFoundError(image_path)
            iw, ih = ImageReader(image_path).getSize()
            scale = min(doc.width / iw, (doc.height * 0.55) / ih)
            img = RLImage(image_path, width=iw * scale, height=ih * scale)
            img.hAlign = "CENTER"
            img.keepWithNext = 1
            story.append(img)
            story.append(Spacer(1, 3))
        elif kind == "caption":
            cap = Paragraph(inline(payload), S["caption"])
            cap.keepWithNext = 1 if payload.startswith("**Table ") else 0
            story.append(cap)
        elif kind == "table":
            story.append(Spacer(1, 2))
            story.append(build_table(payload, doc.width))
            story.append(Spacer(1, 5))
        elif kind == "rule":
            story.append(Spacer(1, 3))
            story.append(HRFlowable(width="100%", thickness=0.4, color=RULE,
                                    spaceBefore=2, spaceAfter=6))
    doc.build(story)
    print("wrote", OUT)
    print("pages:", doc.page)


if __name__ == "__main__":
    main()
