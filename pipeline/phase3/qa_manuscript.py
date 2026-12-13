# -*- coding: utf-8 -*-
"""Citation and consistency QA for the manuscript."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
path = os.path.join(ROOT, "84-pph-shared-gain-paper.md")
text = open(path, encoding="utf-8").read()
body, refs = text.split("## References", 1)

cited = set()
for m in re.finditer(r"\[([^\]]+)\]", body):
    content = m.group(1)
    for tok in content.split(","):
        tok = tok.strip()
        if re.fullmatch(r"\d+(?:[–-]\d+)?", tok):
            if "–" in tok or "-" in tok:
                a, b = re.split(r"[–-]", tok)
                cited.update(range(int(a), int(b) + 1))
            else:
                cited.add(int(tok))

numbered = set(int(x) for x in re.findall(r"^(\d+)\.\s", refs, re.M))
print("references:", len(numbered), sorted(numbered))
print("cited:", len(cited), sorted(cited))
print("uncited:", sorted(numbered - cited))
print("cited but missing:", sorted(cited - numbered))

for phrase in ["[computed]", "[to be added", "TODO", "PART2", "Table 3).",
               "shared gain is real", "the gain is real",
               "the final common path is abnormal", "first replicated",
               "Both are specified as experiments in Section 2.8"]:
    print("%-55s %d" % (phrase, text.count(phrase)))

print("figures in text:", sorted(set(re.findall(r"Figure [1-6]", text))))
print("tables in text:", sorted(set(re.findall(r"Table [1-6]", text))))
print("words:", len(re.findall(r"\b\w+\b", text)))
