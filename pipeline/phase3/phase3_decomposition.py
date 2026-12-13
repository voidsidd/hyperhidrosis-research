# -*- coding: utf-8 -*-
"""
Phase 3.2 — Re-decomposition of the PPH stress and thermal responses.

Iwase 1997 (PMID 9203126) reports, in the same five patients and five controls:
  mental arithmetic, tibial (glabrous) SSNA: +1003.3 +/- 457.4% vs +142.2 +/- 58.4%
  ambient 30 C,      tibial (glabrous) SSNA:  +290.0 +/- 78.5% vs  +78.3 +/- 25.4%
  hairy-skin (peroneal) responses: no significant group difference.

The mechanism paper previously said "thermal responses were normal" and used
only the mental ratio. That is a misquote of the source: the glabrous thermal
response is enhanced ~3.7-fold. This script derives the consequences.

Model (shared gain):
    S = K * G * (C + T)
with C the emotional command, T the thermal drive, G the shared final-path
gain. Control values normalised to 1. In PPH, C=c, T=t, G=g, K=1.

    stress ratio   R_s = c*g = 7.056
    thermal ratio  R_t = t*g = 3.704

If the thermal drive itself is normal (t=1), the data identify
    g = R_t = 3.70
    c = R_s/R_t = 1.91
i.e. the shared gain, not the command, is the dominant abnormality.
The decomposition is repeated over a sensitivity range for t.
"""
import json
import math
import os

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, "phase3_decomposition_results.json")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)

# Iwase 1997 verbatim (mean +/- printed value; SD/SEM not stated in source; n=5/group)
RS_A, RS_SA = 1003.3, 457.4
RS_B, RS_SB = 142.2, 58.4
RT_A, RT_SA = 290.0, 78.5
RT_B, RT_SB = 78.3, 25.4

RS = RS_A / RS_B
RT = RT_A / RT_B


def fieller(a, sa, b, sb, alpha=0.05):
    z = stats.norm.ppf(1 - alpha / 2)
    A = b**2 - z**2 * sb**2
    B = -2 * a * b
    C = a**2 - z**2 * sa**2
    disc = B**2 - 4 * A * C
    if A <= 0 or disc < 0:
        return None
    r = [(-B - math.sqrt(disc)) / (2 * A), (-B + math.sqrt(disc)) / (2 * A)]
    return (min(r), max(r))


N_GROUP = 5.0
# printed +/- type not stated; output both interpretations.
rs_ci_SEM = fieller(RS_A, RS_SA, RS_B, RS_SB)
rs_ci_SD = fieller(RS_A, RS_SA / math.sqrt(N_GROUP), RS_B, RS_SB / math.sqrt(N_GROUP))
rt_ci_SEM = fieller(RT_A, RT_SA, RT_B, RT_SB)
rt_ci_SD = fieller(RT_A, RT_SA / math.sqrt(N_GROUP), RT_B, RT_SB / math.sqrt(N_GROUP))
rs_ci = rs_ci_SEM  # legacy alias; unknown source convention
rt_ci = rt_ci_SEM  # legacy alias; unknown source convention

# Point decomposition under t=1
g_hat = RT
c_hat = RS / RT

# Bootstrap the two ratios (normal approximations on the means), then
# propagate to c and g. This is a sensitivity analysis, not a claim that
# the SEMs are exact.
rng = np.random.default_rng(42)
B = 200000
rs_sim = rng.normal(RS, math.sqrt((RS_SA / RS_B) ** 2 +
                                  (RS_A * RS_SB / RS_B**2) ** 2), B)
rt_sim = rng.normal(RT, math.sqrt((RT_SA / RT_B) ** 2 +
                                  (RT_A * RT_SB / RT_B**2) ** 2), B)
rs_sim = np.clip(rs_sim, 0.01, None)
rt_sim = np.clip(rt_sim, 0.01, None)
c_sim = rs_sim / rt_sim
g_sim = rt_sim
c_ci = np.percentile(c_sim, [2.5, 97.5])
g_ci = np.percentile(g_sim, [2.5, 97.5])
frac_g = g_sim / (g_sim + c_sim)
frac_g_log = np.log(g_sim) / np.log(g_sim * c_sim)

# Sensitivity to the thermal drive t (if t is not 1)
sens = []
for t in [0.6, 0.8, 1.0, 1.2, 1.5]:
    sens.append({"t": t, "g": RT / t, "c": RS / (RT / t)})

# The old decomposition in file 15: C=3.9, G=1.8 from the clonidine
# 46% *response rate* (not a percent reduction). Kept for comparison.
old = {"C": 3.9, "G": 1.8, "source": "file 15, f_C=f_K=0.7 assumption"}

