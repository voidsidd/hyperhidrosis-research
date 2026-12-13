# -*- coding: utf-8 -*-
"""
Phase 3.3 — Why a common-variant GWAS cannot see a rare-variant channelopathy,
and what test would.

Inputs:
  MVP hyperhidrosis GWAS (Verma 2024, PMID 39024449):
      n = 622,870; 3,836 cases; 619,034 controls.
  SCN10A rare-variant carrier frequency in combined controls
      (Yamauchi 2026, PMID 42467787): 82/1,304 = 6.29% (source prints 6.8%; 82/1304=6.288%).
  Observed familial enrichment: 6/32 = 18.75%.

The question is not "does a common SNP with OR 3 at 7% frequency have power?"
It obviously does. The question is whether a *common* SNP can tag an
allelic-heterogeneous set of rare coding variants at the r^2 needed to be
detected. The script computes that threshold, and the power of the correct
test (rare-variant burden).
"""
import json
import math
import os

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, "phase3_gwas_power_results.json")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)

N_CASE = 3836
N_CTRL = 622870 - N_CASE
Q_RARE = 82 / 1304
ALPHA = 5e-8
Z_ALPHA = stats.norm.ppf(1 - ALPHA / 2)


def power_logor(n_case, n_ctrl, p_ctrl, or_value, alpha=ALPHA):
    """Asymptotic power of a 1-df log-OR test at a given control frequency."""
    beta = math.log(or_value)
    p_case = p_ctrl * or_value / (1 - p_ctrl + p_ctrl * or_value)
    var = (1 / (n_case * p_case * (1 - p_case)) +
           1 / (n_ctrl * p_ctrl * (1 - p_ctrl)))
    lam = beta**2 / var
    z = stats.norm.ppf(1 - alpha / 2)
    return float(stats.norm.cdf(math.sqrt(lam) - z)), float(lam)


def beta_common(beta_rare, r2, p, q):
    """Expected common-SNP log-OR when it tags a dominant rare variant."""
    var_rare = q * (1 - q)
    var_common = 2 * p * (1 - p)
    return beta_rare * math.sqrt(r2 * var_rare / var_common)


# ---------------------------------------------------------------- burden
burden = []
for or_value in [1.25, 1.5, 2.0, 3.0, 4.0]:
    pw, lam = power_logor(N_CASE, N_CTRL, Q_RARE, or_value)
    burden.append({"OR": or_value, "power": pw, "noncentrality": lam})

# ---------------------------------------------------------------- common SNP
r2_grid = np.logspace(-3, 0, 61)
common = []
for or_value in [2.0, 3.0]:
    for p in [0.10, 0.20, 0.40]:
        row = {"OR": or_value, "p": p, "curve": []}
        for r2 in r2_grid:
            b = beta_common(math.log(or_value), r2, p, Q_RARE)
            # the case frequency implied by the common-SNP effect
            p_case = p * math.exp(b) / (1 - p + p * math.exp(b))
            var = (1 / (N_CASE * p_case * (1 - p_case)) +
                   1 / (N_CTRL * p * (1 - p)))
            lam = b**2 / var
            pw = float(stats.norm.cdf(math.sqrt(lam) - Z_ALPHA))
            row["curve"].append({"r2": float(r2), "beta": b,
                                 "power": pw, "noncentrality": lam})
        common.append(row)

# r2 needed for 80% power, OR=3, p=0.2
target = next(r for r in common if r["OR"] == 3.0 and r["p"] == 0.20)
r2_80 = None
for i in range(1, len(target["curve"])):
    if (target["curve"][i - 1]["power"] < 0.8 <=
            target["curve"][i]["power"]):
        # log-linear interpolation
        a, b = target["curve"][i - 1], target["curve"][i]
        f = (0.8 - a["power"]) / (b["power"] - a["power"])
        r2_80 = math.exp(math.log(a["r2"]) +
                         f * (math.log(b["r2"]) - math.log(a["r2"])))
        break

