# -*- coding: utf-8 -*-
"""Probabilistic sensitivity analysis of the static therapeutic window.

The point-estimate window (f = 0.717-0.798) treats the two Iwase ratios as
known. They are not: each is a ratio of two small-group means, and the printed
+/- convention is unstated. This script propagates the raw group means (normal
sampling, n = 5 per group) through the ratio and window arithmetic, under both
the SD and SEM readings of the printed +/-. It reports:

  P(window exists), median width, 95% width interval,
  P(gain > command), P(thermal ratio > 1), P(stress ratio > 1),
  and the window probability over clinical threshold choices.

The result is a fragility check, not a confidence interval for the window.
"""
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "window_psa_results.json")

N = 5
STRESS_P, STRESS_P_SD = 1003.3, 457.4
STRESS_C, STRESS_C_SD = 142.2, 58.4
THERM_P, THERM_P_SD = 290.0, 78.5
THERM_C, THERM_C_SD = 78.3, 25.4
DEFAULT_D, DEFAULT_F = 2.0, 0.75


def draw(reading, n_draws, rng):
    if reading == "SD":
        sp, sc = STRESS_P_SD, STRESS_C_SD
        tp, tc = THERM_P_SD, THERM_C_SD
    elif reading == "SEM":
        sp, sc = STRESS_P_SD * math.sqrt(N), STRESS_C_SD * math.sqrt(N)
        tp, tc = THERM_P_SD * math.sqrt(N), THERM_C_SD * math.sqrt(N)
    else:
        raise ValueError(reading)
    # sample group means from their sampling distributions
    mp = rng.normal(STRESS_P, sp / math.sqrt(N), n_draws)
    mc = rng.normal(STRESS_C, sc / math.sqrt(N), n_draws)
    tp = rng.normal(THERM_P, tp / math.sqrt(N), n_draws)
    tc = rng.normal(THERM_C, tc / math.sqrt(N), n_draws)
    # keep positive means (the observed means are many SEs above zero)
    ok = (mc > 0) & (tc > 0)
    rs = np.where(ok, mp / np.where(mc > 0, mc, np.nan), np.nan)
    rt = np.where(ok, tp / np.where(tc > 0, tc, np.nan), np.nan)
    return rs[ok], rt[ok]


def window_stats(rs, rt, D=DEFAULT_D, F=DEFAULT_F):
    f_min = 1.0 - D / rs
    f_max = 1.0 - F / rt
    lo = np.maximum(0.0, f_min)
    hi = np.minimum(1.0, f_max)
    width = np.maximum(0.0, hi - lo)
    present = width > 0
    # conditional on a non-empty window
    w = width[present]
    return {
        "n": int(len(rs)),
        "P_window": float(np.mean(present)),
        "P_no_window": float(1 - np.mean(present)),
        "width_median_all": float(np.median(width)),
        "width_median_given": float(np.median(w)) if len(w) else 0.0,
        "width_95_all": [float(np.percentile(width, 2.5)),
                         float(np.percentile(width, 97.5))],
        "width_95_given": ([float(np.percentile(w, 2.5)),
                            float(np.percentile(w, 97.5))] if len(w) else [0, 0]),
        "f_min_median": float(np.median(f_min)),
        "f_max_median": float(np.median(f_max)),
        "P_gain_gt_command": float(np.mean(rt > rs / rt)),
        "P_thermal_ratio_gt_1": float(np.mean(rt > 1)),
        "P_stress_ratio_gt_1": float(np.mean(rs > 1)),
        "P_fmax_negative": float(np.mean(f_max < 0)),
        "P_fmin_above_fmax": float(np.mean(lo > hi)),
    }


def main():
    rng = np.random.default_rng(20261212)
    n_draws = 400000
    out = {
        "note": ("Propagates the raw Iwase group means (normal sampling, n=5 "
                 "per group) through R_s, R_t and the window. P(window) is a "
                 "fragility probability under the stated sampling model, not a "
                 "confidence interval."),
        "point_estimate": {"f_min": 1 - DEFAULT_D / 7.0556,
                           "f_max": 1 - DEFAULT_F / 3.7037,
                           "width": (1 - DEFAULT_F / 3.7037) - (1 - DEFAULT_D / 7.0556)},
        "thresholds": {"depth_D": DEFAULT_D, "floor_F": DEFAULT_F},
        "readings": {},
    }
    draws = {}
    for reading in ("SD", "SEM"):
        rs, rt = draw(reading, n_draws, rng)
        draws[reading] = (rs, rt)
        out["readings"][reading] = window_stats(rs, rt)
        out["readings"][reading]["R_s_95"] = [float(np.percentile(rs, 2.5)),
                                              float(np.percentile(rs, 97.5))]
        out["readings"][reading]["R_t_95"] = [float(np.percentile(rt, 2.5)),
                                              float(np.percentile(rt, 97.5))]

    # Threshold sensitivity: P(window) over clinically plausible D and F.
    grid = []
    for D in (1.5, 2.0, 2.5, 3.0):
        for F in (0.50, 0.60, 0.75, 0.85):
            row = {"D": D, "F": F}
            for reading in ("SD", "SEM"):
                rs, rt = draws[reading]
                row[reading] = float(np.mean(
                    np.maximum(0.0, np.minimum(1.0, 1 - F / rt)
                               - np.maximum(0.0, 1 - D / rs)) > 0))
            grid.append(row)
    out["threshold_grid"] = grid

    # Which ratio drives the fragility? Fix one at its point estimate.
    fixed = {}
    for reading in ("SD", "SEM"):
        rs, rt = draws[reading]
        # R_s fixed, R_t varying
        rs0 = 7.0556
        f_min = 1 - DEFAULT_D / rs0
        f_max = 1 - DEFAULT_F / rt
        fixed[reading + "_Rs_fixed"] = float(np.mean(f_max > max(0.0, f_min)))
        # R_t fixed, R_s varying
        rt0 = 3.7037
        f_max0 = 1 - DEFAULT_F / rt0
        f_min2 = 1 - DEFAULT_D / rs
        fixed[reading + "_Rt_fixed"] = float(np.mean(f_max0 > np.maximum(0.0, f_min2)))
    out["fixed_input_window_probability"] = fixed

    # Sensitivity to an additive sweat-ratio deviation (the measurement-layer
    # assumption). Scale both ratios by a common factor k; the window is
    # invariant to a common scale, so this is a check, not a new result.
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
