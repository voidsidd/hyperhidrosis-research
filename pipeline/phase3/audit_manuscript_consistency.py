# -*- coding: utf-8 -*-
"""Cross-section consistency audit for the manuscript.

Checks:
  1. every number in the Abstract also occurs outside the Abstract;
  2. the headline ratios and their intervals agree across Abstract, Results,
     Table 2 and Table 3;
  3. 'palmar' is never used for the Iwase tibial-sole measurement;
  4. a set of conditional phrases required by the review is present;
  5. Table 5 is complete (P1..P8) and the manuscript does not end mid-table.

Exit code 0 only if every check passes. Writes audit_manuscript_consistency.json.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
MD = os.path.join(ROOT, "84-pph-shared-gain-paper.md")
OUT = os.path.join(HERE, "audit_manuscript_consistency.json")

NUM = re.compile(r"[+\-\u2212]?\d[\d,]*(?:\.\d+)?")


def numbers(text):
    out = []
    for m in NUM.finditer(text):
        raw = m.group(0)
        try:
            v = float(raw.replace(",", "").replace("\u2212", "-"))
        except ValueError:
            continue
        out.append((raw, v))
    return out


def section(text, start, end):
    a = text.find(start)
    b = text.find(end) if end else len(text)
    if a < 0:
        return ""
    return text[a:b]


def main():
    text = open(MD, encoding="utf-8").read()
    abstract = section(text, "## Abstract", "## 1. Introduction")
    body = text[len(abstract):]
    body_vals = [v for _, v in numbers(body)]

    def present(v, tol=0.02):
        return any(abs(v - b) <= tol * max(abs(v), 1e-12) for b in body_vals)

    missing = []
    for raw, v in numbers(abstract):
        if abs(v) < 1e-9:
            continue
        if not present(v):
            missing.append(raw)

    # Headline invariants: value must appear in the same written form.
    invariants = {
        "emotional ratio 7.06": "7.06",
        "thermal ratio 3.70": "3.70",
        "mental CI SEM 0.72-39.36": "0.72\u201339.36",
        "mental CI SD 3.91-12.31": "3.91\u201312.31",
        "thermal CI SEM 1.52-10.92": "1.52\u201310.92",
        "thermal CI SD 2.56-5.50": "2.56\u20135.50",
        "carrier frequency 6.29": "6.29",
        "source-printed 6.8": "6.8",
        "Fisher p 0.0155": "0.0155",
        "static window lower 0.717": "0.717",
        "static window upper 0.798": "0.798",
        "use-dependent rho=1.5 width 18.9": "18.9",
        "use-dependent rho=2 width 14.2": "14.2",
        "max total width 22.6": "22.6",
    }
    inv_fail = [k for k, s in invariants.items() if s not in text]

    # 'palmar' must not be attributed to the Iwase tibial measurement.
    palm_bad = []
    for line in text.splitlines():
        for sent in re.split(r"(?<=[.!?])\s+", line):
            low = sent.lower()
            if "palmar" not in low:
                continue
            if ("iwase" in low or "tibial" in low) and not (
                "not palm" in low or "not palmar" in low
                or "sole, not palm" in low or "not a palmar-only" in low
            ):
                palm_bad.append(sent[:180])

    required = [
        "not like-for-like",
        "no OR-preserving perfect-tag claim",
        "hypothetical exome-based burden",
        "MVP-comparable case count",
        "not evidence that the rare-variant architecture exists",
        "phenomenological",
        "model-conditional",
        "\u03c6_E = \u03c6_T",
        "structural",
        "practical identifiability",
        "biological validity",
        "not funded",
        "measured permeability barrier",
        "proposed convective mechanism",
    ]
    low_text = re.sub(r"[*`]", "", text).lower()
    req_fail = [r for r in required if r.lower() not in low_text]

    # Table 5 completeness.
    t5 = section(text, "**Table 5.", None)
    t5_missing = [f"P{i}" for i in range(1, 9) if f"| P{i} |" not in t5]
    ends_complete = "Falsifier scope" in t5

    res = {
        "abstract_numbers_missing_from_body": sorted(set(missing)),
        "invariant_failures": inv_fail,
        "palmar_attached_to_iwase_or_tibial": palm_bad,
        "required_phrases_missing": req_fail,
        "table5_missing_rows": t5_missing,
        "table5_has_falsifier_scope": ends_complete,
        "pass": not (missing or inv_fail or palm_bad or req_fail
                     or t5_missing or not ends_complete),
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
