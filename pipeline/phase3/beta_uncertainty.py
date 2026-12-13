# -*- coding: utf-8 -*-
"""Propagate published measurement error into the NaV1.8 transfer exponent.

Inputs (all quoted from the source):
  current density  52 +/- 7  -> 106 +/- 12 pA/pF   (p.R14L vs WT)
  sweat phenotype  KI +48.9 +/- 21.9 % (M), +50.3 +/- 18.7 % (F)
  acute block      A-887826 -70.3 +/- 5.4 % (M), -68.6 +/- 4.8 % (F)

The printed +/- is treated as SEM; if it is SD the intervals scale by
1/sqrt(n) and are narrower.  The current ratio and the sweat-output ratio
are combined as independent log-normal / normal draws.  This is a
sensitivity envelope for a phenomenological model, not a biological
confidence interval.
"""
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "beta_uncertainty_results.json")
rng = np.random.default_rng(20261212)
N = 400_000

I_MEAN = 106.0 / 52.0
R_MEAN = 1.0 + (48.9 + 50.3) / 200.0
RED_MEAN = (70.3 + 68.6) / 200.0


def se_ratio(a, sa, b, sb):
    return math.sqrt((sa / a) ** 2 + (sb / b) ** 2) * (a / b)


I_LOG_SE = math.sqrt((12.0 / 106.0) ** 2 + (7.0 / 52.0) ** 2)
I_SE = I_LOG_SE * I_MEAN                      # SE on the ratio scale
R_SE = math.sqrt(21.9 ** 2 + 18.7 ** 2) / 200.0   # output ratio units
RED_SE = math.sqrt(5.4 ** 2 + 4.8 ** 2) / 200.0   # reduction units

I = I_MEAN * np.exp(rng.normal(0.0, I_LOG_SE, N))
R = R_MEAN + rng.normal(0.0, R_SE, N)
RED = RED_MEAN + rng.normal(0.0, RED_SE, N)
# Restrict inputs to their own 95% intervals.  Without this the beta draws
# have a heavy tail as I -> 1 (the exponent is then unbounded), which is
# itself a result, but not a useful sensitivity envelope.
I_LO, I_HI = (I_MEAN * math.exp(-1.96 * I_LOG_SE),
              I_MEAN * math.exp(1.96 * I_LOG_SE))
R_LO, R_HI = R_MEAN - 1.96 * R_SE, R_MEAN + 1.96 * R_SE
keep = (I > I_LO) & (I < I_HI) & (R > R_LO) & (R < R_HI)
I, R, RED = I[keep], R[keep], RED[keep]


def beta(phi):
    return np.log(1.0 + (R - 1.0) / phi) / np.log(I)


def q(a):
    return [float(np.percentile(a, 2.5)), float(np.percentile(a, 50)),
            float(np.percentile(a, 97.5))]


phi_min = 1.0 - (1.0 - RED) * R
res = {
    "inputs": {
        "current_ratio": I_MEAN, "current_ratio_SE": I_SE,
        "output_ratio": R_MEAN, "output_ratio_SE": R_SE,
        "drug_reduction": RED_MEAN, "drug_reduction_SE": RED_SE,
        "printed_pm_treated_as": "SEM; if SD, scale by 1/sqrt(n)",
    },
    "beta_by_phi": {str(p): q(beta(p)) for p in (0.3375, 0.543, 0.7, 1.0)},
    "phi_min": q(phi_min),
    "note": ("Phenomenological G(I)=1+phi(I^beta-1); current density is an "
             "expression-system measurement; the mouse sweat ratio is a "
             "different evidence class. The interval is a measurement-error "
             "sensitivity envelope, not a biological confidence interval."),
    "n_draws_kept": int(len(I)),
}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1)
print(json.dumps(res, indent=1))
