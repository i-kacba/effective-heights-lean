#!/usr/bin/env python3
"""Exact check of the scalar inequalities of squares/effective/PART3.md (referee's own code).

Units: everything is divided by L = log e;  t = (log 2)/L lies in (0, 1/18) because e > 2^18.

Inputs (all re-derived in REVIEW-PART3.md):
  off-diagonal bound   |G_ij| <= K_opp/2 + (1/4) log(6m/S) - (1/6) log 2
  step bound           log S, log D > (3/2) L + (149/100) log 2            (needs e > 2^18)
  height cap           h_i < L + (1/2) log 2
  trace                sum h_i > 2L + K_own
  diagonal             h_i >= K_own   and   h_i >= (log S - 2 K_opp)/6
  spectral test        a singular Gram matrix with diagonals x, y, z and |off-diagonal| <= b has
                       b (1/(x+b) + 1/(y+b) + 1/(z+b)) >= 1,   i.e.   x y z <= b^2 (x+y+z) + 2 b^3

Sections of this script:
  A. section 1, step 1: K_opp <= (23/100) L is impossible on a rank-two axis;
  B. section 1, two axes: with both depths > x L an opposite depth <= y L is impossible, for
     (x, y) = (.23, .30), (.30, .35), (.35, .40); then the coefficients are < 3;
  C. the vertex rule and the spectral test on random data (floating point; a sanity check, not a proof);
  D. all primitive profiles of sup-norm <= 2 and what excludes each;
  E. section 2: the constant 5.16 and the shifted test G_S >= (L/10) I;
  F. how much of the centre floor the two-axis argument needs (floating point, re-optimised constants);
  G. an exact version of the two-axis argument valid for every e >= 65, which is an elementary bound.

Run:  python3 -B reviews/squares-22/part3_check.py
"""

import random
from fractions import Fraction as F
from itertools import product
from math import comb, exp, gcd, log, sqrt


