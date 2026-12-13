# -*- coding: utf-8 -*-
"""Build Figure 5: the static window, use-dependence, and its uncertainty.

Reads phase3_therapeutic_results.json and window_psa_results.json.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)

with open(os.path.join(HERE, "phase3_therapeutic_results.json"), encoding="utf-8") as f:
    TH = json.load(f)
with open(os.path.join(HERE, "window_psa_results.json"), encoding="utf-8") as f:
    PSA = json.load(f)

STRESS = TH["model"]["stress_abs_x_normal"]
THERMAL = TH["model"]["thermal_abs_x_normal"]
DEPTH = TH["spec"]["depth_abs_x_normal"]
FLOOR = TH["spec"]["floor_abs_x_normal"]
shared = TH["windows"]["shared_gain_or_throughput"]
command = TH["windows"]["command"]

plt.rcParams.update({"font.size": 7.4, "axes.titlesize": 8.2,
                     "axes.labelsize": 7.4, "legend.fontsize": 6.4,
                     "axes.spines.top": False, "axes.spines.right": False})
NAVY, RED, GREEN, ORANGE, GRAY = ("#1a237e", "#c62828", "#2e7d32",
                                  "#ef6c00", "#455a64")

fig, axes = plt.subplots(1, 3, figsize=(7.4, 2.65))

# Panel A: output vs fractional block
ax = axes[0]
fs = np.linspace(0, 1, 200)
ax.plot(fs, STRESS * (1 - fs), color=RED, lw=2, label="stress-evoked")
ax.plot(fs, THERMAL * (1 - fs), color=ORANGE, lw=2, label="thermal-evoked")
ax.axhline(DEPTH, color=GRAY, ls="--", lw=1)
ax.axhline(FLOOR, color=GRAY, ls="--", lw=1)
ax.axhline(1.0, color="#90a4ae", ls=":", lw=1)
ax.axvspan(shared["f_min"], shared["f_max"], color="#c8e6c9", alpha=0.8, zorder=0)
ax.set_xlim(0, 1)
ax.set_ylim(0, 7.6)
ax.set_xlabel("fractional block of shared gain $f$")
ax.set_ylabel("evoked output ($\\times$ normal)")
ax.set_title("A. The point-estimate window", fontsize=8, loc="left")
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.55, 1.0))
ax.text(0.02, DEPTH + 0.18, "depth target 2$\\times$", fontsize=5.6, color=GRAY)
ax.text(0.02, FLOOR - 0.28, "thermal floor 0.75$\\times$", fontsize=5.6, color=GRAY)
ax.text(0.5 * (shared["f_min"] + shared["f_max"]), 6.05,
        "$f$ = %.2f–%.2f" % (shared["f_min"], shared["f_max"]),
        fontsize=5.9, color=GREEN, ha="center")
ax.annotate("", xy=(shared["f_max"], 5.85), xytext=(shared["f_min"], 5.85),
            arrowprops=dict(arrowstyle="<->", lw=0.8, color=GREEN))

# Panel B: window width vs use-dependence
ax = axes[1]
ratios = np.linspace(1.0, 3.0, 200)
widths = []
for r in ratios:
    f_min = max(0.0, (1 - DEPTH / STRESS) / r)
    f_max = min(1 - FLOOR / THERMAL, 1.0 / r)
    widths.append(max(0.0, f_max - f_min))
ax.plot(ratios, 100 * np.array(widths), color=NAVY, lw=2)
ax.axhline(100 * command["width"], color="#1565c0", ls="--", lw=1,
           label="command block (ceiling)")
ax.axvline(1.0, color=RED, ls=":", lw=1)
ax.set_xlabel("stress/thermal block ratio $\\rho$")
ax.set_ylabel("admissible width (points)")
ax.set_title("B. Use-dependence is bounded", fontsize=8, loc="left")
ax.set_ylim(0, 60)
ax.set_xlim(1.0, 3.0)
ax.legend(frameon=False, loc="lower right")
for r in (1.5, 2.0, 3.0):
    f_min = max(0.0, (1 - DEPTH / STRESS) / r)
    f_max = min(1 - FLOOR / THERMAL, 1.0 / r)
    w = 100 * max(0.0, f_max - f_min)
    ax.plot(r, w, "o", color=NAVY, ms=4)
    ax.text(r, w + 1.7, "%.0f" % w, ha="center", fontsize=6.0)

# Panel C: P(window) vs depth target, from the PSA threshold grid
ax = axes[2]
grid = PSA["threshold_grid"]
Ds = sorted({row["D"] for row in grid if abs(row["F"] - 0.75) < 1e-9})
for reading, color, marker in (("SD", GREEN, "o"), ("SEM", RED, "s")):
    ys = [next(row[reading] for row in grid
               if abs(row["D"] - D) < 1e-9 and abs(row["F"] - 0.75) < 1e-9)
          for D in Ds]
    ax.plot(Ds, ys, color=color, marker=marker, ms=4, lw=1.6,
            label="printed ± = %s" % ("SD" if reading == "SD" else "SEM"))
ax.axhline(0.5, color=GRAY, ls=":", lw=0.8)
ax.set_xlabel("depth target $D$ ($\\times$ normal)")
ax.set_ylabel("P(window exists)")
ax.set_title("C. The window can close", fontsize=8, loc="left")
ax.set_ylim(0, 1.04)
ax.set_xlim(1.4, 3.1)
ax.legend(frameon=False, loc="lower right")
ax.text(2.02, 0.30, "paper's $D=2$", fontsize=5.7, color=GRAY, rotation=90,
        va="bottom", ha="left")

fig.tight_layout(pad=0.4)
out = os.path.join(FIG, "fig5_therapeutic.png")
fig.savefig(out, dpi=300, bbox_inches="tight")
print("wrote", out)
