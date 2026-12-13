# -*- coding: utf-8 -*-
"""Fetch and print the full Iwase 1997 abstract verbatim, with labels."""
import re
import urllib.request

URL = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
       "?db=pubmed&id=9203126&retmode=xml")
req = urllib.request.Request(URL, headers={"User-Agent": "research/1.0"})
xml = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")

for m in re.finditer(r"<AbstractText([^>]*)>(.*?)</AbstractText>", xml, re.S):
    attrs, body = m.group(1), m.group(2)
    label = re.search(r'Label="([^"]+)"', attrs)
    text = re.sub(r"<[^>]+>", "", body)
    text = (text.replace("&lt;", "<").replace("&gt;", ">")
                .replace("&amp;", "&"))
    print("[%s] %s" % (label.group(1) if label else "UNLABELLED", text))
    print()

for tag in ("ArticleTitle", "Volume", "Issue", "MedlinePgn"):
    mm = re.search(r"<%s>(.*?)</%s>" % (tag, tag), xml, re.S)
    if mm:
        print("%s: %s" % (tag, re.sub(r"<[^>]+>", "", mm.group(1))))
