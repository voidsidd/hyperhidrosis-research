# -*- coding: utf-8 -*-
"""Count ledger rows by status directly from the markdown table."""
import collections
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
path = os.path.join(ROOT, "83-claim-ledger.md")
lines = open(path, encoding="utf-8").read().splitlines()

rows = []
for ln in lines:
    m = re.match(r"^\|\s*([A-I]\d+)\s*\|(.*)$", ln)
    if not m:
        continue
    cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    if len(cells) < 3:
        continue
    rows.append((m.group(1), cells[2], cells))

print("rows:", len(rows))
counts = collections.Counter()
for rid, status, cells in rows:
    s = status.upper()
    if s.startswith("W"):
        counts["W"] += 1
    elif s.startswith("C") and "+" not in s:
        counts["C"] += 1
    elif s.startswith("S") and "+" not in s:
        counts["S"] += 1
    elif s.startswith("E"):
        counts["E"] += 1
    elif s.startswith("H"):
        counts["H"] += 1
    elif s.startswith("FACT") or s.startswith("ESTIMATE"):
        counts["fact"] += 1
    elif s.startswith("F"):
        counts["F"] += 1
    else:
        counts["mixed:" + s] += 1

print(counts)
nums = 0
for rid, status, cells in rows:
    body = "|".join(cells[2:])
    if re.search(r"\d", body):
        nums += 1
print("rows containing a digit:", nums)
print("ids:", [r[0] for r in rows])
