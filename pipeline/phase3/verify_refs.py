# -*- coding: utf-8 -*-
"""Verify the clinical-burden references against PubMed before citing them."""
import json
import time
import urllib.parse
import urllib.request

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "research/1.0"})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8",
                                                                 "replace")


QUERIES = {
    "lai2015": 'Lai FC AND hyperhidrosis AND prevalence',
    "li2007": 'Li X AND primary palmar hyperhidrosis AND onset',
    "ets_cs": 'endoscopic thoracic sympathectomy AND compensatory sweating '
              'AND incidence',
    "oxybutynin": 'oxybutynin AND palmar hyperhidrosis AND randomized',
    "sofpironium": 'sofpironium AND hyperhidrosis',
    "umeclidinium": 'umeclidinium AND hyperhidrosis',
    "a193v": 'AQP5 AND hyperhidrosis',
    "vasomotor": 'sympathectomy AND palmar AND sweating AND quality of life',
}

for key, q in QUERIES.items():
    url = (BASE + "esearch.fcgi?db=pubmed&retmax=4&retmode=json&term="
           + urllib.parse.quote(q))
    ids = json.loads(get(url))["esearchresult"]["idlist"]
    print("###", key, "|", q)
    if not ids:
        print("   no hits")
        continue
    surl = (BASE + "esummary.fcgi?db=pubmed&retmode=json&id="
            + ",".join(ids))
    doc = json.loads(get(surl))["result"]
    for pid in ids:
        r = doc[pid]
        print("   PMID %s | %s | %s %s;%s | %s" % (
            pid, r.get("pubdate"), r.get("source"), r.get("volume"),
            r.get("pages"), r.get("title")[:110]))
    time.sleep(0.4)
