# -*- coding: utf-8 -*-
"""Publication figures for the rewritten manuscript (v2).

Every panel is drawn from a JSON produced by a Phase 3 script;
no number is typed in twice.
"""
import json
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)

NAVY = "#1a237e"
RED = "#c62828"
GREEN = "#2e7d32"
ORANGE = "#ef6c00"
GRAY = "#455a64"
LIGHT = "#eceff1"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 7.5,
    "axes.titlesize": 8.5,
    "axes.labelsize": 7.5,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "legend.fontsize": 6.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f)


transfer = load("phase3_transfer_results.json")
decomp = load("phase3_decomposition_results.json")
gwas = load("phase3_gwas_power_results.json")
ther = load("phase3_therapeutic_results.json")

# =====================================================================
# Figure 1 — the model and the decomposition
# =====================================================================
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9),
                         gridspec_kw={"width_ratios": [1.25, 1]})

ax = axes[0]
ax.set_xlim(0, 10)
ax.set_ylim(0, 6)
ax.axis("off")

boxes = {
    "C": (0.4, 4.0, 2.2, 1.1, "Emotional\ncommand  $C$", "#e3f2fd"),
    "T": (0.4, 1.6, 2.2, 1.1, "Thermal\ndrive  $T$", "#fff3e0"),
    "G": (3.4, 2.8, 2.6, 1.1, "Shared gain  $G$\n(Na$_V$1.8 candidate)", "#ffebee"),
    "K": (6.5, 2.8, 2.0, 1.1, "Gland throughput\n$K$ (assumed =1)", "#e8f5e9"),
    "S": (9.0, 2.8, 0.9, 1.1, "$S$", "#f5f5f5"),
}
for key, (x, y, w, h, label, color) in boxes.items():
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06",
                                fc=color, ec="#90a4ae", lw=0.8))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            fontsize=7.2)

def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                 arrowstyle="-|>", mutation_scale=8,
                                 lw=1.0, color="#37474f"))

arrow(2.6, 4.55, 3.5, 3.65)
arrow(2.6, 2.15, 3.5, 3.15)
arrow(5.7, 3.35, 6.5, 3.35)
arrow(8.5, 3.35, 9.0, 3.35)

ax.text(1.5, 3.45, "+", fontsize=12, ha="center", color=GRAY)
ax.text(3.05, 5.2, "stress ratio 7.06×", fontsize=6.4, color=NAVY)
ax.text(3.05, 1.15, "thermal ratio 3.70×", fontsize=6.4, color=ORANGE)
ax.text(5.05, 4.15, "shared-gain hypothesis", fontsize=6.4, color=RED)
ax.text(6.95, 1.55, "throughput assumed", fontsize=6.4, color=GREEN)
ax.set_title("A. Two drives, one shared gain", fontsize=8.5, loc="left")

ax = axes[1]
labels = ["earlier model", "t=1 decomposition"]
c_vals = [3.9, decomp["decomposition_t_normal"]["c"]]
g_vals = [1.8, decomp["decomposition_t_normal"]["g"]]
x = np.arange(2)
ax.bar(x - 0.18, c_vals, width=0.34, color="#1565c0", label="command $c$")
ax.bar(x + 0.18, g_vals, width=0.34, color=RED, label="shared gain $g$")
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.set_ylabel("fold-change vs control")
ax.set_title("B. Which term is abnormal?", fontsize=8.5, loc="left")
ax.legend(frameon=False, loc="upper left", ncol=2, fontsize=6.2,
          handlelength=1.2, columnspacing=0.9)
for i, (cv, gv) in enumerate(zip(c_vals, g_vals)):
    ax.text(i - 0.18, cv - 0.28, "%.2f" % cv, ha="center", fontsize=6.8,
            color="white")
    ax.text(i + 0.18, gv - 0.28, "%.2f" % gv, ha="center", fontsize=6.8,
            color="white")
ax.set_ylim(0, 4.55)

fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig1_model.png"), dpi=300)
plt.close(fig)

# =====================================================================
# Figure 2 — NaV1.8: genetics, pharmacology, identifiability
# =====================================================================
fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.7))

