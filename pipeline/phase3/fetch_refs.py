# -*- coding: utf-8 -*-
"""Fetch abstracts for the clinical references that will carry numbers."""
import re
import urllib.request

IDS = ["38047298", "25381140", "18167205", "36990320", "42351253",
       "42467787"]
URL = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
       "?db=pubmed&retmode=xml&id=" + ",".join(IDS))
req = urllib.request.Request(URL, headers={"User-Agent": "research/1.0"})
xml = urllib.request.urlopen(req, timeout=90).read().decode("utf-8", "replace")

for block in re.findall(r"<PubmedArticle>.*?</PubmedArticle>", xml, re.S):
    pm = re.search(r"<PMID[^>]*>(\d+)</PMID>", block)
    ti = re.search(r"<ArticleTitle>(.*?)</ArticleTitle>", block, re.S)
    ab = re.findall(r"<AbstractText[^>]*>(.*?)</AbstractText>", block, re.S)
    title = re.sub(r"<[^>]+>", "", ti.group(1)) if ti else "?"
    body = " ".join(re.sub(r"<[^>]+>", "", a) for a in ab)
    body = (body.replace("&lt;", "<").replace("&gt;", ">")
                .replace("&amp;", "&").replace("&#x2019;", "'"))
    print("### PMID", pm.group(1) if pm else "?")
    print(title)
    print(body[:1500])
    print()
