# -*- coding: utf-8 -*-
"""Practical-identifiability numbers for the E58 design.

Structural rank (e58_identifiability.py) says the parameters are identified in
principle.  This script asks whether the planned measurements have enough
precision, using exact noncentral-t power:

  1. paired primary endpoint: required standardised effect at n = 18..36,
     with 0/10/20 % missing observations;
  2. within-subject correlation rho: the same n detects a different
     between-subject standardised effect because SD(diff) = sigma*sqrt(2(1-rho));
  3. genotype-stratum interaction: carrier vs non-carrier drug response;
  4. binary responder endpoint matching the palmar oxybutynin trial
     (52.8 % vs 24.3 %);
  5. a log-normal simulation check of the paired t-test.

These are design calculations under stated assumptions, not biological
validation and not a substitute for the full analysis plan.
"""
import json
import math
import os

import numpy as np
from scipy import optimize, stats

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "e58_power_results.json")
ALPHA = 0.05
POWER = 0.80


def power_paired(d, n, alpha=ALPHA):
    df = n - 1
    nc = d * math.sqrt(n)
    crit = stats.t.ppf(1 - alpha / 2, df)
    upper = stats.nct.sf(crit, df, nc)
    lower = stats.nct.cdf(-crit, df, nc)
    return float(np.nan_to_num(upper, nan=1.0) + np.nan_to_num(lower, nan=0.0))


def d80_paired(n, alpha=ALPHA):
    return float(optimize.brentq(lambda d: power_paired(d, n, alpha) - POWER,
                                0.01, 5.0))


def power_two_sample(d, n1, n2, alpha=ALPHA):
    df = n1 + n2 - 2
    nc = d / math.sqrt(1 / n1 + 1 / n2)
    crit = stats.t.ppf(1 - alpha / 2, df)
    upper = stats.nct.sf(crit, df, nc)
    lower = stats.nct.cdf(-crit, df, nc)
    return float(np.nan_to_num(upper, nan=1.0) + np.nan_to_num(lower, nan=0.0))


def d80_two_sample(n1, n2, alpha=ALPHA):
    return float(optimize.brentq(
        lambda d: power_two_sample(d, n1, n2, alpha) - POWER, 0.01, 5.0))


def n_binary(p1, p2, alpha=ALPHA):
    pbar = (p1 + p2) / 2
    za = stats.norm.ppf(1 - alpha / 2)
    zb = stats.norm.ppf(POWER)
    num = (za * math.sqrt(2 * pbar * (1 - pbar))
           + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return float(num / (p1 - p2) ** 2)


rng = np.random.default_rng(20261212)
res = {
    "paired_primary": {
        "note": "d = mean change / SD of change; exact noncentral t",
        "d80": {str(n): d80_paired(n) for n in (18, 24, 27, 30, 36)},
        "power_at_d_0.53": {str(n): power_paired(0.53, n)
                            for n in (18, 24, 27, 30, 36)},
        "missingness": {
            "0pct": d80_paired(30),
            "10pct_n_eff_27": d80_paired(27),
            "20pct_n_eff_24": d80_paired(24),
        },
    },
    "within_subject_correlation": {
        "note": ("if d_std is the between-subject standardised effect, "
                 "SD(diff)=sigma*sqrt(2(1-rho)); at n=30 the detectable "
                 "d_std is d80_paired(30)*sqrt(2(1-rho))"),
        "detectable_d_std_at_n30": {
            str(rho): d80_paired(30) * math.sqrt(2 * (1 - rho))
            for rho in (0.0, 0.3, 0.5, 0.7)
        },
    },
    "genotype_interaction": {
        "note": "two-sample comparison of drug response, 30 non-carriers",
        "d80_by_carrier_n": {str(nc): d80_two_sample(nc, 30)
                             for nc in (6, 12, 20, 30)},
        "power_at_d_0.7": {str(nc): power_two_sample(0.7, nc, 30)
                           for nc in (6, 12, 20, 30)},
    },
    "binary_responder_endpoint": {
        "p_oxybutynin": 0.528, "p_placebo": 0.243,
        "n_per_group_80pct": n_binary(0.528, 0.243),
        "note": "normal approximation; the continuous gravimetric endpoint is better powered",
    },
    "lognormal_check": {},
}

# log-normal paired simulation.  Calibrate the true log effect so that the
# RAW-scale standardised effect is d=0.53 (the protocol's quoted value), then
# compare the power of the raw-scale and log-scale paired t-tests.
n_sim, n = 6000, 30
sigma_log, rho_log = 0.50, 0.5
zb = rng.normal(0.0, 1.0, size=(n_sim, n))
zr = rho_log * zb + math.sqrt(1 - rho_log ** 2) * rng.normal(0.0, 1.0, size=(n_sim, n))
log_base = sigma_log * zb


def power_lognormal(delta, use_log):
    base = np.exp(log_base)
    resp = np.exp(sigma_log * zr + delta)
    a, b = (log_base, sigma_log * zr + delta) if use_log else (base, resp)
    return float(np.mean([stats.ttest_rel(a[i], b[i]).pvalue < ALPHA
                          for i in range(n_sim)]))


def raw_d(delta):
    base = np.exp(log_base)
    resp = np.exp(sigma_log * zr + delta)
    diff = resp - base
    return float(np.mean(diff) / np.std(diff, ddof=1))


delta_cal = float(optimize.brentq(lambda d: raw_d(d) - 0.53, 0.01, 2.0))
res["lognormal_check"] = {
    "note": ("multiplicative sigma_log=0.5, rho_log=0.5, n=30; log effect "
             "calibrated so the raw standardised effect is 0.53"),
    "calibrated_log_effect": delta_cal,
    "power_raw_t": power_lognormal(delta_cal, False),
    "power_log_t": power_lognormal(delta_cal, True),
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1)
print(json.dumps(res, indent=1))
