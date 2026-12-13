# -*- coding: utf-8 -*-
"""Extract first authors + year for the final reference set."""
import re
import urllib.request

IDS = """9203126 42467787 39024449 25381140 18167205 10552214 33196749
21995840 39322410 41233910 40424150 42351253 36990320 38047298 40503176
28796813 25894655 26289468 21334095 32342237 39294497 40233267 40464477
28177721 27453364 38963781 29155098""".split()

URL = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
       "?db=pubmed&retmode=xml&id=" + ",".join(IDS))
req = urllib.request.Request(URL, headers={"User-Agent": "research/1.0"})
xml = urllib.request.urlopen(req, timeout=120).read().decode("utf-8", "replace")

for block in re.findall(r"<PubmedArticle>.*?</PubmedArticle>", xml, re.S):
    pm = re.search(r"<PMID[^>]*>(\d+)</PMID>", block)
    auth = re.findall(r"<Author[^>]*>.*?</Author>", block, re.S)
    names = []
    for a in auth[:3]:
        ln = re.search(r"<LastName>(.*?)</LastName>", a)
        ini = re.search(r"<Initials>(.*?)</Initials>", a)
        if ln:
            names.append("%s %s" % (ln.group(1), ini.group(1) if ini else ""))
    year = re.search(r"<PubDate>.*?<Year>(\d{4})</Year>", block, re.S)
    print("%s | %s | %s" % (pm.group(1) if pm else "?",
                            ", ".join(names), year.group(1) if year else "?"))
