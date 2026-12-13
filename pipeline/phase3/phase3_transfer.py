# -*- coding: utf-8 -*-
"""
Phase 3.1 — Identifiability of the NaV1.8 transfer function.

The mechanism paper currently computes a "compression exponent" beta = 0.58
from the knock-in data alone:
    current density 52 -> 106 pA/pF  (ratio 2.04)
    sweat output    WT -> +49.6%     (ratio 1.496)
    beta = log(1.496)/log(2.04) = 0.58
That calculation implicitly assumes NaV1.8 carries 100% of the emotional
output. The knockout says it carries ~34%. This script makes the missing
fraction explicit and derives what the data do and do not identify.

Model
-----
Let I be NaV1.8 current relative to wild type, phi the fraction of the
emotional output carried through NaV1.8, and beta the transfer exponent:

    G(I) = 1 + phi * (I**beta - 1)

    WT   I=1  -> G=1
    KO   I=0  -> G=1-phi          (reduction = phi)
    KI   I=2.04 -> G=1+phi*(2.04**beta-1) = 1.496

Given phi, beta is fixed by the KI equation. The KO fixes phi = 0.34 only
if germline deletion and acute block have the same fractional contribution,
which the drug data show they do not. The acute drug data therefore give a
lower bound on phi_acute.

All inputs are the verbatim values in PMC13378580 (Yamauchi et al. 2026).
"""
import json
import math
import os

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, "phase3_transfer_results.json")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)

# ---------------------------------------------------------------- inputs
# Iwase 1997, PMID 9203126 (means +/- spread as printed; source does not state SD vs SEM in the paper)
A_MEAN, A_SD, A_N = 1003.3, 457.4, 5      # PPH mental-stress increase, %
B_MEAN, B_SD, B_N = 142.2, 58.4, 5        # control mental-stress increase, %

# NaV1.8 knock-in, PMC13378580
CURRENT_WT, CURRENT_KI = 52.0, 106.0      # pA/pF
OUTPUT_RATIO = 1.0 + 0.496                # +49.6% (male 48.9, female 50.3)
KO_REDUCTION = (0.335 + 0.340) / 2        # 0.3375
DRUG_REDUCTION = (0.703 + 0.686) / 2      # 0.6945
DRUG_REDUCTION_SD = math.sqrt((0.054**2 + 0.048**2) / 2)

# ---------------------------------------------------------------- Iwase CI
def fieller_ratio(a, sa, b, sb, alpha=0.05):
    """Fieller 95% CI for a/b with independent normal estimates."""
    z = stats.norm.ppf(1 - alpha / 2)
    # (a - R b)^2 <= z^2 (sa^2 + R^2 sb^2)
    A = b**2 - z**2 * sb**2
    B = -2 * a * b
    C = a**2 - z**2 * sa**2
    disc = B**2 - 4 * A * C
    if A <= 0 or disc < 0:
        return None
    r1 = (-B - math.sqrt(disc)) / (2 * A)
    r2 = (-B + math.sqrt(disc)) / (2 * A)
    return (min(r1, r2), max(r1, r2))


ratio = A_MEAN / B_MEAN
# s_a, s_b must be STANDARD ERRORS of the means.
# If printed +/- is SD, divide by sqrt(n); if printed +/- is SEM, use printed.
ci_printed_as_SEM = fieller_ratio(A_MEAN, A_SD, B_MEAN, B_SD)
ci_if_printed_SD = fieller_ratio(A_MEAN, A_SD / math.sqrt(A_N), B_MEAN, B_SD / math.sqrt(B_N))
ci = ci_printed_as_SEM  # legacy alias; source does not state +/- type

# Delta-method SE on the log ratio (independent groups)
log_se_printed_as_SEM = math.sqrt((A_SD / A_MEAN) ** 2 + (B_SD / B_MEAN) ** 2)
log_se_if_printed_SD = math.sqrt((A_SD / math.sqrt(A_N) / A_MEAN) ** 2 + (B_SD / math.sqrt(B_N) / B_MEAN) ** 2)
log_ci = (math.exp(math.log(ratio) - 1.96 * log_se_printed_as_SEM),
          math.exp(math.log(ratio) + 1.96 * log_se_printed_as_SEM))
log_ci_if_printed_SD = (math.exp(math.log(ratio) - 1.96 * log_se_if_printed_SD),
                        math.exp(math.log(ratio) + 1.96 * log_se_if_printed_SD))

# ---------------------------------------------------------------- transfer
def beta_from_phi(phi):
    """KI equation: 1 + phi*(2.04**beta - 1) = 1.496."""
    return math.log(1 + (OUTPUT_RATIO - 1) / phi) / math.log(
        CURRENT_KI / CURRENT_WT)


def output_after_block(phi, beta, remaining_fraction):
    """KI output when the drug leaves `remaining_fraction` of current."""
    i = (CURRENT_KI / CURRENT_WT) * remaining_fraction
    return 1 + phi * (i**beta - 1)


phi_grid = [1.0, 0.8, 0.7, 0.6, 0.543, 0.5, 0.4, KO_REDUCTION]
beta_table = [{"phi": p, "beta": beta_from_phi(p)} for p in phi_grid]

