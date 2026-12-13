# -*- coding: utf-8 -*-
"""Verify suzetrigine state-dependence wording from the Vaelli source."""
import re
import urllib.request
import urllib.parse

q = "State-Dependent Inhibition of NaV1.8 Sodium Channels by VX-150 and VX-548"
url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed"
       "&retmode=json&term=" + urllib.parse.quote(q))
req = urllib.request.Request(url, headers={"User-Agent": "research/1.0"})
import json
ids = json.loads(urllib.request.urlopen(req, timeout=60).read().decode(
    "utf-8", "replace"))["esearchresult"]["idlist"]
print("ids", ids)
if ids:
    pmid = ids[0]
    u = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
         "?db=pubmed&retmode=xml&id=" + pmid)
    xml = urllib.request.urlopen(urllib.request.Request(
        u, headers={"User-Agent": "research/1.0"}), timeout=60).read().decode(
            "utf-8", "replace")
    ab = re.findall(r"<AbstractText[^>]*>(.*?)</AbstractText>", xml, re.S)
    body = " ".join(re.sub(r"<[^>]+>", "", a) for a in ab)
    body = body.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    print("PMID", pmid)
    print(body[:2500])