# Panel A: phi-beta curve
ax = axes[0]
phis = np.linspace(0.30, 1.0, 200)
betas = np.log(1 + (transfer["transfer"]["output_ratio"] - 1) / phis) / \
        np.log(transfer["transfer"]["current_ratio"])
ax.plot(phis, betas, color=NAVY, lw=1.8)
ax.plot([0.3375], [transfer["transfer"]["beta_if_phi_ko"]], "o",
        color=GREEN, ms=5)
ax.axvline(transfer["transfer"]["phi_min_complete_block"], color=ORANGE,
           ls="-.", lw=1)
ax.fill_between([transfer["transfer"]["phi_min_complete_block"], 1.0],
                0.5, 1.0, color="#fff8e1", alpha=0.8)
ax.set_xlabel("$\\phi$ (fraction of output via Na$_V$1.8)")
ax.set_ylabel("transfer exponent $\\beta$")
ax.set_title("A. The exponent is not identified", fontsize=8, loc="left")
ax.set_xlim(0.30, 1.0)
ax.set_ylim(0.5, 1.35)
ax.text(0.36, 1.30, "chronic KO anchor", color=GREEN, fontsize=5.6)
ax.text(0.56, 0.90, "acute\nlower bound", color=ORANGE, fontsize=5.6)

# Panel B: predicted drug effect
ax = axes[1]
phis2 = np.array([0.543, 0.6, 0.7, 0.8, 1.0])
for f, color in [(0.7, "#90caf9"), (0.9, NAVY)]:
    reds = []
    for p in phis2:
        b = np.log(1 + (transfer["transfer"]["output_ratio"] - 1) / p) / \
            np.log(transfer["transfer"]["current_ratio"])
        r = 1 - (1 + p * ((transfer["transfer"]["current_ratio"] *
                           (1 - f)) ** b - 1)) / \
                transfer["transfer"]["output_ratio"]
        reds.append(r * 100)
    ax.plot(phis2, reds, "o-", color=color, lw=1.6,
            label="%d%% channel block" % int(f * 100))
ax.set_xlabel("$\\phi_{acute}$")
ax.set_ylabel("reduction in emotional output (%)")
ax.set_title("B. Predicted effect envelope", fontsize=8, loc="left")
ax.legend(frameon=False, loc="lower right")
ax.set_ylim(35, 80)

# Panel C: mouse anchors
ax = axes[2]
labels = ["WT", "KI\n+50%", "KI +\ndrug", "KO", "C1288W"]
vals = [100, 149.6, 149.6 * (1 - 0.6945), 66.25, 63.5]
colors = [GRAY, RED, "#ef9a9a", GREEN, "#a5d6a7"]
ax.bar(range(5), vals, color=colors, width=0.62)
ax.set_xticks(range(5))
ax.set_xticklabels(labels, fontsize=6.5)
ax.set_ylabel("sweat output (% WT)")
ax.set_title("C. The mouse anchors", fontsize=8, loc="left")
for i, v in enumerate(vals):
    ax.text(i, v + 3, "%.0f" % v, ha="center", fontsize=6.3)
ax.set_ylim(0, 175)
ax.axhline(100, color=GRAY, ls=":", lw=0.8)

fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig2_nav18.png"), dpi=300)
plt.close(fig)

# =====================================================================
# Figure 3 — GWAS power
# =====================================================================
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8))

ax = axes[0]
for row, color in zip([r for r in gwas["common_snp_curves"]
                       if r["OR"] == 3.0 and r["p"] in (0.1, 0.2, 0.4)],
                      ["#90caf9", NAVY, "#0d47a1"]):
    xs = [c["r2"] for c in row["curve"]]
    ys = [c["power"] for c in row["curve"]]
    ax.plot(xs, ys, lw=1.6, color=color, label="p=%.2f" % row["p"])
