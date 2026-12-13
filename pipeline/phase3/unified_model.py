# -*- coding: utf-8 -*-
"""
Unified neural–glandular model (M5) for primary hyperhidrosis.

Stage 1 of the reviewer's computational programme. The model separates:

  Central drive --> sympathetic activity --> neuroeffector transmission
                --> glandular secretion

with SEPARATE emotional and thermal inputs, and allows neuronal and
glandular abnormalities to COEXIST. It does not force every patient or
genetic subtype into one mechanism.

Equations (stimulus-evoked increments; resting output cancels only if
unchanged):

  emotional central excess      c
  thermal drive                 t
  central gain                  g_c
  peripheral neural gain        g_p
  neuroeffector gain            lambda
  gland capacity                K
  gland sensitivity             kappa

  shared neural gain   G_n = g_c * g_p
  shared sweat gain    G_s = G_n * lambda * kappa
  stress ratio         R_s = c * G_s
  thermal ratio        R_t = t * G_s

Reduction cases:
  M1 command-only:      G_n=1, G_s=1, K=1, only c>1, t=1
  M2 thermal-only:      G_s=1, c=1, only t>1
  M3 shared gain:       K=1, kappa=1, lambda=1, G_n>1
  M4 combined neur+gland: G_n>1 AND (K !=1 or kappa!=1 or lambda!=1)
  M5 unified = M4 with separate central/peripheral factors + neuroeffector

Drug (NaV1.8, peripheral): I -> r*I in carriers; reduces peripheral gain
  g_p -> g_p * (1 + phi*(I**beta - 1)) -> g_p * (1 + phi*((rI)**beta - 1))
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "unified_model_results.json")

PARAMS = dict(
    c=1.9, t=1.0, g_c=1.0, g_p=3.7, lam=1.0, K=1.0, kappa=1.0,
    # NaV1.8 peripheral submodel (carrier)
    phi=0.5, beta=0.8, I_c=2.038, r_block=0.1,
)


def sweat_gain(p, carrier=False, drug=False):
    g_p = p["g_p"]
    if carrier:
        I = p["I_c"] * (p["r_block"] if drug else 1.0)
        g_p = p["g_p"] * (1.0 + p["phi"] * (I ** p["beta"] - 1.0)) / \
              (1.0 + p["phi"] * (p["I_c"] ** p["beta"] - 1.0))
    g_s = p["g_c"] * g_p * p["lam"] * p["kappa"] * p["K"]
    return g_s


def observe(p, carrier=False, drug=False):
    g = sweat_gain(p, carrier, drug)
    return {"stress": p["c"] * g, "thermal": p["t"] * g}


def reduction_cases():
    base = dict(PARAMS)
    cases = {}
    m1 = dict(base, g_p=1, lam=1, K=1, kappa=1, t=1); m1["g_p"] = 1
    m1p = dict(m1, c=1.9, g_p=1, lam=1, K=1, kappa=1)
    m1n = dict(m1p, c=1.9, g_p=1, lam=1, K=1, kappa=1, t=1)
    cases["M1_command_only"] = {"pred": observe(m1n, False, False),
                                "abnormality": "c only"}
    m2 = dict(base, c=1, g_p=1, lam=1, K=1, kappa=1, t=3.7)
    cases["M2_thermal_only"] = {"pred": observe(m2, False, False),
                                "abnormality": "t only"}
    m3 = dict(base, K=1, kappa=1, lam=1)
    cases["M3_shared_gain"] = {"pred": observe(m3, False, False),
                               "abnormality": "G_n shared"}
    m4 = dict(base, g_p=3.7, K=1.3, kappa=1.2, lam=1.1)
    cases["M4_combined_neuronal_glandular"] = {"pred": observe(m4, False, False),
                                               "abnormality": "G_n + K/kappa/lambda"}
    cases["M5_unified"] = {"pred": observe(base, carrier=True, drug=False),
                           "abnormality": "central+peripheral+neuroeffector+gland coexisting"}
    return cases


def main():
    cases = reduction_cases()
    out = {
        "model": "M5 unified neural-glandular; reduces to M1-M4 in special cases",
        "parameters": PARAMS,
        "reduction_cases": {k: {"pred": {kk: round(vv, 4) for kk, vv in v["pred"].items()},
                                "abnormality": v["abnormality"]}
                            for k, v in cases.items()},
        "note": ("G_s = g_c*g_p*lambda*kappa*K. R_s=c*G_s, R_t=t*G_s. "
                 "SSNA measures part of G_n, not G_s; sweat ratios require "
                 "independent sweat measurement. NaV1.8 peripheral gain uses "
                 "the conditional G(I); carrier vs non-carrier separates "
                 "channel contribution only under model conditions."),
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
