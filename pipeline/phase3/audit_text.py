# -*- coding: utf-8 -*-
"""Mechanical text audit of the manuscript: formatting and phrasing slips.

Checks (all reported, none auto-fixed):
  - unbalanced backticks or bold markers on a line;
  - doubled words;
  - markdown table rows with inconsistent column counts;
  - first-person voice: 'I' as a word (excluding the heterogeneity I^2);
  - duplicate sentences (normalised) repeated across the document;
  - citation numbers outside the reference list;
  - figure links that point at missing files;
  - replacement characters, trailing whitespace.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
MD = os.path.join(ROOT, "84-pph-shared-gain-paper.md")
OUT = os.path.join(HERE, "text_audit_results.json")

text = open(MD, encoding="utf-8").read()
lines = text.splitlines()
res = {k: [] for k in ("unbalanced_backticks", "unbalanced_bold", "doubled_words",
                      "table_rows", "first_person_I", "duplicate_sentences",
                      "citation_out_of_range", "missing_figures",
                      "replacement_chars", "trailing_whitespace")}

for i, line in enumerate(lines, 1):
    if line.strip() == "```":
        continue
    if line.count("`") % 2:
        res["unbalanced_backticks"].append([i, line[:120]])
    if line.count("**") % 2:
        res["unbalanced_bold"].append([i, line[:120]])
    if line != line.rstrip():
        res["trailing_whitespace"].append(i)
    if "\ufffd" in line:
        res["replacement_chars"].append(i)
    m = re.search(r"\b(\w+)\s+\1\b", line, re.I)
    if m and m.group(1).lower() not in ("that", "had"):
        res["doubled_words"].append([i, m.group(0)])

in_table = False
base = 0
for i, line in enumerate(lines, 1):
    if line.startswith("|"):
        n = line.count("|")
        if not in_table:
            in_table, base = True, n
        elif n != base:
            res["table_rows"].append([i, n - 1, base - 1])
    else:
        in_table = False

for i, line in enumerate(lines, 1):
    for s in re.split(r"(?<=[.!?])\s+", line):
        if re.search(r"(?<![\w])I(?![\w\u00b2])", s):
            res["first_person_I"].append([i, s[:160]])

seen = {}
for i, line in enumerate(lines, 1):
    for s in re.split(r"(?<=[.!?])\s+", line):
        key = re.sub(r"[^a-z0-9 ]", "", s.lower()).strip()
        if len(key) < 40:
            continue
        if key in seen:
            res["duplicate_sentences"].append([seen[key], i, s[:100]])
        seen[key] = i

refs = text.split("## References", 1)[1].split("## Tables", 1)[0]
max_ref = max(int(n) for n in re.findall(r"^\s*(\d+)\.", refs, re.M))
body = text.split("## 1. Introduction", 1)[1]
for c in re.findall(r"\[(\d+(?:,\d+)*)\]", body):
    for n in c.split(","):
        if not 1 <= int(n) <= max_ref:
            res["citation_out_of_range"].append([n, max_ref])

for fig in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text):
    if not os.path.exists(os.path.join(ROOT, fig)):
        res["missing_figures"].append(fig)

res["summary"] = {k: len(v) for k, v in res.items() if isinstance(v, list)}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1)
print(json.dumps(res["summary"], indent=1))
for k in res:
    if k != "summary" and res[k]:
        print("\n##", k)
        for item in res[k][:20]:
            print(" ", item)
