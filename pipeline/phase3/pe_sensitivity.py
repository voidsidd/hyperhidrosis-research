# -*- coding: utf-8 -*-
"""Sensitivity of the ductal Peclet number to every assumed constant.

Pe = v L / D, v = q_g / (pi r^2), q_g = Q / (1000 N)  [Q mg/cm2/min,
sweat density 1 g/mL, N glands/cm2, r duct radius cm, L duct length cm,
D diffusion coefficient cm2/s].  Central values are the ones stated in the
manuscript.  One-at-a-time ranges give a tornado; joint uniform ranges give
a 5-95% envelope.  This is an order-of-magnitude physical model, not a
measurement.
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pe_sensitivity_results.json")

CENTRAL = dict(Q=0.67, N=370.0, r=1.0e-3, L=0.15, D=6.0e-6)
RANGES = dict(Q=(0.3, 1.0), N=(100.0, 600.0), r=(0.5e-3, 2.0e-3),
              L=(0.05, 0.20), D=(3.0e-6, 1.0e-5))


def pe(Q=0.67, N=370.0, r=1.0e-3, L=0.15, D=6.0e-6):
    q_g = Q / (1000.0 * N)          # cm3/min per gland
    v = q_g / (np.pi * r * r) / 60  # cm/s
    return v * L / D


def crossover(Q=0.67, **kw):
    """Sweat rate at which Pe = 1 (linear in Q)."""
    return Q / pe(Q=Q, **kw)


def main():
    central = float(pe(**CENTRAL))
    tornado = {}
    for k, (lo, hi) in RANGES.items():
        args_lo = dict(CENTRAL); args_lo[k] = lo
        args_hi = dict(CENTRAL); args_hi[k] = hi
        vals = [float(pe(**args_lo)), float(pe(**args_hi))]
        tornado[k] = {"low_input": lo, "high_input": hi,
                      "Pe_range": [min(vals), max(vals)],
                      "fold_range": max(vals) / min(vals)}

    rng = np.random.default_rng(20261212)
    n = 200_000
    draws = {k: rng.uniform(lo, hi, n) for k, (lo, hi) in RANGES.items()}
    joint = pe(**draws)
    lo95, hi95 = np.percentile(joint, [5, 95])
    cross = crossover(**{k: v for k, v in CENTRAL.items() if k != "Q"})
    cross_draws = 1000.0 * draws["N"] * np.pi * draws["r"] ** 2 * draws["D"] * 60 / draws["L"]

    res = {
        "central": {"inputs": CENTRAL, "Pe_at_threshold": central,
                    "crossover_mg_cm2_min": float(cross),
                    "shunt_permeability_cm_s":
                        float(CENTRAL["D"] * CENTRAL["N"]
                              * np.pi * CENTRAL["r"] ** 2 / CENTRAL["L"])},
        "tornado_one_at_a_time": tornado,
        "joint_uniform": {
            "ranges": {k: list(v) for k, v in RANGES.items()},
            "Pe_5_95": [float(lo95), float(hi95)],
            "crossover_5_95_mg_cm2_min": [float(np.percentile(cross_draws, 5)),
                                         float(np.percentile(cross_draws, 95))],
            "fraction_Pe_gt_1_at_threshold": float(np.mean(joint > 1)),
        },
        "note": ("Order-of-magnitude duct model. r=10 um, L=1.5 mm, N=370/cm2, "
                 "D=6e-6 cm2/s, Q=0.67 mg/cm2/min are assumptions, not "
                 "measurements of the same duct. The measured 40x skin-flux "
                 "difference is separate and does not depend on this model."),
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