res = {
    "inputs": {
        "stress_ratio": RS, "stress_ci_fieller": rs_ci,
        "stress_ci_fieller_printed_as_SEM": rs_ci_SEM,
        "stress_ci_fieller_if_printed_SD": rs_ci_SD,
        "thermal_ratio": RT, "thermal_ci_fieller": rt_ci,
        "thermal_ci_fieller_printed_as_SEM": rt_ci_SEM,
        "thermal_ci_fieller_if_printed_SD": rt_ci_SD,
        "resting_ratio": 36.5 / 25.3,
        "stress_ratio_absolute_increment": RS * 36.5 / 25.3,
        "thermal_ratio_absolute_increment": RT * 36.5 / 25.3,
        "absolute_increment_note": ("Percentages are relative to each group's own resting rate; "
                                    "absolute increment ratios scale percent ratios by resting ratio 36.5/25.3=1.44; c unchanged"),
        "stress_ratio_lognormal_ci": [
            math.exp(math.log(RS) - 1.96 * math.sqrt((RS_SA / RS_A) ** 2 +
                                                     (RS_SB / RS_B) ** 2)),
            math.exp(math.log(RS) + 1.96 * math.sqrt((RS_SA / RS_A) ** 2 +
                                                     (RS_SB / RS_B) ** 2))],
        "thermal_ratio_lognormal_ci": [
            math.exp(math.log(RT) - 1.96 * math.sqrt((RT_SA / RT_A) ** 2 +
                                                     (RT_SB / RT_B) ** 2)),
            math.exp(math.log(RT) + 1.96 * math.sqrt((RT_SA / RT_A) ** 2 +
                                                     (RT_SB / RT_B) ** 2))],
    },
    "decomposition_t_normal": {
        "g": g_hat, "c": c_hat,
        "g_bootstrap_95ci": [float(rt_ci[0]), float(rt_ci[1])],
        "g_interval_note": "under t=1 g=R_t; CI = Fieller for R_t, not independent bootstrap",
        "g_bootstrap_raw_95ci_sensitivity": [float(g_ci[0]), float(g_ci[1])],
        "c_bootstrap_95ci": [float(c_ci[0]), float(c_ci[1])],
        "c_uncertainty_conditions": "c=R_s/R_t; same small groups; raw covariance unavailable; CI CONDITIONAL on explicit covariance; independent R_s/R_t marginals assumed here; not fully recovered; point c=1.91 safe only as point",
        "fraction_of_total_amplification_from_g_median":
            float(np.median(frac_g)),
        "fraction_95ci": [float(np.percentile(frac_g, 2.5)),
                          float(np.percentile(frac_g, 97.5))],
        "fraction_of_total_amplification_from_g_log_median":
            float(np.median(frac_g_log)),
        "fraction_log_scale_95ci": [float(np.percentile(frac_g_log, 2.5)),
                                    float(np.percentile(frac_g_log, 97.5))],
        "fraction_scale_note": ("two definitions shown; conditional simplified bootstrap; "
                                "the linear fraction `frac_g=g/(g+c)`; log-scale `frac_g_log=log(g)/log(R_s)`; "
                                "neither is the only share; raw covariance unknown"),
    },
    "sensitivity_to_thermal_drive": sens,
    "old_decomposition": old,
    "verdict": (
        "Under a normal thermal drive, the shared gain is g=%.2f and the "
        "emotional command excess is c=%.2f. The old decomposition (C=3.9, "
        "G=1.8) used the clonidine 46%% response rate as if it were a percent "
        "reduction and assumed thermal normality. The direct physiological "
        "contrast says the opposite: gain is the larger term. The small n "
        "and wide ratio CIs are carried through; the direction is supported "
        "by the source's own significance statement, the magnitude is not "
        "precise." % (g_hat, c_hat)),
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1)
print(json.dumps(res, indent=1))

# ---------------------------------------------------------------- figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(4.2, 3.0))
labels = ["old model\n(file 15)", "re-decomposition\n(this analysis)"]
c_vals = [3.9, c_hat]
g_vals = [1.8, g_hat]
x = np.arange(2)
ax.bar(x - 0.18, c_vals, width=0.34, color="#1565c0", label="command $c$")
ax.bar(x + 0.18, g_vals, width=0.34, color="#c62828", label="shared gain $g$")
ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=7.5)
ax.set_ylabel("fold-change vs control")
ax.set_title("Which term is abnormal?", fontsize=9)
ax.legend(fontsize=7, frameon=False)
for i, (cv, gv) in enumerate(zip(c_vals, g_vals)):
    ax.text(i - 0.18, cv + 0.08, "%.2f" % cv, ha="center", fontsize=7)
    ax.text(i + 0.18, gv + 0.08, "%.2f" % gv, ha="center", fontsize=7)
ax.set_ylim(0, 4.6)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig_decomposition.png"), dpi=300)
print("figure written")
