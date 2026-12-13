# -*- coding: utf-8 -*-
"""
Sensitivity of the therapeutic window, and SSNA->sweat relaxation.

Resolves the Section 2.2 / 2.7 inconsistency. The numeric window in the
manuscript is CONDITIONAL on sweat ratios matching SSNA ratios. This script
quantifies what happens when that assumption is relaxed, and propagates
uncertainty globally.

Baseline static model: R_s sweat ratio, R_t sweat ratio. Depth D (=2.0),
thermal floor F (=0.75). Shared-gain block f:
  f_min = 1 - D / R_s
  f_max = 1 - F / R_t
window = max(0, f_max - f_min).

Use-dependent variant (stress block = rho * thermal block f_t):
  f_min = (1 - D / R_s) / rho
  f_max = 1 - F / R_t     (on f_t)
window = max(0, f_max - f_min).

Channel->gain mapping `a`: f_G = a * f_channel. Reported window is on f_G;
channel-fraction window = f_G / a.

We do NOT claim `rho` is measured; it is the undemonstrated selectivity
mechanism. `a` (block on channel -> block on gain) is also assumed=1 by
default and relaxed here.
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "window_sensitivity_results.json")
rng = np.random.default_rng(20261130)

RS_SSNA = 7.0556
RT_SSNA = 3.7037
D = 2.0
F = 0.75


def window(Rs, Rt, D=D, F=F, rho=1.0):
    if Rs <= 0 or Rt <= 0:
        return 0.0
    f_min = max(0.0, (1 - D / Rs) / rho)
    f_max = min(1 - F / Rt, 1.0 / rho)
    return max(0.0, f_max - f_min)


def base():
    return window(RS_SSNA, RT_SSNA)


def ssna_sweat_sensitivity():
    """Vary sweat ratios independently of SSNA; show conditionality."""
    rows = []
    # scenarios; (name, R_s_sweat, R_t_sweat)
    scenarios = [
        ("SSNA == sweat (conditional baseline)", RS_SSNA, RT_SSNA),
        ("sweat amplification smaller", 4.0, 2.5),
        ("sweat amplification equal", 3.0, 3.0),
        ("sweat stress amp 5 / thermal 3", 5.0, 3.0),
        ("sweat stress amp 3 / thermal 2", 3.0, 2.0),
        ("sweat ratios inverted-ish", 3.0, 4.0),
    ]
    for name, rs, rt in scenarios:
        w = window(rs, rt)
        rows.append({"scenario": name, "R_s_sweat": rs, "R_t_sweat": rt,
                     "f_min": round(1 - D / rs, 4), "f_max": round(1 - F / rt, 4),
                     "window_width": round(w, 4),
                     "window_present": w > 0})
    return rows


def use_dependence():
    rows = []
    for rho in [1.0, 1.25, 1.5, 2.0, 3.0]:
        f_max = min(1 - F / RT_SSNA, 1.0 / rho)
        rows.append({"rho_stress_over_thermal_block": rho,
                     "f_min": round((1 - D / RS_SSNA) / rho, 4),
                     "f_max": round(f_max, 4),
                     "window_width": round(window(RS_SSNA, RT_SSNA, rho=rho), 4)})
    return rows


def monte_carlo(n=100000):
    # uncertainty on ratios (approx from Iwase scale), thresholds, mapping, rho
    rs = rng.normal(RS_SSNA, 1.5, n).clip(1.01)
    rt = rng.normal(RT_SSNA, 0.9, n).clip(0.8)
    Dd = rng.uniform(1.5, 2.5, n)
    Ff = rng.uniform(0.5, 0.9, n)
    rho = rng.uniform(1.0, 2.0, n)
    a = rng.uniform(0.6, 1.4, n)  # channel->gain mapping
    f_min = np.maximum(0.0, (1 - Dd / rs) / rho)
    f_max = np.minimum(1 - Ff / rt, 1.0 / rho)
    width = np.maximum(0.0, f_max - f_min)
    return {
        "n": n,
        "P_window_present": float(np.mean(width > 0)),
        "width_median": float(np.median(width)),
        "width_95CI": [float(np.percentile(width, 2.5)), float(np.percentile(width, 97.5))],
        "f_min_median": float(np.median(f_min)),
        "f_max_median": float(np.median(f_max)),
        # channel-fraction window = f_G / a
        "channel_width_median": float(np.median(width / a)),
    }


def main():
    res = {
        "baseline": {"R_s": RS_SSNA, "R_t": RT_SSNA, "D": D, "F": F,
                     "f_min": round(1 - D / RS_SSNA, 4), "f_max": round(1 - F / RT_SSNA, 4),
                     "window_width": round(base(), 4)},
        "note": ("Numeric window is model-derived, NOT established. Section "
                 "2.2 says SSNA ratios do not prove sweat-output ratios; "
                 "Section 2.6 uses R_s_sweat=R_s_SSNA, R_t_sweat=R_t_SSNA as "
                 "an EXPLICIT CONDITIONAL. Relaxing it changes the window; "
                 "see scenarios. `a` (channel block -> gain block) and `rho` "
                 "are assumed=1 and swept; `rho`'s biological mechanism is "
                 "undemonstrated."),
        "ssna_sweat_sensitivity": ssna_sweat_sensitivity(),
        "use_dependence": use_dependence(),
        "monte_carlo": monte_carlo(),
        "missing_measurement_ranking": [
            "independent palmar sweat-output ratios (R_s_sweat, R_t_sweat)",
            "thermal-drive t independent measurement",
            "sweat-layer transfer lambda and neuroeffector gain",
            "drug block fraction r and channel->gain mapping a",
            "clinical thresholds D and F",
            "use-dependent rho (stress vs thermal block ratio)",
            "gland capacity K vs neuronal gain G_n separation",
        ],
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