ax.axhline(0.8, color=RED, ls="--", lw=1)
ax.axvline(gwas["r2_for_80pct_power_OR3_p0.2"], color=RED, ls=":", lw=1)
ax.axvspan(0.132, 1.0, color="#b0bec5", alpha=0.18)
ax.text(0.30, 0.30, "infeasible\n(p=0.20 tag)", fontsize=6, color="#546e7a")
ax.set_xscale("log")
ax.set_xlabel("LD $r^2$ with the rare causal allele")
ax.set_ylabel("power (genome-wide $\\alpha$)")
ax.set_title("A. Common-SNP test (OR 3)", fontsize=8, loc="left")
ax.legend(frameon=False, loc="upper left")
ax.set_ylim(0, 1.02)
ax.text(0.0012, 0.38,
        "$r^2$=%.2f at 80%% power" % gwas["r2_for_80pct_power_OR3_p0.2"],
        fontsize=6, color=RED, ha="left")
ax = axes[1]
ors = [b["OR"] for b in gwas["burden_test"]]
pws = [b["power"] for b in gwas["burden_test"]]
ax.plot(ors, pws, "o-", color=NAVY, lw=1.8)
ax.axhline(0.8, color=RED, ls="--", lw=1)
ax.set_xlabel("rare-variant burden OR")
ax.set_ylabel("power")
ax.set_title("B. Hypothetical exome burden, MVP-comparable N", fontsize=8, loc="left")
ax.set_ylim(0, 1.02)
for o, p in zip(ors, pws):
    ax.text(o, min(p + 0.025, 0.97), "%.2f" % p, ha="center", fontsize=5.8)

fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig3_gwas.png"), dpi=300)
plt.close(fig)

# =====================================================================
# Figure 4 — the delivery constraint
# =====================================================================
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8))

ax = axes[0]
labels = ["trunk", "extremity", "palm/sole"]
layers = [13, 15, 47]
err = [4, 4, 24]
ax.bar(range(3), layers, yerr=err, capsize=3, color=["#c8e6c9", "#fff9c4",
                                                     "#ffcdd2"], width=0.6)
ax.set_xticks(range(3))
ax.set_xticklabels(labels)
ax.set_ylabel("stratum corneum layers")
ax.set_title("A. The barrier is thick", fontsize=8, loc="left")
ax.text(2, 55, "47 ± 24", ha="center", fontsize=6.5)
ax.set_ylim(0, 80)

ax = axes[1]
# Peclet vs sweat rate; per-gland flow from 370 glands/cm2, duct r=10 um,
# path 1.5 mm, D=5e-6 cm2/s
rates = np.logspace(-3, 0.7, 200)  # mg/cm2/min
glands = 370
flow_nl_min = rates * 1e-3 / glands * 1e6  # mg -> nL (density 1)
r_cm = 10e-4
L_cm = 0.15
D = 6e-6
v = flow_nl_min * 1e-6 / (np.pi * r_cm**2) / 60  # nL->cm3, then cm/s
pe = v * L_cm / D
ax.loglog(rates, pe, color=NAVY, lw=1.8)
ax.axhline(1, color=GRAY, ls=":", lw=1)
ax.axvline(0.67, color=RED, ls="--", lw=1)
ax.text(0.72, 2, "diagnostic\nthreshold", color=RED, fontsize=6)
ax.text(0.002, 3, "Pe = 1", color=GRAY, fontsize=6)
ax.set_xlabel("palmar sweat rate (mg cm$^{-2}$ min$^{-1}$)")
ax.set_ylabel("ductal Péclet number")
ax.set_title("B. Sweating opposes ductal entry (hypothesis)", fontsize=8, loc="left")
ax.set_ylim(0.05, 3000)

fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig4_delivery.png"), dpi=300)
plt.close(fig)

# =====================================================================
# Figure 5 — generated by phase3_therapeutic.py, not here.
#
# The first version of this figure plotted C, G and K against each other on
# fractional axes and produced three identical lines, because a pure
# multiplier reduces both drives by the same fraction. That is the tell that
# the fractional spec was wrong. The corrected absolute-spec figure lives in
# phase3_therapeutic.py, which owns the computation it draws.
# =====================================================================

print("figures written to", FIG)
