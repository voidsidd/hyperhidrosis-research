# -*- coding: utf-8 -*-
"""Exact tests for the SCN10A carrier enrichment, recomputed from counts."""
from scipy import stats

table = [[6, 32 - 6], [82, 1304 - 82]]
odds, p = stats.fisher_exact(table)
chi2, pchi, dof, exp = stats.chi2_contingency(table, correction=False)
print("table", table)
print("fisher OR %.3f p %.6f" % (odds, p))
print("chi2 %.3f p %.6f" % (chi2, pchi))
print("expected cases carriers %.2f" % exp[0][0])
print("risk cases %.4f controls %.4f" % (6 / 32, 82 / 1304))
