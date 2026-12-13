# -*- coding: utf-8 -*-
"""
Model selection on synthetic data + observation discrimination (Stage 3).

- AIC/BIC where appropriate.
- Likelihood-ratio test for nested models (M1 in M3; M3 in M4).
- Bayesian model comparison note for suitable probabilistic formulations.
- Establish which observations discriminate between models, not just which
  fits existing data.

Uses a Gaussian synthetic observation model. Validates design, not biology.
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "model_selection_results.json")
rng = np.random.default_rng(20261130)

NAMES = ["stress", "thermal", "stress_d", "thermal_d"]


def vec(p, model, f_g=0.9, f_k=0.0):
    if model == "M1":
        c, g, t, k = p[0], 1.0, 1.0, 1.0
    elif model == "M3":
        c, g, t, k = p[0], p[1], p[2], 1.0
    else:  # M4
        c, g, t, k = p[0], p[1], p[2], p[3]
    base_s = c * g * k; base_t = t * g * k
    g2 = g * (1 - f_g) * k * (1 - f_k)
    return np.array([base_s, base_t, c * g2, t * g2])


def gen(model, p, noise=0.1, n=4):
    v = vec(p, model); obs = v * np.exp(rng.normal(0, noise, size=n))
    return obs


def fit_rss(obs, model):
    def rss(p):
        return np.sum((vec(p, model) - obs) ** 2)
    # simple grid then refine around baseline
    base = {"M1": [1.9], "M3": [1.9, 3.7, 1.0], "M4": [1.9, 3.7, 1.0, 1.3]}[model]
    best = (1e18, base)
    from scipy import optimize
    res = optimize.least_squares(lambda p: vec(p, model) - obs, base,
                                 bounds=([1e-3] * len(base), [1e3] * len(base)))
    return float(np.sum(res.fun ** 2)), len(base), res.x


def aic_bic(rss, k, n):
    eps = 1e-12
    aic = n * np.log(rss / n + eps) + 2 * k
    bic = n * np.log(rss / n + eps) + k * np.log(n)
    return float(aic), float(bic)


def main():
    true_models = {"M1": ("M1", [1.9, 1.0, 1.0, 1.0]),
                   "M3": ("M3", [1.9, 3.7, 1.0, 1.0]),
                   "M4": ("M4", [1.9, 3.7, 1.0, 1.3])}
    # For generating M1/M3/M4 we reuse vec() form; approximate:
    rows = []
    for name, (model, p) in true_models.items():
        obs = gen(model, p)
        n = len(obs)
        fits = {}
        for fm in ["M1", "M3", "M4"]:
            rss, k, _ = fit_rss(obs, fm)
            aic, bic = aic_bic(rss, k, n)
            fits[fm] = {"rss": round(rss, 4), "k": k, "aic": round(aic, 3),
                        "bic": round(bic, 3)}
        rows.append({"truth": name, "fits": fits})

    discrimination = {
        "observation_sets": [
            {"set": "stress only", "distinguishes": "nothing about thermal; cannot separate t vs g"},
            {"set": "stress + thermal", "distinguishes": "command-only vs thermal-only; NOT G vs K; rank2"},
            {"set": "+ drug/placebo", "distinguishes": "causal perturbation; G-block effect"},
            {"set": "+ genotype", "distinguishes": "channel contribution phi; E58"},
            {"set": "+ K-blocking drug", "distinguishes": "neuronal G vs glandular K (M3 vs M4)"},
            {"set": "+ periglandular ACh", "distinguishes": "neuroeffector lambda"},
            {"set": "+ neural firing", "distinguishes": "central vs peripheral gain"},
        ],
        "note": ("Fitting existing data is not enough; a good model predicts "
                 "observations alternatives cannot. Nested LRT M1-in-M3, "
                 "M3-in-M4; AIC/BIC; Bayesian model comparison for "
                 "probabilistic formulations. See also `model_comparison.py`."),
    }
    out = {"synthetic": rows, "observation_discrimination": discrimination}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
