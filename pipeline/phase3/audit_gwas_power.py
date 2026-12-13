# -*- coding: utf-8 -*-
"""Audit GWAS power: same N, alpha; single-variant vs common tag vs burden."""
import math
from scipy import stats

N_CASE = 3836
N_CTRL = 622870 - N_CASE
ALPHA = 5e-8
Z = stats.norm.ppf(1 - ALPHA / 2)
Q = 82 / 1304
OR = 1.5


def power_genotype(p_ctrl, or_value, n_case=N_CASE, n_ctrl=N_CTRL, alpha=ALPHA):
    """Single binary marker, log-OR score test, natural-genotype-scale."""
    beta = math.log(or_value)
    p_case = p_ctrl * or_value / (1 - p_ctrl + p_ctrl * or_value)
    var = 1 / (n_case * p_case * (1 - p_case)) + 1 / (n_ctrl * p_ctrl * (1 - p_ctrl))
    lam = beta**2 / var
    z = stats.norm.ppf(1 - alpha / 2)
    return float(stats.norm.cdf(math.sqrt(lam) - z)), lam


def power_tag(or_causal, r2, p_causal, p_tag, n_case=N_CASE, n_ctrl=N_CTRL, alpha=ALPHA):
    """Approx tag-SNP power: log-OR_tag = beta_causal * sqrt(r2 * var_causal/var_tag)."""
    beta_causal = math.log(or_causal)
    var_causal = 2 * p_causal * (1 - p_causal)  # diploid rough
    var_tag = 2 * p_tag * (1 - p_tag)
    beta_tag = beta_causal * math.sqrt(r2 * var_causal / var_tag)
    or_tag = math.exp(beta_tag)
    p_case = p_tag * or_tag / (1 - p_tag + p_tag * or_tag)
    var = 1 / (n_case * p_case * (1 - p_case)) + 1 / (n_ctrl * p_tag * (1 - p_tag))
    lam = beta_tag**2 / var
    z = stats.norm.ppf(1 - alpha / 2)
    return float(stats.norm.cdf(math.sqrt(lam) - z)), lam, or_tag


print("N", N_CASE, N_CTRL, "alpha", ALPHA, "q", Q, "OR", OR)
pw, lam = power_genotype(Q, OR)
print("single causal variant at q_rare, OR=1.5: power=%.4f lam=%.2f" % (pw, lam))
pw, lam, or_tag = power_tag(OR, 1.0, Q, Q)
print("perfect tag r2=1, p_tag=p_causal=q: power=%.4f lam=%.2f OR_tag=%.3f" % (pw, lam, or_tag))
pw, lam, or_tag = power_tag(OR, 1.0, Q, 0.20)
print("common p=.2 tag r2=1 (NOT feasible r2=1 if p_tag!=p_causal): power=%.4f lam=%.2f OR_tag=%.3f" % (pw, lam, or_tag))
for r2 in (0.1, 0.256, 0.5, 1.0):
    pw, lam, or_tag = power_tag(OR, r2, Q, 0.20)
    print("common p=.2 p_causal=q r2=%.3f: power=%.4f lam=%.2f OR_tag=%.3f" % (r2, pw, lam, or_tag))
print("r2=1 requires compatible allele frequencies in practice; r2<=some bound if p_tag!=p_causal")
# Maximum feasible r^2 given allele frequencies: p(1-q)/(q(1-p)) for p<=q.
p_single = 1 - math.sqrt(1 - Q)
p_each = 1 - math.sqrt(1 - Q / 6)
for label, p in (("single-allele interpretation", p_single), ("per-allele (6 variants)", p_each)):
    print("max feasible r2 (%s, causal allele freq %.4f vs tag 0.20): %.3f" % (
        label, p, p * 0.8 / (0.2 * (1 - p))))
