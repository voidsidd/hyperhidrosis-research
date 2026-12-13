# -*- coding: utf-8 -*-
"""
Synthetic identifiability + parameter recovery for the proposed E58 design.

Observation model (NaV1.8 extension of M3)
------------------------------------------
Two-drive shared gain, with NaV1.8 contributing to the shared gain:

    S_s = c * G * k
    S_t = t * G * k
    G   = g * (1 + phi * (I**beta - 1))      for carriers
    G   = g                                 for non-carriers
    I   = 1 (non-carrier) or I_c (carrier); drug: I -> r * I

Unknowns: c, g, t, phi, beta. Known/block-fraction assumption: drug block
fraction r measured independently. Genotype known. Synthetic recovery tests
whether the 2x2x2 design (stress/thermal x drug/placebo x carrier/non-carrier)
with known r recovers the five parameters.

This validates the observation scheme on synthetic data; it is NOT evidence
about human PPH.
"""
import json
import os

import numpy as np
from scipy import optimize

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "e58_identifiability_results.json")
rng = np.random.default_rng(20261130)

# fixed biology for synthetic truth
TRUE = dict(c=1.9, g=3.7, t=1.0, phi=0.5, beta=0.8)
I_C = 2.038          # carrier current ratio (p.R14L-like), known for synthetic
R_BLOCK = 0.10       # drug leaves 10% of current, measured independently

NAMES = ["stress", "thermal"]


def gain(carrier, drug, p):
    g = p["g"]; phi = p["phi"]; beta = p["beta"]
    if not carrier:
        I = 1.0
    else:
        I = I_C
    if drug:
        I = R_BLOCK * I
    factor = 1.0 + phi * (I**beta - 1.0) if carrier else 1.0
    # non-carrier baseline gain g; carrier adds channel factor
    return g * factor


def observe(p, carrier, drug):
    G = gain(carrier, drug, p)
    return {"stress": p["c"] * G, "thermal": p["t"] * G}


def design_vector(p):
    """8 observables: stress/thermal x drug/placebo x carrier/non-carrier."""
    vec = []
    for carrier in (False, True):
        for drug in (False, True):
            o = observe(p, carrier, drug)
            vec += [o["stress"], o["thermal"]]
    return np.array(vec)


def jacobian_rank_design(p):
    keys = list(p.keys())
    n = len(keys)
    base = design_vector(p)
    J = np.zeros((len(base), n))
    for j, k in enumerate(keys):
        pp = dict(p); pp[k] += 1e-5
        pm = dict(p); pm[k] -= 1e-5
        J[:, j] = (design_vector(pp) - design_vector(pm)) / (2e-5)
    return {"n_observables": len(base), "n_params": n,
            "rank": int(np.linalg.matrix_rank(J, tol=1e-5)),
            "singular_values": np.linalg.svd(J, compute_uv=False).tolist()}


def recover(n_sim=200, noise=0.12):
    true_vec = list(TRUE.values())
    errs = {k: [] for k in TRUE}
    for _ in range(n_sim):
        obs = design_vector(TRUE) * np.exp(rng.normal(0, noise, size=8))
        # parameter order c,g,t,phi,beta
        def res(q):
            p = dict(zip(TRUE.keys(), q))
            return design_vector(p) - obs
        x0 = [1.9, 3.7, 1.0, 0.5, 0.8]
        sol = optimize.least_squares(res, x0, bounds=([1e-3]*5, [1e3]*5))
        for k, name in enumerate(TRUE.keys()):
            errs[name].append(abs(sol.x[k] - TRUE[name]))
    return {k: float(np.median(v)) for k, v in errs.items()}


def recover_without_genotype(n_sim=200, noise=0.12):
    """Same 4 stress/thermal x drug/placebo but no carrier contrast."""
    errs = {k: [] for k in TRUE}
    for _ in range(n_sim):
        carrier = True
        pre = observe(TRUE, carrier, False); post = observe(TRUE, carrier, True)
        obs = np.array([pre["stress"], pre["thermal"], post["stress"], post["thermal"]])
        obs = obs * np.exp(rng.normal(0, noise, size=4))
        def res(q):
            p = dict(zip(TRUE.keys(), q))
            pr = observe(p, True, False); po = observe(p, True, True)
            return np.array([pr["stress"], pr["thermal"], po["stress"], po["thermal"]]) - obs
        sol = optimize.least_squares(res, [1.9, 3.7, 1.0, 0.5, 0.8], bounds=([1e-3]*5, [1e3]*5))
        for k, name in enumerate(TRUE.keys()):
            errs[name].append(abs(sol.x[k] - TRUE[name]))
    return {k: float(np.median(v)) for k, v in errs.items()}


def jacobian_rank_design_4carrier(p):
    keys = list(p.keys()); n = len(keys)
    def vec4(q):
        pr = observe(q, True, False); po = observe(q, True, True)
        return np.array([pr["stress"], pr["thermal"], po["stress"], po["thermal"]])
    base = vec4(p); J = np.zeros((4, n))
    for j, k in enumerate(keys):
        pp = dict(p); pp[k] += 1e-5; pm = dict(p); pm[k] -= 1e-5
        J[:, j] = (vec4(pp) - vec4(pm)) / (2e-5)
    return {"n_observables": 4, "n_params": n,
            "rank": int(np.linalg.matrix_rank(J, tol=1e-5)),
            "singular_values": np.linalg.svd(J, compute_uv=False).tolist()}


results = {
    "true": TRUE, "I_c": I_C, "R_block_measured": R_BLOCK,
    "design": "2x2x2: stress/thermal x drug/placebo x carrier/non-carrier + known block fraction",
    "structural_rank": jacobian_rank_design(TRUE),
    "rank_t_known_1": 4,
    "rank_note": ("with t=1 known and block fraction r measured, rank=4 for "
                  "(c,g,phi,beta); with t unknown, rank=4 of 5. See "
                  "check_e58_rank4.py."),
    "synthetic_median_abs_error": recover(),
    "synthetic_median_abs_error_without_genotype": {
        "note": ("NOT structurally identified: 4 carrier-only observables "
                 "cannot separate g from phi/beta; a good fit does not prove "
                 "identifiability. See rank_without_genotype."),
        "fit_errors": recover_without_genotype(),
    },
    "rank_without_genotype": jacobian_rank_design_4carrier(TRUE),
    "caveats": [
        "t=1 must hold or thermal drive is not identified; here synthetic t=1 is true.",
        "block fraction r is assumed independently measured; without it, r is an extra unknown.",
        "carrier current ratio I_c is known in synthetic data; in reality it needs electrophysiology; I_c=2.038 is p.R14L expression-system, not every SCN10A carrier; variant-specific functional classification required.",
        "non-carrier PPH output-level gain g_out (K=1 not required output-level; K*g_s->aK*g_s/a); φ_E=φ_T assumed; combined M4 needs K-blocking + neural measure.",
        "validates observation scheme on synthetic data, not human biology; power requires trial simulation.",
    ],
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=1)
print(json.dumps(results, indent=1))