def poly_mul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_add(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def bernstein(p, hi):
    """Bernstein coefficients on [0, hi] of the polynomial with power coefficients p (lowest first)."""
    n = len(p) - 1
    scaled = [c * hi ** k for k, c in enumerate(p)]
    return [sum(F(comb(i, k), comb(n, k)) * scaled[k] for k in range(i + 1)) for i in range(n + 1)]


def reciprocal(b, diagonals):
    return sum(b / (h + b) for h in diagonals)


def main():
    ok = True
    # ------------------------------------------------------------------ A
    log2_6_upper = F(517, 200)
    assert log(6) / log(2) < log2_6_upper and 6 ** 200 < 2 ** 517
    e = 2 ** 18
    assert F(4) * (2 - F(1, e)) * (1 - F(1, e)) ** 2 > F(79, 10) and F(79, 10) ** 50 > 2 ** 149
    print("A. step bound: 4(2-1/e)(1-1/e)^2 > 79/10 > 2^(149/50) at e = 2^18 (the left side increases with e): True")
    slope_b = (log2_6_upper - F(149, 100)) / 4 - F(1, 6)        # from (1/4) log(6m/S) - (1/6) log 2
    b = [F(23, 200) + F(1, 8), slope_b]                         # K_opp/(2L) <= 23/200
    u = [(F(3, 2) - F(46, 100)) / 6, F(149, 600)]               # (log S - 2K_opp)/(6L)
    H = [F(1), F(1, 2)]
    v = poly_add([F(2)], [-c for c in poly_add(u, H)])          # 2 - u - H
    assert b == [F(6, 25), F(257, 2400)] and u == [F(13, 75), F(149, 600)]
    lhs = poly_mul(poly_mul(u, v), H)
    rhs = poly_mul(poly_mul(b, b), poly_add([F(1)], b))
    diff = poly_add(lhs, [-2 * c for c in rhs])                 # u v H - 2 b^2 (1 + b)
    bern = bernstein(diff, F(1, 18))
    printed = [F(62, 140625), F(281, 486000), F(1462933, 2799360000), F(415610647, 1612431360000)]
    print("   b(t) = 6/25 + (257/2400) t, u(t) = 13/75 + (149/600) t, H(t) = 1 + t/2: as printed")
    print("   Bernstein coefficients of u v H - 2 b^2 (1+b) on [0, 1/18]:", ", ".join(str(c) for c in bern))
    print("   equal to the four fractions printed in the report:", bern == printed, "; all positive:", all(c > 0 for c in bern))
    ok &= bern == printed and all(c > 0 for c in bern)
    for t in (F(0), F(1, 18)):                                   # vertex rule: affine conditions, check at both ends
        ut, Ht = u[0] + u[1] * t, H[0] + H[1] * t
        ok &= (2 - 2 * Ht < ut) and (2 - 2 * ut > Ht)
    print("   vertex-rule conditions on the whole interval:", ok, "; relative margin of (5) at t = 0:", float(diff[0] / lhs[0]))
    b2 = [F(1, 10) + F(1, 8), slope_b]
    u2 = [(F(3, 2) - F(2, 5)) / 6, F(149, 600)]
    v2 = poly_add([F(2)], [-c for c in poly_add(u2, H)])
    d2 = poly_add(poly_mul(poly_mul(u2, v2), H), [-2 * c for c in poly_mul(poly_mul(b2, b2), poly_add([F(1)], b2))])
    print("   the same with 1/5 in place of 23/100: all Bernstein coefficients positive:",
          all(c > 0 for c in bernstein(d2, F(1, 18))), "; relative margin at t = 0:", float(d2[0] / (u2[0] * v2[0])))

    # ------------------------------------------------------------------ B
    H0 = F(37, 36)
    assert F(1, 8) + slope_b / 18 < F(131, 1000)
    print("B. two axes (diagonals (x, 2 - 37/36, 37/36), b = 131/1000 + y/2):")
    for x, y in ((F(23, 100), F(3, 10)), (F(3, 10), F(7, 20)), (F(7, 20), F(2, 5)),
                 (F(1, 5), F(1, 4)), (F(1, 4), F(3, 10))):
        bb = F(131, 1000) + y / 2
        z = (x, 2 - H0, H0)
        assert 2 + x - 2 * H0 < x and 2 + x - 2 * x > H0          # vertex rule
        left = z[0] * z[1] * z[2]
        right = bb * bb * sum(z) + 2 * bb ** 3
        ok &= left > right and reciprocal(bb, z) < 1
        print(f"   (x, y) = ({float(x)}, {float(y)}): x y z = {float(left):.6f} > b^2 (x+y+z) + 2 b^3 = {float(right):.6f};"
              f" reciprocal sum = {float(reciprocal(bb, z)):.6f} < 1:", left > right)
    val = (H0 * F(5, 2)) ** 2 * F(4, 3)
    print("   coefficient bound: ((2/sqrt 3)(37/36)/(2/5))^2 =", float(val), "< 9:", val < 9)
    ok &= val < 9
    # rank one: P_i = n_i R with hhat(R) >= K > (2/5) L and hhat(P_i) < (37/36) L forces n_i^2 < 4
    print("   rank one: (37/36)/(2/5) =", float(H0 / F(2, 5)), "< 4, so all |n_i| = 1:", H0 / F(2, 5) < 4)
    ok &= H0 / F(2, 5) < 4

    # ------------------------------------------------------------------ C
    rng = random.Random(20261203)
    worst_vertex = 0.0
    worst_spectral = 10.0
    for _ in range(200000):
        # vertex rule: random admissible (u, H, T), random feasible diagonal, compare with the vertex
        uu = rng.uniform(0.05, 0.6)
        HH = rng.uniform(0.9, 1.2)
        TT = rng.uniform(max(HH + 2 * uu, 1.2), min(2 * HH + uu, 2.6)) if HH + 2 * uu < min(2 * HH + uu, 2.6) else None
        if TT and TT - 2 * HH < uu and TT - 2 * uu > HH:
            bb = rng.uniform(0.01, 0.5)
            h1 = rng.uniform(uu, HH)
            h2 = rng.uniform(uu, HH)
            h3 = max(TT - h1 - h2, uu) + rng.uniform(0, 0.2)
            if uu <= h3 <= HH and h1 + h2 + h3 >= TT:
                at_vertex = reciprocal(bb, (uu, TT - uu - HH, HH))
                worst_vertex = max(worst_vertex, reciprocal(bb, (h1, h2, h3)) / at_vertex)
        # spectral test: random positive semidefinite matrices of rank two
        vecs = [(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(3)]
        g = [[a[0] * c[0] + a[1] * c[1] for c in vecs] for a in vecs]
        bmax = max(abs(g[0][1]), abs(g[0][2]), abs(g[1][2]))
        worst_spectral = min(worst_spectral, reciprocal(bmax, (g[0][0], g[1][1], g[2][2])))
    hexagon = reciprocal(0.5, (1, 1, 1))
    print(f"C. vertex rule on random feasible diagonals: max of (reciprocal sum)/(value at the vertex) = {worst_vertex:.6f} (<= 1)")
    print(f"   spectral test on 200000 random Gram matrices of rank two: min of b sum 1/(h_i+b) = {worst_spectral:.6f} (>= 1);"
          f" hexagonal lattice: {hexagon:.6f}")
    ok &= worst_vertex <= 1 + 1e-12 and worst_spectral >= 1 - 1e-12

    # ------------------------------------------------------------------ D
    print("D. primitive profiles (|l_-|, |l_0|, |l_+|) of sup-norm <= 2, up to reversal of the axis:")
    seen = set()
    for q in product(range(3), repeat=3):
        if not any(q) or gcd(gcd(q[0], q[1]), q[2]) != 1:
            continue
        key = min(q, q[::-1])
        if key in seen:
            continue
        seen.add(key)
        odd = sum(c % 2 for c in q)
        if odd % 2:
            reason = "coefficient sum odd for every choice of signs: excluded at 2"
        elif sorted(q) == [0, 1, 1]:
            reason = "two marks equal up to sign: their abscissae differ"
        elif sorted(q) == [1, 1, 2]:
            reason = "group progression: excluded 3-adically"
        else:
            reason = "NOT EXCLUDED"
            ok = False
        print(f"   {key}: {reason}")
    print("   profiles listed:", len(seen))

    # ------------------------------------------------------------------ E
    print("E. section 2: (2/sqrt 3)(37/36)/(23/100) =", (2 / sqrt(3)) * (37 / 36) / 0.23, "< 5.16:",
          F(4, 3) * (H0 / F(23, 100)) ** 2 < F(516, 100) ** 2)
    ok &= F(4, 3) * (H0 / F(23, 100)) ** 2 < F(516, 100) ** 2
    u0, b0, shift = F(7, 30), F(4, 25), F(1, 10)
    assert F(1, 8) + F(1, 40) + slope_b / 18 < b0                # off-diagonal cap when K_D <= L/20
    assert (F(3, 2) - F(1, 10)) / 6 == u0                        # diagonal floor (log D - 2K_D)/6
    v0 = 2 - u0 - H0
    assert 2 - 2 * H0 < u0 and 2 - 2 * u0 > H0
    shifted = sum(b0 / (x - shift + b0) for x in (u0, v0, H0))
    print("   shifted test for G_S - (L/10) I when K_D <= L/20:", shifted, "=", float(shifted), "< 1:", shifted < 1,
          "; equals the printed 628458/703901:", shifted == F(628458, 703901))
    ok &= shifted < 1 and shifted == F(628458, 703901)

    # ------------------------------------------------------------------ F
    def closes(L):
        """Does the two-axis argument, with constants re-optimised for this L, reach coefficients < 3?"""
        t = log(2) / L
        ee = exp(L)
        lam = 1.5 + 0.5 * log(4 * (2 - 1 / ee) * (1 - 1 / ee) ** 2) / L       # log S / L >= lam
        cap = 1 + t / 2

        def off(y):
            return y / 2 + (log(6) / L + 2 - lam) / 4 - t / 6

        def test(diag, total, y):
            lo, hi = diag, cap
            if not (total - 2 * hi < lo and total - 2 * lo > hi):
                return False
            return reciprocal(off(y), (lo, total - lo - hi, hi)) < 1

        y, step = 0.0, 1e-4
        while test((lam - 2 * (y + step)) / 6, 2.0, y + step):               # step 1
            y += step
        x = y
        for _ in range(200):                                                  # iteration
            y = x
            while y < 0.75 and test(x, 2 + x, y + step):
                y += step
            if y <= x:
                break
            x = y
        return x > 0 and (2 / sqrt(3)) * cap / x < 3, x

    lo, hi = 1.0, 13.0
    assert closes(hi)[0]
    for _ in range(40):
        mid = (lo + hi) / 2
        if closes(mid)[0]:
            hi = mid
        else:
            lo = mid
    print(f"F. with re-optimised constants the two-axis argument closes for L > {hi:.2f}, i.e. e > {exp(hi):.0f};"
          f" at the floor L = 18 log 2 the iteration reaches K > {closes(18 * log(2))[1]:.3f} L (needed: > {(2 / sqrt(3)) * (1 + 1 / 36) / 3:.3f} L)")

    # ------------------------------------------------------------------ G
    # The same argument with constants valid for every e >= 65 (so t = (log 2)/L < 1/6), in exact arithmetic.
    # e >= 65 is elementary: a board needs four distinct offsets d with e^2 - d, e^2 + d squares, i.e. four
    # ways to write e^2 = X^2 + Y^2 with X > Y > 0, and the number of such ways is (prod (2 b_p + 1) - 1)/2
    # over the primes p = 1 mod 4 of e.  It is also checked directly here for e <= 64.
    from math import isqrt
    most = 0
    for ee in range(1, 65):
        count = sum(1 for Y in range(1, ee) for X in [isqrt(ee * ee - Y * Y)] if X > Y and X * X + Y * Y == ee * ee)
        most = max(most, count)
    count65 = sum(1 for Y in range(1, 65) for X in [isqrt(65 * 65 - Y * Y)] if X > Y and X * X + Y * Y == 65 * 65)
    print("G. offsets: at most", most, "for e <= 64 (four are needed);", count65, "for e = 65")
    ok &= most < 4
    tmax = F(1, 6)
    assert 2 ** 6 < 65                                             # t < 1/6 for e >= 65
    assert (F(4) * (2 - F(1, 65)) * (1 - F(1, 65)) ** 2) ** 50 > 2 ** 147   # step^2 > 2^(147/50) e^3 for e >= 65
    slope65 = (log2_6_upper - F(147, 100)) / 4 - F(1, 6)
    assert slope65 > 0
    base = F(1, 8) + slope65 * tmax                                # off-diagonal cap is y/2 + base
    cap65 = 1 + tmax / 2
    y1 = F(19, 100)                                                # step 1: K_opp <= y1 L is impossible
    u1 = (F(3, 2) - 2 * y1) / 6
    z1 = (u1, 2 - u1 - cap65, cap65)
    assert 2 - 2 * cap65 < u1 and 2 - 2 * u1 > cap65
    good = reciprocal(y1 / 2 + base, z1) < 1
    chain = [y1, F(23, 100), F(28, 100), F(33, 100), F(37, 100), F(40, 100), F(42, 100)]
    for x, y in zip(chain, chain[1:]):
        z = (x, 2 - cap65, cap65)
        assert 2 + x - 2 * cap65 < x and 2 - x > cap65
        good &= reciprocal(y / 2 + base, z) < 1
    final = F(4, 3) * (cap65 / chain[-1]) ** 2 < 9                 # (2/sqrt 3) cap / K < 3
    print("   for every e >= 65: off-diagonal cap y/2 +", base, ", height cap", cap65,
          "; step 1 at", y1, "and the chain", " -> ".join(str(c) for c in chain), "close:", good,
          "; coefficients < 3:", final)
    ok &= good and final
    print("ALL CHECKS PASSED" if ok else "FAILURE")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