# Acute drug data: what phi is required to reach the observed 69.45%
# reduction if the drug blocks all current (remaining fraction 0)?
# S_after = 1 - phi; reduction = 1 - (1-phi)/1.496.
phi_min_complete = 1 - (1 - DRUG_REDUCTION) * OUTPUT_RATIO
# If the drug leaves a fraction r of current, the requirement is weaker.
# Map the (phi, r) boundary at the observed reduction.
phi_min_by_r = {}
for r in [0.0, 0.05, 0.10, 0.20, 0.30]:
    # solve 1 - [1+phi*((2.04*r)**beta(phi)-1)]/1.496 = 0.6945
    lo, hi = 0.30, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        b = beta_from_phi(mid)
        red = 1 - output_after_block(mid, b, r) / OUTPUT_RATIO
        if red < DRUG_REDUCTION:
            lo = mid
        else:
            hi = mid
    phi_min_by_r[r] = (lo + hi) / 2

# Predicted reduction in a PPH emotional response for a drug that leaves
# 10% of current, across the phi range allowed by the acute data.
pred = []
for p in [phi_min_by_r[0.10], 0.6, 0.7, 0.8, 0.9, 1.0]:
    b = beta_from_phi(p)
    red = 1 - output_after_block(p, b, 0.10) / OUTPUT_RATIO
    pred.append({"phi": p, "beta": b, "reduction": red})

# ---------------------------------------------------------------- output
res = {
    "iwase": {
        "ratio_of_increases": ratio,
        "fieller_95ci": ci,
        "fieller_95ci_printed_as_SEM": ci_printed_as_SEM,
        "fieller_95ci_if_printed_SD": ci_if_printed_SD,
        "fieller_95ci_scale": "sa/sb are standard errors; printed +/- unknown; if printed SD divide by sqrt(n); if printed SEM use printed",
        "lognormal_95ci": log_ci,
        "lognormal_95ci_if_printed_SD": log_ci_if_printed_SD,
        "note": ("Ratio of mental-stress increases (+1003.3% vs +142.2%); "
                 "n=5/group; source prints +/- but not SD vs SEM. Fieller uses standard error; "
                 "if printed +/- is SD divide by sqrt(5); if printed +/- is SEM use printed; "
                 "independent groups; raw covariance unknown."),
    },
    "transfer": {
        "current_ratio": CURRENT_KI / CURRENT_WT,
        "output_ratio": OUTPUT_RATIO,
        "ko_reduction": KO_REDUCTION,
        "drug_reduction": DRUG_REDUCTION,
        "beta_if_phi_1": beta_from_phi(1.0),
        "beta_if_phi_ko": beta_from_phi(KO_REDUCTION),
        "phi_min_complete_block": phi_min_complete,
        "phi_min_by_remaining_current": phi_min_by_r,
        "beta_table": beta_table,
        "predicted_reduction_10pct_current": pred,
        "paper_value": 0.58,
        "verdict": ("beta=0.58 is the special case phi=1. The knockout fixes "
                    "phi_chronic=0.3375, which implies beta=1.269. The acute "
                    "drug data require phi_acute>=%.3f even with complete "
                    "block, so beta_acute<=%.3f. The exponent is not "
                    "identified by the published data; the honest bound is "
                    "0.57<=beta<=0.91 for phi_acute in [0.543,1]."
                    % (phi_min_complete, beta_from_phi(phi_min_complete))),
    },
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1)

print(json.dumps(res, indent=1))

# ---------------------------------------------------------------- figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9))

ax = axes[0]
phis = np.linspace(0.30, 1.0, 200)
betas = [beta_from_phi(p) for p in phis]
ax.plot(phis, betas, color="#1a237e", lw=2)
ax.axhline(0.58, color="#c62828", ls="--", lw=1,
           label="paper value (assumes $\\phi=1$)")
ax.axhline(1.269, color="#2e7d32", ls=":", lw=1,
           label="knockout-implied ($\\phi=0.34$)")
ax.axvline(phi_min_complete, color="#ef6c00", ls="-.", lw=1,
           label="acute lower bound ($\\phi=0.54$)")
ax.set_xlabel("fraction of emotional output carried by Na$_V$1.8 ($\\phi$)")
ax.set_ylabel("transfer exponent $\\beta$")
ax.set_title("A. The compression claim is not identified", fontsize=9)
ax.legend(fontsize=6.2, frameon=False, loc="upper right")
ax.set_xlim(0.30, 1.0)

ax = axes[1]
labels = ["complete\nblock", "95%", "90%", "80%", "70%"]
rs = [0.0, 0.05, 0.10, 0.20, 0.30]
vals = [phi_min_by_r[r] for r in rs]
ax.bar(range(len(rs)), vals, color="#37474f", width=0.62)
ax.set_xticks(range(len(rs)))
ax.set_xticklabels(labels, fontsize=7)
ax.set_ylabel("minimum $\\phi_{acute}$")
ax.set_title("B. Acute data require a larger channel fraction", fontsize=9)
ax.axhline(KO_REDUCTION, color="#c62828", ls="--", lw=1)
ax.text(4.2, KO_REDUCTION + 0.012, "chronic KO", color="#c62828",
        fontsize=6.5, ha="right")
for i, v in enumerate(vals):
    ax.text(i, v + 0.012, "%.2f" % v, ha="center", fontsize=6.5)
ax.set_ylim(0, 0.75)

fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig_transfer_identifiability.png"), dpi=300)
print("figure written")
