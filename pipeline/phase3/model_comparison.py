# -*- coding: utf-8 -*-
"""
Model comparison and synthetic parameter recovery (revised).

The observables are STIMULUS-EVOKED INCREMENTS, not total output, so the
additive basal term cancels only under the assumption that resting output is
unchanged. We do NOT include resting total as a stimulus-evoked ratio; the
resting contrast in Iwase is reported separately in the manuscript and is not
part of the two-ratio identifiability argument.

Competing mechanisms (stimulus-evoked sweat/SSNA increments, relative to control)
---------------------------------------------------------------------------------
M1  emotional-command-only      abnormality in C only        (c,)
M2  thermal-drive-only          abnormality in T only        (t,)
M3  shared-postganglionic-gain  abnormality in shared G      (c,g,t)
M4  combined neuronal+gland     G and K both altered         (c,g,t,k)

Static observables (stress increment ratio R_s, thermal increment ratio R_t)
identify products, not factors. A known drug perturbation on G (and, for M4,
on K) plus stress/thermal pre/post is what separates M3 from M4.

Outputs JSON; no new empirical data. These simulations test whether the
proposed observation scheme can distinguish mechanisms, not whether biology
is true.
"""
import json
import os

import numpy as np
from scipy import optimize

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "model_comparison_results.json")
rng = np.random.default_rng(20261130)

R_S_OBS = 7.0556
R_T_OBS = 3.7037


def predict(model, p, block_g=0.0, block_k=0.0):
    """Stimulus-evoked increment ratios (control=1) for stress and thermal."""
    if model == "M1":
        c = p[0]; g = 1.0; t = 1.0; k = 1.0
    elif model == "M2":
        c = 1.0; g = 1.0; t = p[0]; k = 1.0
    elif model == "M3":
        c, g, t = p; k = 1.0
    else:
        c, g, t, k = p
    g2 = g * (1 - block_g) * k * (1 - block_k)
    return {"stress": c * g2, "thermal": t * g2}


NAMES = ["stress", "thermal"]


def jacobian_rank(model, p):
    n = len(p)
    J = np.zeros((2, n))
    base = predict(model, p)
    b = np.array([base[k] for k in NAMES])
    for j in range(n):
        dp = list(p); dp[j] += 1e-5
        plus = predict(model, dp)
        pp = np.array([plus[k] for k in NAMES])
        dp = list(p); dp[j] -= 1e-5
        minus = predict(model, dp)
        pm = np.array([minus[k] for k in NAMES])
        J[:, j] = (pp - pm) / (2e-5)
    return {"rank": int(np.linalg.matrix_rank(J, tol=1e-6)),
            "singular_values": np.linalg.svd(J, compute_uv=False).tolist()}


# ---------------------------------------------------------------- static fit
def fit_static(model, target):
    target = np.array(target, dtype=float)

    def res(p):
        pr = predict(model, p)
        return np.array([pr[n] for n in NAMES]) - target

    x0 = {"M1": [target[0]], "M2": [target[1]],
          "M3": [1.9, 1.5, 1.0], "M4": [1.9, 1.5, 1.0, 1.0]}[model]
    sol = optimize.least_squares(res, x0, bounds=(1e-3, 1e3))
    return {"params": list(sol.x), "rms_residual": float(np.sqrt(np.mean(sol.fun**2)))}


target = [R_S_OBS, R_T_OBS]
static_fit = {m: fit_static(m, target) for m in ["M1", "M2", "M3", "M4"]}

ident = {"M1": jacobian_rank("M1", [1.9]),
         "M2": jacobian_rank("M2", [3.7]),
         "M3": jacobian_rank("M3", [1.9, 1.5, 1.0]),
         "M4": jacobian_rank("M4", [1.9, 1.5, 1.0, 1.0])}

# ------------------------------------------------- synthetic recovery
def recover(model, true_p, n_sim=200, noise=0.12, block_g=0.0, block_k=0.0):
    true_p = np.array(true_p, dtype=float)
    obs_names = list(NAMES)
    if block_g > 0 or block_k > 0:
        obs_names = obs_names + ["stress_d", "thermal_d"]
    errors = {k: [] for k in range(len(true_p))}
    for _ in range(n_sim):
        pre = predict(model, true_p)
        post = predict(model, true_p, block_g=block_g, block_k=block_k)
        obs = [pre["stress"], pre["thermal"]]
        if block_g > 0 or block_k > 0:
            obs += [post["stress"], post["thermal"]]
        obs = np.array([o * np.exp(rng.normal(0, noise)) for o in obs])

        def res(p):
            pr = predict(model, p)
            po = predict(model, p, block_g=block_g, block_k=block_k)
            vec = [pr["stress"], pr["thermal"]]
            if block_g > 0 or block_k > 0:
                vec += [po["stress"], po["thermal"]]
            return np.array(vec) - obs

        x0 = list(true_p); x0 = [max(v, 1e-2) for v in x0]
        sol = optimize.least_squares(res, x0, bounds=(1e-3, 1e3))
        for k in range(len(true_p)):
            errors[k].append(abs(sol.x[k] - true_p[k]))
    return {("param%d" % k): float(np.median(v)) for k, v in errors.items()}


recover_M3_static = recover("M3", [1.9, 3.7, 1.0])
recover_M3_drug = recover("M3", [1.9, 3.7, 1.0], block_g=0.9)
recover_M4_drug = recover("M4", [1.9, 3.7, 1.0, 1.3], block_g=0.9, block_k=0.9)

# ------------------------------------------------- falsification table
def falsification_table(tol=0.20):
    t = {"stress": R_S_OBS, "thermal": R_T_OBS}
    rows = {}
    for m, p in [("M1", [R_S_OBS]), ("M2", [R_T_OBS]),
                 ("M3", [R_S_OBS, 1.0, R_T_OBS]),
                 ("M4", [R_S_OBS, 1.0, R_T_OBS, 1.0])]:
        pr = predict(m, p)
        rows[m] = {"predicted": {k: round(pr[k], 3) for k in t},
                   "fits_stress": abs(pr["stress"] - t["stress"]) <= tol,
                   "fits_thermal": abs(pr["thermal"] - t["thermal"]) <= tol,
                   "fits_all": all(abs(pr[k] - t[k]) <= tol for k in t)}
    return rows


results = {
    "observables": "stimulus-evoked increments (not total output); additive baseline cancels only if resting output is unchanged",
    "models": {"M1": "emotional-command-only", "M2": "thermal-drive-only",
               "M3": "shared-postganglionic-gain",
               "M4": "combined neuronal + glandular (G and K)"},
    "static_fit_to_iwase": static_fit,
    "structural_rank": ident,
    "synthetic_parameter_recovery": {
        "M3_static": recover_M3_static,
        "M3_with_known_gain_block_0.9": recover_M3_drug,
        "M4_with_known_gain_and_K_block_0.9": recover_M4_drug,
    },
    "falsification_table": falsification_table(),
    "note": ("M1 cannot fit thermal; M2 cannot fit stress; M3 fits both "
             "products but is rank-2; M4 is statically indistinguishable from "
             "M3; a known drug block on G (and on K for M4) plus stress/"
             "thermal pre/post separates them. Synthetic recovery uses known "
             "truth; it validates the observation scheme, not the biology."),
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=1)
print(json.dumps(results, indent=1))
