# -*- coding: utf-8 -*-
import html
import re
import urllib.request

IDS = ["758384", "18989617", "20639380", "22244716", "16704643",
       "33230876", "36195389", "42721493", "36627476", "9203126"]
URL = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed"
       "&retmode=xml&id=" + ",".join(IDS))
XML = urllib.request.urlopen(URL, timeout=60).read().decode("utf-8", "ignore")


def g(pattern, text):
    m = re.search(pattern, text, re.S)
    return html.unescape(re.sub("<[^>]+>", "", m.group(1))).strip() if m else ""


for m in re.finditer(r"<PubmedArticle>.*?</PubmedArticle>", XML, re.S):
    a = m.group(0)
    pmid = g(r"<PMID[^>]*>(\d+)</PMID>", a)
    title = g(r"<ArticleTitle>(.*?)</ArticleTitle>", a)
    journal = g(r"<Journal>.*?<Title>(.*?)</Title>", a)
    year = g(r"<PubDate>.*?<Year>(\d+)</Year>", a)
    vol = g(r"<Volume>(.*?)</Volume>", a)
    issue = g(r"<Issue>(.*?)</Issue>", a)
    pages = g(r"<MedlinePgn>(.*?)</MedlinePgn>", a)
    doi = g(r'<ArticleId IdType="doi">(.*?)</ArticleId>', a)
    auth = []
    for am in re.finditer(r"<Author[^>]*>.*?</Author>", a, re.S):
        aa = am.group(0)
        ln = re.search(r"<LastName>(.*?)</LastName>", aa)
        ini = re.search(r"<Initials>(.*?)</Initials>", aa)
        if ln:
            auth.append(ln.group(1) + (" " + ini.group(1) if ini else ""))
    print("|".join([pmid, title, journal, year, vol, issue, pages, doi,
                    ", ".join(auth[:8])]))
