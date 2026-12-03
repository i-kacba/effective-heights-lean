#!/usr/bin/env python3
"""Checks for PART5 §1-2 (symmetric differentials), written from the source formulas.

    nice -n 19 python3 part5_symmetric.py > part5_symmetric.out      (sympy for section C)

A. BTVA (arXiv:1912.08908v3) §7: complete intersection of n-2 quadrics in P^n, here n = 8:
   K^2 = (n-5)^2 2^(n-2), c2 = (n^2-7n+16) 2^(n-3);  (A.5) chi(S^m Omega);  (3.8) chi_1 of an A1 point;
   Theorem 1.4 (1.1): h0(S^m Omega_Y) >= chi + 256 chi_1 for m >= 3.  Restriction to a general
   hyperplane pullback H (H^2 = 64, K_Y = 3H): graded pieces K_H^j (x) O_H(-(m-j)H) of degree 320j - 64m.
   We list every m <= 120 for which the lower bound exceeds the restriction bound.
B. Branch data of S_N (N = 6, 8) and the contraction bound 66 * K_{S_N} . H_pl = 66 (b/2 - 3) D_N, and
   the root-degree bound obtained without the factor [Gamma:B] <= 256.
C. Kummer characters of the ordinates: the wedges omega_k ^ omega_l carry 1/(Y_k Y_l); for N = 6 and
   N = 8 the characters of Y_k Y_l are pairwise distinct (so the wedges are linearly independent over
   C(P^2)), and every Jacobian dX_k ^ dX_l is non-zero.
"""
from fractions import Fraction as Fr
from itertools import combinations, product


def section_a():
    n = 8
    K2 = (n - 5)**2 * 2**(n - 2)
    c2 = (n*n - 7*n + 16) * 2**(n - 3)
    print(f"A. K^2 = {K2}, c2 = {c2}, chi(O) = {(K2 + c2)//12}")

    def chi(m):
        return Fr(2*(K2 - c2)*m**3 - 6*c2*m*m - (K2 + 3*c2)*m + K2 + c2, 12)

    def chi1(m):
        if m % 3 == 0:
            return Fr(4, 27)*m**3 + Fr(4, 9)*m*m + Fr(1, 3)*m
        if m % 3 == 1:
            return Fr(4, 27)*m**3 + Fr(4, 9)*m*m + Fr(1, 3)*m + Fr(2, 27)
        return Fr(4, 27)*m**3 + Fr(4, 9)*m*m + Fr(1, 9)*m - Fr(5, 27)

    def restriction(m):
        return sum(max(0, 320*j - 64*m + 1) for j in range(m + 1))

    # cross-check of (A.5) against Hirzebruch-Riemann-Roch for S^2 (chi = 3 chi(O) + K^2 - 4 c2)
    assert chi(2) == 3*Fr(K2 + c2, 12) + K2 - 4*c2
    print(f"   BTVA's own figure: first m with a positive lower bound = "
          f"{next(m for m in range(3, 200) if chi(m) + 256*chi1(m) > 0)}, value at m=47: "
          f"{chi(47) + 256*chi1(47)}")
    good = [m for m in range(3, 121) if chi(m) + 256*chi1(m) > restriction(m)]
    m = 66
    lower = chi(m) + 256*chi1(m)
    print(f"   m=66: chi = {chi(m)}, 256*chi_1 = {256*chi1(m)}, lower bound {lower}, "
          f"restriction bound {restriction(m)}, surplus {lower - restriction(m)}")
    print(f"   orders m <= 120 with lower bound > restriction bound: {good}")


def section_b():
    print("B. contraction bounds")
    for N, steps, lines in ((6, 2, 11), (8, 4, 13)):
        D = 256 * 2**steps
        KH = Fr(lines, 2) - 3
        plane = 66 * KH * D
        print(f"   N={N}: D_N = {D}, K.H_pl = {KH * D}, plane degree <= {plane}, "
              f"root degree <= 128*plane = {128*plane}; directly from Gamma'.H_pl >= 2 deg Gamma: "
              f"root degree <= {plane/2}")


def section_c():
    import sympy as sp
    r, t, z = sp.symbols("r t z")
    cells = [(i, j) for i, j in product((-1, 0, 1), repeat=2)]
    idx = {c: k for k, c in enumerate(cells)}
    # generators of the Kummer group: L_ij/r for (i,j) != (0,0) (bits 0..8, bit of (0,0) unused)
    # and step/r for z, t, t+z, t-z (bits 9..12)
    marks = {}
    for i in (-1, 0, 1):
        marks[f"R{i}"] = ([(i, j) for j in (-1, 0, 1)], 9, (r + i*t)/z)
        marks[f"C{i}"] = ([(j, i) for j in (-1, 0, 1)], 10, (r + i*z)/t)
    marks["D"] = ([(-1, -1), (0, 0), (1, 1)], 11, r/(t + z))
    marks["A"] = ([(-1, 1), (0, 0), (1, -1)], 12, r/(t - z))

    def character(name):
        cs, step, _ = marks[name]
        v = 1 << step
        for c in cs:
            if c != (0, 0):
                v ^= 1 << idx[c]
        return v
    for N, names in ((6, [f"R{i}" for i in (-1, 0, 1)] + [f"C{i}" for i in (-1, 0, 1)]),
                     (8, [f"R{i}" for i in (-1, 0, 1)] + [f"C{i}" for i in (-1, 0, 1)] + ["D", "A"])):
        chars = [character(a) ^ character(b) for a, b in combinations(names, 2)]
        jac = []
        for a, b in combinations(names, 2):
            Xa, Xb = (marks[a][2].subs(z, 1), marks[b][2].subs(z, 1))
            jac.append(sp.simplify(sp.diff(Xa, r)*sp.diff(Xb, t) - sp.diff(Xa, t)*sp.diff(Xb, r)) != 0)
        print(f"C. N={N}: {len(chars)} wedges, distinct Kummer characters: {len(set(chars)) == len(chars)}, "
              f"all Jacobians non-zero: {all(jac)}")


if __name__ == "__main__":
    section_a()
    section_b()
    section_c()
