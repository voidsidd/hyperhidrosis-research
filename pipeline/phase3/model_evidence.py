# -*- coding: utf-8 -*-
"""Empirical Bayes factors for the two Iwase contrasts.

The question is narrow: given the reported group means and dispersions, how
much evidence do the data provide for "the patient response differs from the
control response" against "the responses are equal"?  The test is a two-sample
t test on the percent increments; the Bayes factor is the JZS (Cauchy prior on
the standardised effect) default-test Bayes factor of Rouder et al. (2009).

This is an evidence metric for the direction of the contrasts. It is not a
test of the full two-drive model and it inherits the small n and the unknown
SD/SEM convention; both readings are reported.
"""
import json
import math
import os

import numpy as np
from scipy import integrate

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "model_evidence_results.json")

# Iwase 1997 group means and printed +/- (n = 5 per group)
DATA = {
    "thermal": {"mp": 290.0, "sp": 78.5, "mc": 78.3, "sc": 25.4, "n": 5},
    "mental": {"mp": 1003.3, "sp": 457.4, "mc": 142.2, "sc": 58.4, "n": 5},
}


def jzs_bf10(t, n1, n2, r=0.707):
    """Two-sample JZS Bayes factor, Rouder et al. (2009), Eq. 1."""
    nu = n1 + n2 - 2
    neff = n1 * n2 / (n1 + n2)
    prior = lambda g: ((r * r / 2.0) ** 0.5 / math.gamma(0.5)
                       * g ** -1.5 * np.exp(-r * r / (2.0 * g)))
    num = lambda g: ((1 + neff * g) ** -0.5
                     * (1 + t * t / ((1 + neff * g) * nu)) ** (-(nu + 1) / 2.0)
                     * prior(g))
    den = (1 + t * t / nu) ** (-(nu + 1) / 2.0)
    val, _ = integrate.quad(num, 1e-8, 50, limit=200)
    return val / den


def bf_for(d, reading, r=0.707):
    """reading = 'SD' means printed +/- is SD; 'SEM' means it is SEM."""
    n = d["n"]
    if reading == "SD":
        sp, sc = d["sp"], d["sc"]
    else:
        sp, sc = d["sp"] * math.sqrt(n), d["sc"] * math.sqrt(n)
    diff = d["mp"] - d["mc"]
    pooled = math.sqrt(((n - 1) * sp * sp + (n - 1) * sc * sc) / (2 * n - 2))
    se = pooled * math.sqrt(2.0 / n)
    t = diff / se
    return {"diff": diff, "pooled_sd": pooled, "se": se, "t": t,
            "df": 2 * n - 2, "bf10": jzs_bf10(t, n, n, r),
            "bf01": 1.0 / jzs_bf10(t, n, n, r)}


def main():
    out = {"prior": "JZS Cauchy r=0.707 (default); r=1.0 sensitivity",
           "note": ("Approximate two-sample default-test Bayes factors for "
                    "the group contrast. Not a test of the full model."),
           "contrasts": {}}
    for name, d in DATA.items():
        out["contrasts"][name] = {}
        for reading in ("SD", "SEM"):
            out["contrasts"][name][reading] = bf_for(d, reading)
            out["contrasts"][name][reading]["bf10_r1"] = bf_for(d, reading, 1.0)["bf10"]
    # Monotonicity / sanity checks against known JZS behaviour.
    checks = {
        "t0_n40": jzs_bf10(0.0, 20, 20),
        "t2.5_n40": jzs_bf10(2.5, 20, 20),
        "t4_n10": jzs_bf10(4.0, 5, 5),
        "t6_n10": jzs_bf10(6.0, 5, 5),
    }
    out["sanity_checks"] = checks
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
