# -*- coding: utf-8 -*-
"""Build Figure 6: the 2x2x2 experiment and its expected information.

Reads design_eig_results.json.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)

with open(os.path.join(HERE, "design_eig_results.json"), encoding="utf-8") as f:
    EIG = json.load(f)

plt.rcParams.update({"font.size": 7.4, "axes.titlesize": 8.2,
                     "axes.labelsize": 7.4, "legend.fontsize": 6.4,
                     "axes.spines.top": False, "axes.spines.right": False})
NAVY, RED, GREEN, ORANGE, GRAY = ("#1a237e", "#c62828", "#2e7d32",
                                  "#ef6c00", "#455a64")
LIGHT = "#e8eaf6"

fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.7),
                         gridspec_kw={"width_ratios": [1.25, 1.0]})

# ---------------- Panel A: design schematic
ax = axes[0]
ax.set_xlim(0, 10)
ax.set_ylim(0, 6.2)
ax.axis("off")
ax.set_title("A. The 2×2×2 design", fontsize=8, loc="left")

blocks = [(0.3, "carrier", GREEN), (5.2, "non-carrier", GRAY)]
for x0, label, color in blocks:
    ax.text(x0 + 2.2, 5.75, label, ha="center", fontsize=7.2, color=color,
            fontweight="bold")
    # column labels
    ax.text(x0 + 1.0, 5.15, "placebo", ha="center", fontsize=6.2, color=GRAY)
    ax.text(x0 + 3.35, 5.15, "active", ha="center", fontsize=6.2, color=GRAY)
    for row, (yy, ch) in enumerate([(3.9, "stress"), (2.3, "thermal")]):
        ax.text(x0 - 0.05, yy + 0.55, ch, ha="right", fontsize=6.2, color=GRAY)
        for col in range(2):
            ax.add_patch(FancyBboxPatch(
                (x0 + 0.3 + 2.35 * col, yy), 1.75, 1.1,
                boxstyle="round,pad=0.02,rounding_size=0.12",
                fc=LIGHT, ec=color, lw=1.0))
ax.annotate("", xy=(9.7, 1.5), xytext=(0.3, 1.5),
            arrowprops=dict(arrowstyle="-|>", lw=0.9, color=NAVY))
ax.text(5.0, 1.15, "each cell: stress- and thermal-evoked palmar gravimetry",
        ha="center", fontsize=6.2, color=NAVY)
ax.text(0.3, 0.45,
        "challenge separates stress-specific from shared; drug gives causation;\n"
        "genotype separates φ from β (only with all three)",
        fontsize=6.0, color=GRAY, va="bottom")

# ---------------- Panel B: expected information gain
ax = axes[1]
labels = ["obs.", "lean\n2×2", "full\n6", "full\n12", "full\n30"]
vals = [EIG["designs"]["observational"]["eig_nats"],
        EIG["designs"]["lean_2x2"]["eig_nats"],
        EIG["genotype_increment"]["n_carriers_6"]["eig_full"],
        EIG["genotype_increment"]["n_carriers_12"]["eig_full"],
        EIG["genotype_increment"]["n_carriers_30"]["eig_full"]]
colors = [GRAY, NAVY, GREEN, GREEN, GREEN]
bars = ax.bar(range(len(vals)), vals, color=colors, width=0.62)
ax.set_xticks(range(len(vals)))
ax.set_xticklabels(labels, fontsize=6.3)
ax.set_ylabel("expected information (nats)")
ax.set_title("B. What each design buys", fontsize=8, loc="left")
ax.set_ylim(0, 12.4)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.18, "%.2f" % v,
            ha="center", fontsize=5.8, color=GRAY)
ax.axhline(vals[1], color=NAVY, ls=":", lw=0.8)
ax.text(0.15, 10.15, "lean design", fontsize=5.6, color=NAVY)

fig.tight_layout(pad=0.4)
out = os.path.join(FIG, "fig6_design.png")
fig.savefig(out, dpi=300, bbox_inches="tight")

# ---- objective layout check: no overlapping text, everything on canvas
fig.canvas.draw()
rend = fig.canvas.get_renderer()
boxes = []
for ax in axes:
    for txt in ax.texts:
        if not txt.get_text().strip():
            continue
        bb = txt.get_window_extent(renderer=rend)
        boxes.append((txt.get_text()[:30].replace("\n", " "), bb))
overlaps = []
for i in range(len(boxes)):
    for j in range(i + 1, len(boxes)):
        a, b = boxes[i][1], boxes[j][1]
        if a.overlaps(b) and a.intersection(a, b).width * a.intersection(a, b).height > 4:
            overlaps.append((boxes[i][0], boxes[j][0]))
W, H = fig.canvas.get_width_height()
outside = [name for name, bb in boxes
           if bb.x0 < -1 or bb.y0 < -1 or bb.x1 > W + 1 or bb.y1 > H + 1]
print("wrote", out)
print("text boxes:", len(boxes), "overlaps:", overlaps, "outside:", outside)
