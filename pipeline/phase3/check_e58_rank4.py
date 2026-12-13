# -*- coding: utf-8 -*-
"""Rank of E58 design for (c,g,phi,beta) with t=1 known."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e58_identifiability as e  # noqa

keys = ["c", "g", "phi", "beta"]


def vec(q):
    p = dict(e.TRUE)
    p.update(q)
    p["t"] = 1.0
    return e.design_vector(p)


base_q = {k: e.TRUE[k] for k in keys}
J = np.zeros((8, len(keys)))
for j, k in enumerate(keys):
    pp = dict(base_q); pm = dict(base_q)
    pp[k] += 1e-5; pm[k] -= 1e-5
    J[:, j] = (vec(pp) - vec(pm)) / 2e-5
print("rank for c,g,phi,beta with t=1 known:", np.linalg.matrix_rank(J, tol=1e-5))
print("svals", np.linalg.svd(J, compute_uv=False))
