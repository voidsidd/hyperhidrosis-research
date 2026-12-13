# -*- coding: utf-8 -*-
"""Markdown hygiene sweep over every text deliverable."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
files = [
    "82-formal-spine.md", "83-claim-ledger.md", "85-preprint-and-submission-metadata.md",
    "86-thermal-sudomotor-evidence-review.md", "87-window-psa-and-model-evidence.md",
    "79-e58-suzetrigine-protocol.md", "RELEASE_README.md",
    "pipeline/phase3/REPRODUCE.md", "pipeline/phase3/CLAIM_TO_SCRIPT.md",
]
bad = 0
for rel in files:
    p = os.path.join(ROOT, rel.replace("/", os.sep))
    t = open(p, encoding="utf-8").read()
    problems = []
    # strip fenced code blocks and PowerShell line continuations before counting
    prose = []
    in_fence = False
    for line in t.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        prose.append(line)
    prose = "\n".join(prose)
    if prose.count("`") % 2:
        problems.append("unbalanced backticks (%d)" % prose.count("`"))
    if prose.count("**") % 2:
        problems.append("unbalanced bold")
    if "\ufffd" in t:
        problems.append("replacement char")
    if "\r" in t:
        problems.append("CR in file")
    tw = [i for i, l in enumerate(t.splitlines(), 1) if l != l.rstrip()]
    if tw:
        problems.append("trailing whitespace lines %s" % tw[:5])
    for m in re.finditer(r"\b(\w+)\s+\1\b", t, re.I):
        if m.group(1).lower() not in {"that", "had"}:
            problems.append("doubled word %r" % m.group(0))
            break
    print("%-52s %s" % (rel, problems if problems else "clean"))
    bad += bool(problems)
print("files with problems:", bad)
