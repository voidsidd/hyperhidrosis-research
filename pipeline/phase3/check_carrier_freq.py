# -*- coding: utf-8 -*-
"""Sensitivity of burden power to 6.29% vs printed-6.8% carrier frequency,
plus Wilson interval for 82/1304, plus SKAT-O conceptual check."""
import math
from scipy import stats

N_CASE = 3836
N_CTRL = 622870 - N_CASE
ALPHA = 5e-8
Z = stats.norm.ppf(1 - ALPHA / 2)


def power(p_ctrl, or_value):
    beta = math.log(or_value)
    p_case = p_ctrl * or_value / (1 - p_ctrl + p_ctrl * or_value)
    var = 1 / (N_CASE * p_case * (1 - p_case)) + 1 / (N_CTRL * p_ctrl * (1 - p_ctrl))
    lam = beta**2 / var
    return float(stats.norm.cdf(math.sqrt(lam) - Z)), lam


def wilson(k, n, z=1.96):
    p = k / n
    den = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / den
    half = (z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2))) / den
    return centre - half, centre + half


print("Wilson 95% CI for 82/1304:", wilson(82, 1304))
for q in (82 / 1304, 0.068, 0.063):
    for orv in (1.25, 1.5, 2.0):
        pw, lam = power(q, orv)
        print("q=%.4f OR=%.2f power=%.4f lam=%.2f" % (q, orv, pw, lam))
