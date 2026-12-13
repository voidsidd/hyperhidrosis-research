# -*- coding: utf-8 -*-
"""Structured PubMed search for thermal-sudomotor evidence in hyperhidrosis.

This is a screening aid, not a meta-analysis. It records the exact query, the
retrieval date, the hit count, and the titles/abstracts retrieved so that the
inclusion decisions in 86-thermal-sudomotor-evidence-review.md can be audited.
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "thermal_review_search.json")
BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

QUERIES = {
    "q1_broad": ('hyperhidrosis AND (thermal OR heating OR heat OR temperature) '
                 'AND (sweat OR sweating OR sudomotor OR sympathetic)'),
    "q2_thermoreg": ('hyperhidrosis AND (thermoregulatory OR thermoregulation '
                     'OR "heat stress" OR "passive heating")'),
    "q3_palmar_heat": ('("palmar hyperhidrosis" OR "palmoplantar hyperhidrosis" '
                       'OR "primary focal hyperhidrosis") AND (heat OR thermal '
                       'OR temperature OR warming)'),
    "q4_ssna": ('hyperhidrosis AND (microneurography OR "skin sympathetic nerve '
                'activity" OR SSNA)'),
    "q5_exercise": ('hyperhidrosis AND (exercise OR sauna OR "hot environment") '
                    'AND (sweat OR sweating)'),
}


def get(url, tries=3):
    last = None
    for _ in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "pph-review/1.0"})
            return urllib.request.urlopen(req, timeout=45).read().decode("utf-8", "ignore")
        except Exception as exc:  # pragma: no cover - network path
            last = exc
            time.sleep(2)
    raise last


def esearch(term, retmax=1000):
    url = (BASE + "esearch.fcgi?db=pubmed&retmode=json&retmax=%d&term=" % retmax
           + urllib.parse.quote(term))
    return json.loads(get(url))["esearchresult"]


def esummary(ids):
    out = {}
    for i in range(0, len(ids), 100):
        chunk = ids[i:i + 100]
        url = BASE + "esummary.fcgi?db=pubmed&retmode=json&id=" + ",".join(chunk)
        d = json.loads(get(url))["result"]
        for pid in chunk:
            r = d.get(pid, {})
            out[pid] = {
                "title": re.sub(r"<[^>]+>", "", r.get("title", "")),
                "journal": r.get("fulljournalname", ""),
                "year": (r.get("pubdate", "") or "")[:4],
                "first": (r.get("authors", [{}])[0].get("name", "")
                          if r.get("authors") else ""),
            }
        time.sleep(0.4)
    return out


def efetch_abstracts(ids):
    out = {}
    for i in range(0, len(ids), 40):
        chunk = ids[i:i + 40]
        url = BASE + "efetch.fcgi?db=pubmed&retmode=xml&id=" + ",".join(chunk)
        xml = get(url)
        for m in re.finditer(r"<PubmedArticle>.*?</PubmedArticle>", xml, re.S):
            a = m.group(0)
            pid = re.search(r"<PMID[^>]*>(\d+)</PMID>", a)
            title = re.search(r"<ArticleTitle>(.*?)</ArticleTitle>", a, re.S)
            abst = re.findall(r"<AbstractText[^>]*>(.*?)</AbstractText>", a, re.S)
            if not pid:
                continue
            clean = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()
            out[pid.group(1)] = {
                "title": clean(title.group(1)) if title else "",
                "abstract": clean(" ".join(abst)),
            }
        time.sleep(0.4)
    return out


def main():
    record = {"retrieved": date.today().isoformat(), "queries": {}, "records": {}}
    all_ids = []
    for name, term in QUERIES.items():
        res = esearch(term)
        ids = res.get("idlist", [])
        record["queries"][name] = {"term": term, "count": int(res.get("count", 0)),
                                   "retrieved": len(ids), "ids": ids}
        all_ids.extend(ids)
        time.sleep(0.4)
    all_ids = list(dict.fromkeys(all_ids))
    sums = esummary(all_ids)
    abstracts = efetch_abstracts(all_ids)
    for pid in all_ids:
        rec = dict(sums.get(pid, {}))
        rec.update(abstracts.get(pid, {}))
        record["records"][pid] = rec
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(record, f, indent=1, ensure_ascii=False)
    print("wrote", OUT)
    print("unique records", len(all_ids))
    for name, q in record["queries"].items():
        print(name, q["count"], "retrieved", q["retrieved"])


if __name__ == "__main__":
    main()
