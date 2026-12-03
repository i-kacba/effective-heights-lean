#!/usr/bin/env python3
"""The profile of a board word satisfies the size model: exact check of Lemma 3.1 of squares/depth/PART4.md.

Board words: c = (c_-, c_0, c_+), all nonzero, coprime, even sum, not (1,2,1).  With W = sum c_i^2,
C_eps = c_0 + eps_- c_- + eps_+ c_+, z = #{C_eps = 0}, n = 2W - 2 - z, the profile is (times n, in units of L)

    H_i = 2 (c_j^2 + c_k^2) - z,   KD = 4 - z,   KS = n - 3 (2 - z),   k_eps = (C_eps^2 - 4)/2  (0 if C_eps = 0),
    sigma = 2,  r_ij = 0.

For every board word with entries up to --bound the script checks, in exact integer arithmetic
(a comparison X > Y sqrt3 is done as X^2 > 3 Y^2), every row of the model of squares/depth/phase_lp.py at
level 3, and prints for each row the least value of (slack times n), to be compared with the lower bounds
proved in Lemma 3.1:

    row                                   proved lower bound for n * slack
    K_S <= sigma/2                        3 (2 - z)
    K_S >= 0.23                           0.77 n - 3 (2 - z) > 0
    K_D <= h_i                            2 (c_j^2 + c_k^2) - 4  (zero exactly when |c_j| = |c_k| = 1)
    h_i >= (sigma - 2 K_S)/6              2 (c_j^2 + c_k^2) - 2 >= 2
    sum h_i >= 2 + K_D                    0 (identity)
    |2 G_ij| <= h_i + h_j                 3
    K_D <= (h_i + h_j)/(sqrt3 |c_k|)      0.8/(sqrt3 |c_k|)
    k_eps = 0 for |C_eps| <= 2            0 (identity)
    2 k_eps + K_D <= C^2 h_i              2 C^2
    2 k_eps + K_D <= |C| (h_i+h_j)/(sqrt3 |c_k|)     0.8 |C| / (sqrt3 |c_k|)
    Gram relation                         0 (identity)

It also checks the two lattice statements used by the semidefinite model, on all vectors of a box:
    n Q(v) >= 4 - z  for v not in Z c,     n Q(w) >= C_eps^2 - z  for w in the phase sublattice.

Standard library only:   python3 -B squares/depth/part4_profile.py --bound 40
"""
from argparse import ArgumentParser
from fractions import Fraction as Fr
from itertools import product
from math import gcd
import sys

PH = [(1, 1, 1), (-1, 1, 1), (1, 1, -1), (-1, 1, -1)]
PAIRS = [(0, 1), (0, 2), (1, 2)]


def gt_sqrt3(X, Y):
    """X > Y sqrt3 for rationals X, Y with Y > 0."""
    return X > 0 and X * X > 3 * Y * Y


def check(c, mins, box):
    W = sum(x * x for x in c)
    Cs = [sum(e * x for e, x in zip(eps, c)) for eps in PH]
    z = sum(1 for C in Cs if C == 0)
    n = 2 * W - 2 - z
    H = [2 * (W - x * x) - z for x in c]
    KD, KS = 4 - z, n - 3 * (2 - z)
    k = [Fr(C * C - 4, 2) if C else Fr(0) for C in Cs]
    ok = True

    def rec(name, val, bound, strict=True):
        nonlocal ok
        if val < bound or (strict and val <= 0):
            ok = False
            print("FAIL", c, name, val, bound)
        key = name
        if key not in mins or val < mins[key][0]:
            mins[key] = (val, c)

    rec("K_S <= sigma/2", n - KS, 3 * (2 - z))
    rec("K_S >= 0.23", Fr(KS) - Fr(23, 100) * n, 0)
    if sum(k) != KS:
        ok = False
        print("FAIL", c, "sum of phases")
    G2 = {}
    for (i, j) in PAIRS:
        G2[(i, j)] = G2[(j, i)] = -sum(eps[i] * eps[j] * ke for eps, ke in zip(PH, k))
    for i in range(3):
        j, kk = [t for t in range(3) if t != i]
        rest = c[j] ** 2 + c[kk] ** 2
        if 2 * H[i] * c[i] + G2[(i, j)] * c[j] + G2[(i, kk)] * c[kk] != 0:
            ok = False
            print("FAIL", c, "Gram relation")
        rec("K_D <= h_i", H[i] - KD, 2 * rest - 4, strict=False)
        rec("h_i >= (sigma - 2 K_S)/6", H[i] - (2 - z), 2)
        # K_D <= (h_j + h_k)/(sqrt3 |c_i|)  <=>  (H_j + H_k) - 0.8 > KD sqrt3 |c_i|  (with the proved margin)
        if not gt_sqrt3(Fr(H[j] + H[kk]) - Fr(4, 5), KD * abs(c[i])):
            ok = False
            print("FAIL", c, "Hermite row", i)
    if sum(H) != 2 * n + KD:
        ok = False
        print("FAIL", c, "sum h_i = 2 + K_D")
    for (i, j) in PAIRS:
        rec("|2 G_ij| <= h_i + h_j", H[i] + H[j] - abs(G2[(i, j)]), 3)
    for C, ke in zip(Cs, k):
        a = abs(C)
        if a <= 2:
            if ke != 0:
                ok = False
                print("FAIL", c, "empty phase")
            continue
        for i in range(3):
            j, kk = [t for t in range(3) if t != i]
            rec("2 k + K_D <= C^2 h_i", C * C * H[i] - 2 * ke - KD, 2 * C * C)
            # 2 k + K_D <= |C| (h_j + h_k)/(sqrt3 |c_i|), with margin 0.8 |C|
            if not gt_sqrt3(a * (Fr(H[j] + H[kk]) - Fr(4, 5)), (2 * ke + KD) * abs(c[i])):
                ok = False
                print("FAIL", c, "Hermite row with phase", C, i)
    if box:
        sig = [eps for eps, C in zip(PH, Cs) if C == 0]

        def nQ(v):
            dot = sum(a * b for a, b in zip(c, v))
            return 2 * (W * sum(a * a for a in v) - dot * dot) - sum(sum(a * b for a, b in zip(s, v)) ** 2 for s in sig)
        for v in product(range(-box, box + 1), repeat=3):
            q = nQ(v)
            if q == 0:
                continue
            if q < 4 - z:
                ok = False
                print("FAIL", c, "floor", v)
            for eps, C in zip(PH, Cs):
                # v in the phase sublattice: coordinates in the basis eps_i e_i have zero sum
                if C and sum(e * a for e, a in zip(eps, v)) == 0 and q < C * C - z:
                    ok = False
                    print("FAIL", c, "lattice form", v, C)
    return ok


def main():
    ap = ArgumentParser()
    ap.add_argument("--bound", type=int, default=40)
    ap.add_argument("--box", type=int, default=3)
    ap.add_argument("--boxbound", type=int, default=12)
    args = ap.parse_args()
    mins, count, bad, floor_words = {}, 0, 0, 0
    for c in product(range(1, args.bound + 1), repeat=3):
        if gcd(gcd(c[0], c[1]), c[2]) != 1 or sum(c) % 2 or c == (1, 2, 1):
            continue
        count += 1
        if not check(c, mins, args.box if max(c) <= args.boxbound else 0):
            bad += 1
    print(f"board words with entries up to {args.bound}: {count}; failures: {bad}")
    for name, (val, c) in mins.items():
        print(f"  least n*slack for [{name}]: {val} (= {float(val):.4f}) at {c}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
