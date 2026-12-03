#!/usr/bin/env python3
"""Exact differential rank test for a six-mark plane curve.

Works over a characteristic-zero coefficient field. Radical factors cancel
from each Wronskian column, so the test uses only polynomial arithmetic.
"""

from itertools import combinations

from sage.all__sagemath_singular import matrix, prod


def chart_data(r, t):
    indices = (-1, 0, 1)
    cells = [[r+i*t+j for j in indices] for i in indices]
    rad = [prod(line) for line in cells] + [t*prod(line) for line in zip(*cells)]
    diffs = [(1,i) for i in indices] + [(t,-r-j) for j in indices]
    return rad, diffs


def columns(F, r, t, size, indices, reduce):
    rad, diffs = chart_data(r,t)
    F_r,F_t = F.derivative(r), F.derivative(t)

    def tangent(g):
        return reduce(F_t*g.derivative(r)-F_r*g.derivative(t))

    for i in indices:
        g = reduce(rad[i])
        a,b = diffs[i]
        dg = tangent(g)
        numerator = reduce(F_t*a-F_r*b)
        values = [numerator]
        for k in range(size-1):
            numerator = reduce(2*g*tangent(numerator)-(2*k+1)*dg*numerator)
            values.append(numerator)
        # Row k is scaled by 2^k, and column i by g_i^(size-1+1/2).
        yield [reduce(entry*g**(size-1-k)) for k,entry in enumerate(values)]


def deficient(F, size=5, indices=range(6)):
    r,t = F.parent().gens()
    reduce = lambda g: g.reduce([F])
    entries = list(columns(F, r, t, size, indices, reduce))
    for choice in combinations(entries, size):
        if reduce(matrix(F.parent(),choice).determinant()):
            return False
    return True
