# -*- coding: utf-8 -*-
"""Recompute the predicted-effect table for the formal spine, cleanly."""
import math

CUR = 106.0 / 52.0
OUT = 1.496


def beta_of(phi):
    return math.log(1 + (OUT - 1) / phi) / math.log(CUR)


def reduction(phi, block):
    b = beta_of(phi)
    g = 1 + phi * ((CUR * (1 - block)) ** b - 1)
    return 1 - g / OUT


print("phi     beta    90%block  70%block  50%block")
for phi in (0.3375, 0.543, 0.6, 0.7, 0.8, 0.9, 1.0):
    print("%.4f  %.4f  %7.2f%%  %7.2f%%  %7.2f%%" % (
        phi, beta_of(phi),
        100 * reduction(phi, 0.9),
        100 * reduction(phi, 0.7),
        100 * reduction(phi, 0.5)))
