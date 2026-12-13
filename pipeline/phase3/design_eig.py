# -*- coding: utf-8 -*-
"""
Expected-information-gain comparison of the candidate E58 designs.

Question
--------
The manuscript's full design is 2x2x2 (stress/thermal x drug/placebo x
carrier/non-carrier). The genotype arm is expensive because carriers are rare.
Does it add enough information to justify itself, and how does that depend on
the number of carriers enrolled?

Method
------
Linear-Gaussian (Laplace) approximation. Parameters are
theta = (c, g_out, phi, beta) with t = 1, block fraction r known and I_c known,
as in the rank-4 result. We compute the Fisher information of each design at a
reference point and the expected information gain over the prior:

    EIG = 0.5 * log det(I + Sigma_prior^{1/2} J' Sigma_noise^{-1} J Sigma_prior^{1/2})

in nats, where J is the Jacobian of log-observables w.r.t. log-parameters. The
same approximation gives the posterior SD of each parameter,
    Sigma_post = (Sigma_prior^{-1} + J' Sigma_noise^{-1} J)^{-1}.

Priors and noise are stated assumptions, and the result is reported with a
prior-sensitivity variant. This is a design calculation on a synthetic
observation model, not evidence about human PPH.
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "design_eig_results.json")

I_C = 2.038          # p.R14L-like current ratio, known for the design
R_BLOCK = 0.10       # drug leaves 10% of current, measured independently
REF = dict(c=1.9, g=3.7, phi=0.5, beta=0.8)
KEYS = ["c", "g", "phi", "beta"]

# log-scale prior SDs (assumptions)
PRIOR = dict(c=0.30, g=0.30, phi=0.50, beta=0.40)
PRIOR_NARROW = dict(c=0.15, g=0.15, phi=0.25, beta=0.20)
NOISE_LOG = 0.12    # multiplicative log-normal SD per observation


def output(p, carrier, drug):
    """Stress and thermal outputs for one cell."""
    I = I_C if carrier else 1.0
    if drug:
        I *= R_BLOCK
    factor = 1.0 + p["phi"] * (I ** p["beta"] - 1.0) if carrier else 1.0
    G = p["g"] * factor
    return np.array([p["c"] * G, G])   # stress, thermal (t = 1)


def design_obs(design, n_carrier=30, n_nonc=30, n_cells=30):
    """Rows of (cell, replicate count) for a named design."""
    rows = []
    if design == "observational":
        rows.append((dict(carrier=True, drug=False), n_cells))
    elif design == "lean_2x2":
        for drug in (False, True):
            rows.append((dict(carrier=True, drug=drug), n_cells))
    elif design == "full_2x2x2":
        for carrier, n in ((True, n_carrier), (False, n_nonc)):
            for drug in (False, True):
                rows.append((dict(carrier=carrier, drug=drug), n))
    else:
        raise ValueError(design)
    return rows


def log_obs(p, cell):
    return np.log(output(p, cell["carrier"], cell["drug"]))


def jacobian(design, n_carrier=30, n_nonc=30, n_cells=30):
    rows = design_obs(design, n_carrier, n_nonc, n_cells)
    base = [log_obs(REF, cell) for cell, _ in rows]
    J = np.zeros((2 * len(rows), len(KEYS)))
    eps = 1e-6
    for j, k in enumerate(KEYS):
        pp = dict(REF); pp[k] = REF[k] * np.exp(eps)
        pm = dict(REF); pm[k] = REF[k] * np.exp(-eps)
        for i, (cell, _) in enumerate(rows):
            J[2 * i:2 * i + 2, j] = (log_obs(pp, cell) - log_obs(pm, cell)) / (2 * eps)
    reps = np.repeat([n for _, n in rows], 2)
    return J, reps


def analyse(design, prior, n_carrier=30, n_nonc=30, n_cells=30):
    J, reps = jacobian(design, n_carrier, n_nonc, n_cells)
    Sig_noise = np.diag(NOISE_LOG ** 2 / reps)
    prec_prior = np.diag([1.0 / prior[k] ** 2 for k in KEYS])
    H = J.T @ np.linalg.solve(Sig_noise, J)          # data information
    M = prec_prior + H
    Sigma_post = np.linalg.inv(M)
    sign, logdet = np.linalg.slogdet(np.eye(len(KEYS)) + H @ np.diag([prior[k] ** 2 for k in KEYS]))
    eig = 0.5 * logdet
    return {
        "design": design,
        "n_carriers": n_carrier if design == "full_2x2x2" else n_cells,
        "eig_nats": float(eig),
        "posterior_sd": {k: float(np.sqrt(Sigma_post[i, i])) for i, k in enumerate(KEYS)},
        "rank": int(np.linalg.matrix_rank(J, tol=1e-6)),
    }


out = {
    "reference": REF, "I_c": I_C, "R_block_measured": R_BLOCK,
    "noise_log_sd": NOISE_LOG,
    "prior_log_sd": PRIOR,
    "prior_note": "broad log-normal priors; narrow variant doubles precision",
    "designs": {},
    "genotype_increment": {},
    "prior_sensitivity": {},
    "note": ("Laplace / D-optimality approximation of expected information gain. "
             "nats: 1 nat = 1.44 bits. The observational design cannot separate "
             "phi or beta (rank 2). The lean 2x2 design is rank 3. The genotype "
             "arm supplies the 4th rank but its incremental EIG depends on the "
             "number of carriers. Design calculation on a synthetic model, not "
             "human evidence."),
}

for name in ("observational", "lean_2x2", "full_2x2x2"):
    out["designs"][name] = analyse(name, PRIOR)

for nc in (6, 12, 20, 30):
    full = analyse("full_2x2x2", PRIOR, n_carrier=nc)
    out["genotype_increment"]["n_carriers_%d" % nc] = {
        "eig_full": full["eig_nats"],
        "eig_lean": out["designs"]["lean_2x2"]["eig_nats"],
        "delta_eig": full["eig_nats"] - out["designs"]["lean_2x2"]["eig_nats"],
        "posterior_sd": full["posterior_sd"],
    }

for name in ("lean_2x2", "full_2x2x2"):
    out["prior_sensitivity"][name] = {
        "narrow_prior": analyse(name, PRIOR_NARROW),
        "broad_prior": out["designs"][name],
    }

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
print(json.dumps({k: out[k] for k in ("designs", "genotype_increment")}, indent=1))
