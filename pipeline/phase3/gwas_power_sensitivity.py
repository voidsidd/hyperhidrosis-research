# -*- coding: utf-8 -*-
"""
Sensitivity of rare-variant burden power (Section 2.4).

The headline 96% is a DESIGN CALCULATION, not evidence the architecture
exists. This script sweeps what can change it:

- carrier frequency q (observed 82/1304=0.0629; source prints 0.068; smaller
  q worse; hereditary 0.188 vs combined-control rate differ)
- odds ratio per variant
- variant-effect heterogeneity / opposite directions: effective OR collapse
  (OR_eff = OR^(1 - 2*p_protective)) + burden-only power falls; SKAT-O is the
  recommended sensitivity (not computed here without exome data)
- ancestry structure: single-ancestry subset reduces effective N; admixture/
  batch must be controlled; population-specific q and effect sizes
- multiple testing: genome-wide 5e-8 vs gene-level
- exome availability: a large common-variant GWAS is not an exome; not a
  number, a requirement

Outputs a table; no claim that the architecture is proven.
"""
import json
import math
import os

from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "gwas_power_sensitivity_results.json")

N_CASE = 3836
N_CTRL = 622870 - N_CASE
ALPHA = 5e-8
Z = stats.norm.ppf(1 - ALPHA / 2)
Q0 = 82 / 1304


def power(p_ctrl, or_value, n_case=N_CASE, n_ctrl=N_CTRL, alpha=ALPHA, or_sd=None):
    if or_sd is not None and or_sd > 0:
        # simplified heterogeneity: mean OR in log space with extra variance
        beta = math.log(or_value)
        beta_var = or_sd ** 2
        p_case = p_ctrl * or_value / (1 - p_ctrl + p_ctrl * or_value)
        var = (1 / (n_case * p_case * (1 - p_case)) +
               1 / (n_ctrl * p_ctrl * (1 - p_ctrl))) + beta_var
        lam = beta**2 / var
    else:
        beta = math.log(or_value)
        p_case = p_ctrl * or_value / (1 - p_ctrl + p_ctrl * or_value)
        var = (1 / (n_case * p_case * (1 - p_case)) +
               1 / (n_ctrl * p_ctrl * (1 - p_ctrl)))
        lam = beta**2 / var
    z = stats.norm.ppf(1 - alpha / 2)
    return float(stats.norm.cdf(math.sqrt(lam) - z))


def burden_or_collapse(or_value, p_protective):
    """Simplified mixed-direction burden: effective OR collapses toward 1."""
    return math.exp(math.log(or_value) * (1 - 2 * p_protective))


def main():
    qs = [0.005, 0.01, 0.02, 0.03, 0.0629, 0.068, 0.10, 0.15, 0.188]
    ors = [1.25, 1.5, 2.0]
    table = []
    for q in qs:
        for o in ors:
            table.append({"q": round(q, 4), "OR": o,
                          "power_genomewide": round(power(q, o), 4),
                          "power_genelevel_0.05": round(power(q, o, alpha=0.05), 4)})
    hetero = []
    for p_prot in [0.0, 0.1, 0.25, 0.5]:
        eff = burden_or_collapse(1.5, p_prot)
        hetero.append({"p_protective": p_prot, "effective_OR_burden": round(eff, 4),
                       "burden_power_at_q0.0629": round(power(Q0, eff), 4),
                       "note": "mixed-direction burden power falls; SKAT/SKAT-O recommended"})
    ancestry = []
    for factor in [1.0, 0.5, 0.25]:
        n_case = int(N_CASE * factor); n_ctrl = int(N_CTRL * factor)
        ancestry.append({"effective_N_factor": factor,
                         "power_OR1.5_q0.0629": round(power(Q0, 1.5, n_case=n_case, n_ctrl=n_ctrl), 4)})
    hetero_var = [{"or_sd": s, "power_OR1.5": round(power(Q0, 1.5, or_sd=s), 4)}
                  for s in [0.0, 0.1, 0.25, 0.5]]
    res = {
        "base": {"n_case": N_CASE, "n_control": N_CTRL, "alpha": ALPHA,
                 "q_observed_82_1304": Q0, "q_source_printed": 0.068},
        "headline": {"power_OR1.5_q0.0629": round(power(Q0, 1.5), 4),
                     "power_OR1.5_q0.068": round(power(0.068, 1.5), 4)},
        "carrier_frequency_and_OR_sensitivity": table,
        "variant_effect_heterogeneity_mixed_direction": hetero,
        "heterogeneity_logOR_sd": hetero_var,
        "ancestry_effective_N_sensitivity": ancestry,
        "exome_availability": ("Not a number. The MVP common-variant GWAS "
                               "does not establish that exome/WES/WGS calls "
                               "with QC exist at this sample size; burden/"
                               "SKAT/SKAT-O require them. SKAT/SKAT-O not "
                               "computed without exome data (skat_skato.R)."),
        "multiple_testing": "genome-wide 5e-8; gene-level 0.05 shown",
        "note": ("96% remains a design calculation. Effective carrier "
                 "frequency, per-variant OR, mixed directions, heterogeneity, "
                 "ancestry, multiple testing and exome availability all move "
                 "it; it is not evidence the architecture exists."),
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