# Maximum feasible LD given allele frequencies (rare allele vs common tag).
# For allele freqs p<=q the max r2 is p(1-q)/(q(1-p)).
def _max_r2(p, q):
    return p * (1 - q) / (q * (1 - p))


P_ALLELE_SINGLE = 1 - math.sqrt(1 - Q_RARE)
MAX_R2_SINGLE = _max_r2(P_ALLELE_SINGLE, 0.20)
P_ALLELE_EACH = 1 - math.sqrt(1 - Q_RARE / 6)
MAX_R2_EACH = _max_r2(P_ALLELE_EACH, 0.20)

# The power of the common-SNP test if the tag is perfect (r2=1), for contrast
perfect = []
for or_value in [1.5, 2.0, 3.0]:
    b = beta_common(math.log(or_value), 1.0, 0.20, Q_RARE)
    p_case = 0.20 * math.exp(b) / (1 - 0.20 + 0.20 * math.exp(b))
    var = (1 / (N_CASE * p_case * (1 - p_case)) +
           1 / (N_CTRL * 0.20 * 0.80))
    lam = b**2 / var
    perfect.append({"causal_OR": or_value,
                "OR_tag": math.exp(b),
                "power_r2_1": float(
        stats.norm.cdf(math.sqrt(lam) - Z_ALPHA)), "lambda": lam,
                "note": "causal OR at rare q; common p=0.2 tag; r2=1 not feasible if p_tag!=p_causal; NOT causal-OR-preserving; NOT like-for-like vs burden"})

res = {
    "design": {"n_case": N_CASE, "n_control": N_CTRL,
               "q_rare_control": Q_RARE, "alpha": ALPHA,
               "causal_allele_freq_single_interpretation": P_ALLELE_SINGLE,
               "max_r2_single_allele_vs_tag_p0.2": MAX_R2_SINGLE,
               "max_r2_per_allele_vs_tag_p0.2": MAX_R2_EACH},
    "burden_test": burden,
    "common_snp_curves": common,
    "r2_for_80pct_power_OR3_p0.2": r2_80,
    "common_snp_perfect_tag": perfect,
    "verdict": (
        "NOT like-for-like vs burden. NOT OR-preserving tag. Single causal variant at q=0.0629 OR=1.5 has same power ~0.9605 as perfect tag r2=1 at p_tag=p_causal=q; gene-level multiple testing genome-wide; q_rare from small source not population proof."
    ),
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1)
print(json.dumps({k: v for k, v in res.items()
                  if k != "common_snp_curves"}, indent=1))

# ---------------------------------------------------------------- figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9))

ax = axes[0]
for row in common:
    if row["OR"] == 3.0:
        xs = [c["r2"] for c in row["curve"]]
        ys = [c["power"] for c in row["curve"]]
        ax.plot(xs, ys, lw=1.5, label="p=%.2f" % row["p"])
ax.axhline(0.8, color="#c62828", ls="--", lw=1)
ax.axvline(r2_80, color="#c62828", ls=":", lw=1)
ax.set_xscale("log")
ax.set_xlabel("LD $r^2$ between common SNP and rare causal variant")
ax.set_ylabel("power (genome-wide $\\alpha$)")
ax.set_title("A. Common-SNP test, OR 3", fontsize=9)
ax.legend(fontsize=6.5, frameon=False)
ax.set_ylim(0, 1.02)

ax = axes[1]
ors = [b["OR"] for b in burden]
pws = [b["power"] for b in burden]
ax.plot(ors, pws, "o-", color="#1a237e", lw=2)
ax.axhline(0.8, color="#c62828", ls="--", lw=1)
ax.set_xlabel("burden OR")
ax.set_ylabel("power")
ax.set_title("B. Hypothetical exome burden, MVP-comparable N", fontsize=9)
ax.set_ylim(0, 1.02)
for o, p in zip(ors, pws):
    ax.text(o, min(p + 0.03, 0.98), "%.3f" % p, ha="center", fontsize=6.5)

fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig_gwas_power.png"), dpi=300)
print("figure written")
