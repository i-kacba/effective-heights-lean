#!/usr/bin/env python3
"""Numerical test (not a proof) of the real-place pairing bound of PART3 section 4.

    nice -n 19 python3 -I part3_real.py > part3_real.out

For a row pair (i,j) with abscissae X = (m + i a)/b > 1 and real ordinates of either
sign, the archimedean main term of 2<P_i,P_j> is
    A = 1/2 (d(P_i+P_j) - d(P_i-P_j)),  d(P) = 1/2 log max(1, |X(P)|),
and PART3 claims |A| <= 1/2 log((m-b)/a) + log 4 (columns: exchange a, b).
X(P_i +- P_j) = (B -+ C)/delta^2, delta = X_i - X_j, B = (X_i+X_j)(X_i X_j - 1), C = 2 Y_i Y_j.
"""
import random
from math import log, sqrt

random.seed(20261203)
worst = -1e9
count = 0
for _ in range(200000):
    # a > b > 0, m > a + b; sample widely in log scale, including near-degenerate
    b = 10 ** random.uniform(0, 6)
    a = b * (1 + 10 ** random.uniform(-6, 3))
    m = (a + b) * (1 + 10 ** random.uniform(-8, 3))
    for axis in ("row", "col"):
        S, D = (a, b) if axis == "row" else (b, a)   # transverse step S, parallel step D
        X = {i: (m + i * S) / D for i in (-1, 0, 1)}
        bound = 0.5 * log((m - D) / S) + log(4)
        for i, j in ((-1, 0), (-1, 1), (0, 1)):
            xi, xj = X[i], X[j]
            yi, yj = sqrt(xi ** 3 - xi), sqrt(xj ** 3 - xj)
            delta = xi - xj
            Bv = (xi + xj) * (xi * xj - 1)
            for sgn in (1, -1):
                C = 2 * yi * yj * sgn
                xp, xm = (Bv - C) / delta ** 2, (Bv + C) / delta ** 2
                A = 0.5 * (0.5 * log(max(1, abs(xp))) - 0.5 * log(max(1, abs(xm))))
                worst = max(worst, abs(A) - bound)
                count += 1
print("pairs tested:", count, " max(|A| - bound) =", worst, " (claim: <= 0)")
