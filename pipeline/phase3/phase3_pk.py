# -*- coding: utf-8 -*-
"""
Phase 3.5 — Exposure arithmetic for suzetrigine.

Sources (verbatim):
  - Human NaV1.8 use-dependent IC50 0.27 nM (Vaelli 2024, PMID 39322410).
  - Mouse DRG IC50 0.35 +/- 0.17 uM (Ali 2025, PMID 41233910).
  - Steady-state Cmax 0.62 ug/mL, 99% protein bound; M6 metabolite
    1.5 ug/mL, 96% bound, 3.7x less potent (prescribing information).
  - MW 473.39 g/mol.

These are exposure multiples, not effect predictions: free plasma concentration
is not periglandular concentration, and the IC50 is state-dependent.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "phase3_pk_results.json")

MW = 473.39
CMAX_UG_ML = 0.62
BOUND = 0.99
M6_UG_ML = 1.5
M6_BOUND = 0.96
M6_POTENCY_LOSS = 3.7
IC50_HUMAN_NM = 0.27
IC50_MOUSE_NM = 350.0  # 0.35 uM


def free_nm(ug_ml, bound):
    # ug/mL -> ng/mL (x1e3) -> nmol/mL via MW in ng/nmol -> nM (x1e3)
    total_nm = ug_ml * 1e3 / MW * 1e3
    return total_nm * (1 - bound)


parent_free = free_nm(CMAX_UG_ML, BOUND)
m6_free = free_nm(M6_UG_ML, M6_BOUND)
m6_eq = m6_free / M6_POTENCY_LOSS
total_eq = parent_free + m6_eq

res = {
    "inputs": {
        "MW": MW, "Cmax_ug_ml": CMAX_UG_ML, "protein_bound": BOUND,
        "M6_ug_ml": M6_UG_ML, "M6_bound": M6_BOUND,
        "M6_potency_loss": M6_POTENCY_LOSS,
        "IC50_human_nM": IC50_HUMAN_NM, "IC50_mouse_nM": IC50_MOUSE_NM,
    },
    "free_parent_nM": parent_free,
    "m6_free_nM": m6_free,
    "m6_equivalents_nM": m6_eq,
    "total_active_equivalents_nM": total_eq,
    "multiples": {
        "parent_over_human_IC50": parent_free / IC50_HUMAN_NM,
        "total_over_human_IC50": total_eq / IC50_HUMAN_NM,
        "parent_below_mouse_IC50_fold": IC50_MOUSE_NM / parent_free,
        "total_below_mouse_IC50_fold": IC50_MOUSE_NM / total_eq,
        "species_IC50_gap": IC50_MOUSE_NM / IC50_HUMAN_NM,
    },
    "caveat": (
        "Free plasma concentration is an upper bound on the periglandular "
        "concentration. The IC50 is use-dependent, the mouse value is from "
        "DRG neurons rather than a recombinant channel, and the species gap "
        "is therefore assay-confounded. These multiples bound the exposure; "
        "they do not predict the sweat effect."),
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1)
print(json.dumps(res, indent=1))
