# -*- coding: utf-8 -*-
"""Re-verify every reference in the manuscript against PubMed.

Parses the numbered reference list, fetches each PMID with NCBI E-utilities,
and checks that the first author, journal, year and title words in the
manuscript actually belong to that PMID.  A mismatched PMID (the dangerous
error) shows up as low title recall.
"""
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
MD = os.path.join(ROOT, "84-pph-shared-gain-paper.md")
OUT = os.path.join(HERE, "reference_audit_results.json")


def norm(s):
    s = s.replace("\u2013", "-").replace("\u2014", "-").replace("\u2019", "'")
    s = s.replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u00b1", " ").replace("\u00d7", " ").replace("\u2192", " ")
    s = s.replace("\u03b2", "beta").replace("\u03c6", "phi")
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


text = open(MD, encoding="utf-8").read()
refs_block = text.split("## References", 1)[1].split("## Tables", 1)[0]
refs = {}
for line in refs_block.splitlines():
    m = re.match(r"\s*(\d+)\.\s+(.*)", line)
    if not m:
        continue
    pid = re.search(r"PMID\s*(\d+)", m.group(2))
    if not pid:
        print("no PMID:", m.group(1))
        continue
    refs[int(m.group(1))] = {"text": m.group(2), "pmid": pid.group(1)}

ids = ",".join(r["pmid"] for r in refs.values())
url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
       "?db=pubmed&retmode=json&id=" + ids)
data = json.loads(urllib.request.urlopen(url, timeout=60).read().decode("utf-8"))
result = data["result"]

rows = []
for n, r in sorted(refs.items()):
    rec = result.get(r["pmid"])
    if not rec:
        rows.append({"ref": n, "pmid": r["pmid"], "status": "NOT IN PUBMED"})
        continue
    ref_n = norm(r["text"])
    ref_tokens = set(ref_n.split())
    title = rec.get("title", "")
    title_tokens = {w for w in norm(title).split() if len(w) > 2}
    recall = (sum(w in ref_tokens for w in title_tokens) / len(title_tokens)
              if title_tokens else 0.0)
    first_author = rec.get("authors", [{}])[0].get("name", "").split()[0] if rec.get("authors") else ""
    journal = norm(rec.get("source", ""))
    year = re.search(r"\d{4}", rec.get("pubdate", ""))
    year = year.group(0) if year else ""
    checks = {
        "first_author": bool(first_author) and norm(first_author).split()[0] in ref_tokens,
        "journal": bool(journal) and all(w in ref_tokens for w in journal.split() if len(w) > 1),
        "year": bool(year) and year in r["text"],
        "title_recall": round(recall, 3),
    }
    ok = checks["first_author"] and checks["journal"] and checks["year"] and recall >= 0.9
    rows.append({"ref": n, "pmid": r["pmid"], "ok": ok, "checks": checks,
                 "pubmed_title": title,
                 "pubmed": "%s. %s. %s" % (first_author, journal, year)})

n_ok = sum(1 for x in rows if x.get("ok"))
print("%d/%d references match their PMID" % (n_ok, len(rows)))
for x in rows:
    if not x.get("ok"):
        print("FLAG", x)
res = {"n_refs": len(rows), "n_ok": n_ok, "rows": rows,
       "note": ("Automated check of author/journal/year/title against PubMed. "
                "A human still verifies the exact numerical values quoted.")}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1)
sys.exit(0 if n_ok == len(rows) else 1)
