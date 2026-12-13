# -*- coding: utf-8 -*-
"""
Phase 3.4 (corrected) — Therapeutic requirements in absolute units.

The first version of this script asked for >=50% reduction in stress-evoked
output and <=25% reduction in thermal-evoked output, both measured against the
patient's own baseline. That spec is internally inconsistent with the model:
a pure multiplier reduces BOTH drives by exactly the same fraction, so no
single node can meet a fractional-sparing criterion. The panel that plotted
C, G and K against each other produced three identical lines, which is the
tell.

The corrected spec is absolute, because the two drives start from different
distances above normal:

    stress  = 7.06 x normal
    thermal = 3.70 x normal

A shared-gain block therefore normalises thermal sweating BEFORE it
normalises stress sweating. The binding safety constraint is a floor on
absolute thermal output, not a fractional sparing ratio.

Specification (clinically motivated):
    DEPTH  stress-evoked output <= 2.0 x normal
           (>=83% of the excess removed; a >=72% reduction from baseline,
            which is far stronger than the old >=50% baseline criterion)
    FLOOR  thermal-evoked output >= 0.75 x normal
           (surrogate palmar output floor; not proven whole-body thermoregulatory capacity)

The script solves the admissible block window for:
    - a command node (C): thermal untouched
    - a shared gain or throughput node (G, K): both drives scale together
    - a use-dependent gain node: stress block = ratio x thermal block

Inputs are the Phase 3.2 point estimates (Iwase 1997, PMID 9203126).
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, "phase3_therapeutic_results.json")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)

C_PPH = 1.905      # emotional command excess
G_PPH = 3.704      # shared gain
T_PPH = 1.0        # thermal drive assumed normal (assumption, stated)
K_PPH = 1.0        # gland throughput normal

STRESS_ABS = C_PPH * G_PPH * K_PPH      # 7.056 x normal
THERMAL_ABS = T_PPH * G_PPH * K_PPH     # 3.704 x normal

DEPTH_ABS = 2.0     # stress target, x normal
FLOOR_ABS = 0.75    # thermal floor, x normal


def stress_out(f_c=0.0, f_g=0.0, f_k=0.0):
    return STRESS_ABS * (1 - f_c) * (1 - f_g) * (1 - f_k)


def thermal_out(f_c=0.0, f_g=0.0, f_k=0.0):
    return THERMAL_ABS * (1 - f_g) * (1 - f_k)


def window_shared():
    """Admissible f for a node that scales both drives equally."""
    f_min = 1 - DEPTH_ABS / STRESS_ABS
    f_max = 1 - FLOOR_ABS / THERMAL_ABS
    return f_min, f_max


def window_use_dependent(ratio):
    """f_stress = ratio * f_thermal; ratio >= 1.

    Both fractional blocks must lie in [0,1]. The thermal-floor upper bound
    and the physical constraint ratio*f_thermal <= 1 both bind:
        f_max = min(1 - FLOOR_ABS/THERMAL_ABS, 1/ratio)
    If f_min > f_max, the admissible window is empty.
    """
    # stress: STRESS*(1-ratio*f) <= DEPTH  ->  f >= (1-DEPTH/STRESS)/ratio
    f_min = max(0.0, (1 - DEPTH_ABS / STRESS_ABS) / ratio)
    floor_bound = 1 - FLOOR_ABS / THERMAL_ABS
    f_max = min(floor_bound, 1.0 / ratio)
    return f_min, f_max


def window_command():
    """C block: thermal unchanged at 3.704 (above floor for any f)."""
    return 1 - DEPTH_ABS / STRESS_ABS, 1.0


shared = window_shared()
command = window_command()
use_dep = {r: window_use_dependent(r) for r in (1.0, 1.25, 1.5, 2.0, 3.0)}

# ---------------------------------------------------------------- tables
grid = []
for f in np.arange(0.0, 1.001, 0.05):
    grid.append({
        "f": round(float(f), 3),
        "stress_x_normal": round(float(stress_out(f_g=f)), 3),
        "thermal_x_normal": round(float(thermal_out(f_g=f)), 3),
        "meets_depth": bool(stress_out(f_g=f) <= DEPTH_ABS),
        "meets_floor": bool(thermal_out(f_g=f) >= FLOOR_ABS),
        "meets_both": bool(stress_out(f_g=f) <= DEPTH_ABS and
                           thermal_out(f_g=f) >= FLOOR_ABS),
    })

# The old, weak spec for comparison: >=50% reduction from the patient's own
# baseline. Leaves 3.53 x normal stress output.
weak_f = 0.5
weak = {
    "criterion": ">=50% reduction from patient baseline",
    "f": weak_f,
    "stress_x_normal": float(stress_out(f_g=weak_f)),
    "thermal_x_normal": float(thermal_out(f_g=weak_f)),
    "reading": ("a 50%% reduction still leaves %.1f x normal stress output, "
                "which is clinically hyperhidrotic; the old spec was too weak "
                "to be a therapeutic target" % stress_out(f_g=weak_f)),
}

# Overshoot: complete block drives thermal to zero.
overshoot = {
    "f_complete": 1.0,
    "thermal_x_normal": 0.0,
    "reading": ("complete shared block produces anhidrosis by construction; "
                "the floor is the reason a titratable, partial block is "
                "required"),
}

res = {
    "model": {"C": C_PPH, "G": G_PPH, "T": T_PPH, "K": K_PPH,
              "stress_abs_x_normal": STRESS_ABS,
              "thermal_abs_x_normal": THERMAL_ABS},
    "spec": {"depth_abs_x_normal": DEPTH_ABS, "floor_abs_x_normal": FLOOR_ABS,
             "note": ("absolute, not fractional: the drives start at "
                      "different distances above normal, so equal fractional "
                      "blocking is not equal clinical effect")},
    "windows": {
        "shared_gain_or_throughput": {
            "f_min": shared[0], "f_max": shared[1],
            "width": shared[1] - shared[0],
            "reading": ("a narrow %.0f-percentage-point window; below f_min "
                        "the patient is still hyperhidrotic, above f_max "
                        "model violates prespecified thermal-output floor"
                        % (100 * (shared[1] - shared[0]))),
        },
        "command": {
            "f_min": command[0], "f_max": command[1],
            "width": command[1] - command[0],
            "reading": ("wide window, but every point of it is bought with "
                        "central autonomic blockade; thermal output stays at "
                        "3.70 x normal, which is itself abnormal"),
        },
        "use_dependent": {
            "ratio_%.2f" % r: {"f_min": v[0], "f_max": v[1],
                               "width": max(0.0, v[1] - v[0])}
            for r, v in use_dep.items()
        },
    },
    "grid_shared": grid,
    "weak_spec": weak,
    "overshoot": overshoot,
    "verdict": (
        "A shared gain/throughput block has an admissible window of "
        "f = %.3f-%.3f (%.1f percentage points) if the thermal floor is 75%% "
        "of normal. Use-dependence widens it: a 1.5x stress-over-thermal block "
        "ratio gives %.3f-%.3f (%.1f points), and 2x gives %.3f-%.3f "
        "(%.1f points). The static model cannot distinguish a gain block from "
        "a gland-throughput block at all, because both are pure multipliers; "
        "only the dynamic model separates them. The command node is the only "
        "statically selective target, and it is central."
        % (shared[0], shared[1], 100 * (shared[1] - shared[0]),
           use_dep[1.5][0], use_dep[1.5][1],
           100 * max(0.0, use_dep[1.5][1] - use_dep[1.5][0]),
           use_dep[2.0][0], use_dep[2.0][1],
           100 * max(0.0, use_dep[2.0][1] - use_dep[2.0][0]))),
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1)
print(json.dumps({k: res[k] for k in ("windows", "weak_spec", "verdict")},
                 indent=1))
