# -*- coding: utf-8 -*-
"""Rank the PubMed records from thermal_review_search.json for manual screening."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "thermal_review_search.json")
OUT = os.path.join(HERE, "thermal_review_candidates.json")

POP = ["hyperhidrosis", "hyperidrosis", "excessive sweating", "polyhidrosis"]
THERM = ["thermal", "heat", "heating", "temperature", "thermoregulat", "warming",
         "hot environment", "sauna", "exercise", "passive heat"]
OUTCOME = ["sweat rate", "sweating rate", "sudomotor", "sweat output", "ssna",
           "sympathetic nerve", "skin conductance", "qsart", "gravimetr",
           "perspir", "hidrosis", "sweat"]
BAD = ["botulinum", "miraDry", "microwave", "laser", "sympathectomy",
       "sympathetic block", "topical", "iontophoresis", "oxybutynin",
       "glycopyrrolate", "review", "meta-analysis", "case report"]


def has(text, words):
    return [w for w in words if w in text]


def main():
    rec = json.load(open(SRC, encoding="utf-8"))
    rows = []
    for pid, r in rec["records"].items():
        text = (r.get("title", "") + " " + r.get("abstract", "")).lower()
        pop = has(text, POP)
        therm = has(text, THERM)
        out = has(text, OUTCOME)
        bad = has(text, BAD)
        if not pop:
            continue
        score = 3 * len(therm) + 2 * len(out) + len(pop) - 2 * len(bad)
        rows.append({
            "pmid": pid, "score": score,
            "title": r.get("title", ""), "journal": r.get("journal", ""),
            "year": r.get("year", ""), "first": r.get("first", ""),
            "thermal_terms": therm, "outcome_terms": out, "bad_terms": bad,
            "abstract": r.get("abstract", ""),
        })
    rows.sort(key=lambda x: (-x["score"], x["year"]))
    json.dump(rows, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", OUT, "candidates", len(rows))
    for r in rows[:45]:
        print("%4d %-9s %-4s %s" % (r["score"], r["pmid"], r["year"], r["title"][:150]))


if __name__ == "__main__":
    main()
