# -*- coding: utf-8 -*-
"""Recursive consistency sweep over the deliverable and source files."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MD = os.path.join(ROOT, "84-pph-shared-gain-paper.md")
text = open(MD, encoding="utf-8").read()

print("== 1. Section cross-references in the manuscript ==")
secs = set(re.findall(r"^### (\d+\.\d+)", text, re.M))
refs = set(re.findall(r"Section (\d+\.\d+)", text))
print("sections present:", sorted(secs))
print("referenced:", sorted(refs))
print("dangling:", sorted(refs - secs))

print("\n== 2. Table order of first mentions ==")
order = []
for m in re.finditer(r"Table (\d)", text):
    n = int(m.group(1))
    if n not in order:
        order.append(n)
print("first-mention order:", order, "->", "OK" if order == list(range(1, 7)) else "CHECK")

print("\n== 3. Figure order of first mentions ==")
forder = []
for m in re.finditer(r"Figure (\d)", text):
    n = int(m.group(1))
    if n not in forder:
        forder.append(n)
print("first-mention order:", forder, "->", "OK" if forder == list(range(1, 7)) else "CHECK")

print("\n== 4. REPRODUCE.md scripts exist ==")
rep = open(os.path.join(ROOT, "pipeline", "phase3", "REPRODUCE.md"), encoding="utf-8").read()
missing = []
for m in re.finditer(r"python (\w+\.py)", rep):
    name = m.group(1)
    if not os.path.exists(os.path.join(ROOT, "pipeline", "phase3", name)):
        missing.append(name)
print("scripts referenced:", len(set(re.findall(r"python (\w+\.py)", rep))), "missing:", missing)

print("\n== 5. Stale-string sweep over source and folder ==")
stale = ["28/28", "74 claims", "81 files", "15 pages", "fig6_therapeutic",
         "fig5_onset", "Tables 1-5", "Tables 1\u20135", "Section 2.9",
         "Primary palmar hyperhidrosis: a shared-gain model",
         "Figure 6", "six figures"]
targets = ["84-pph-shared-gain-paper.md", "82-formal-spine.md",
           "83-claim-ledger.md", "85-preprint-and-submission-metadata.md",
           "86-thermal-sudomotor-evidence-review.md",
           "87-window-psa-and-model-evidence.md",
           "RELEASE_README.md", "pipeline/phase3/REPRODUCE.md",
           "pipeline/phase3/CLAIM_TO_SCRIPT.md"]
for rel in targets:
    p = os.path.join(ROOT, rel.replace("/", os.sep))
    if not os.path.exists(p):
        print("missing file", rel)
        continue
    t = open(p, encoding="utf-8").read()
    hits = [s for s in stale if s.lower() in t.lower()]
    print("%-55s %s" % (rel, hits if hits else "clean"))

print("\n== 6. Supplement 87 numbers vs manuscript ==")
n87 = open(os.path.join(ROOT, "87-window-psa-and-model-evidence.md"), encoding="utf-8").read()
for num in ["0.843", "0.661", "0.562", "0.522", "0.964", "0.789", "0.889", "0.698",
            "46.6", "2.33", "11.2", "1.23"]:
    in87 = num in n87
    in84 = num in text
    if in87 or in84:
        print("%-6s note87=%s manuscript=%s" % (num, in87, in84))

print("\n== 7. Abstract length ==")
ab = text.split("## Abstract", 1)[1].split("## 1. Introduction", 1)[0]
print("abstract words:", len(re.findall(r"\b\w+\b", ab)))

print("\n== 8. Reference count and citation range ==")
refs_block = text.split("## References", 1)[1].split("## Tables", 1)[0]
nums = [int(x) for x in re.findall(r"^(\d+)\.\s", refs_block, re.M)]
print("references:", len(nums), "max:", max(nums), "contiguous:", nums == list(range(1, max(nums) + 1)))
