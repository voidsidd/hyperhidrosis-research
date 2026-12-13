# -*- coding: utf-8 -*-
"""Fetch bibliographic details for the final reference set."""
import json
import re
import time
import urllib.request

IDS = """9203126 42467787 39024449 25381140 18167205 10552214 33196749
21995840 39322410 41233910 40424150 42351253 36990320 38047298 40503176
28796813 25894655 26289468 21334095 32342237 39294497 40233267 40464477
28177721 27453364 38963781 29155098""".split()

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "research/1.0"})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8",
                                                                 "replace")


out = {}
for i in range(0, len(IDS), 5):
    chunk = IDS[i:i + 5]
    url = BASE + "esummary.fcgi?db=pubmed&retmode=json&id=" + ",".join(chunk)
    doc = json.loads(get(url))["result"]
    for pid in chunk:
        r = doc.get(pid, {})
        authors = [a["name"] for a in r.get("authors", []) if a.get("autocat")
                   == "author"][:3]
        out[pid] = {
            "title": r.get("title"),
            "source": r.get("source"),
            "pubdate": r.get("pubdate"),
            "volume": r.get("volume"),
            "issue": r.get("issue"),
            "pages": r.get("pages"),
            "authors": authors,
        }
    time.sleep(0.4)

print(json.dumps(out, indent=1, ensure_ascii=False))
