#!/usr/bin/env python3
"""Referee checks for squares/exceptional/PART4.md sections 1-3 (standard library only).

    nice -n 19 python3 -I part4_checks.py ../../squares/exceptional/weighted_boundary.out > part4_checks.out

Independent of the author's code except that the per-orbit weighted certificates are read
from the author's output and then verified here from the definitions.
  A. coefficient menu: the 15 small classes, the threshold b_n >= 552, the constant 0.347;
  B. direction errors eps(a) = sup over the rounding cell of |a|^2 - (a.u)^2, recomputed;
  C. every weighted certificate: constraints, divisor bookkeeping, constant C, height factor H,
     sieve target B (with exact rational bounds for log 2);
  D. distributions: 393 / 419 / 431 / 441, maximum 25 on the original 393, maximum 1720;
  E. the J0 obstruction (L - l_R M_R - l_C M_C).C >= 0, necessary for any boundary section:
     it fails for all ten orbits without a weighted certificate;
  F. the radius-100 selectors for the nine orbits: sampled directions, exact inequalities;
  G. elementary informativeness of every bounded orbit (as in REVIEW-PART3 section 4).
"""
import json
import random
import sys
from fractions import Fraction as Fr
from itertools import product, combinations_with_replacement
from math import sqrt, log, gcd

# ---------------------------------------------------------------------------
# A. coefficient menu
# ---------------------------------------------------------------------------
def squarefree(n):
    d = 2
    while d * d <= n:
        if n % (d * d) == 0:
            return False
        d += 1
    return True


def b_of(n):
    return 4 * n * (6 // gcd(6, n)) ** 2


small = [n for n in range(1, 2000) if squarefree(n) and b_of(n) < 552]
print("A. squarefree n with b_n < 552:", small, " count", len(small))
assert len(small) == 15
bmin = min(b_of(n) for n in range(1, 10 ** 5) if squarefree(n) and b_of(n) >= 552)
print("   least b_n >= 552:", bmin, " at n =", [n for n in range(1, 1000) if squarefree(n) and b_of(n) == bmin])
floor4 = 0.25 * log((bmin + 1) ** 2 + bmin ** 2)
print("   4 L_old >= 1/4 log(%d) = %.6f" % ((bmin + 1) ** 2 + bmin ** 2, floor4))
print("   (2/sqrt3)/4L_old = %.6f < 0.347 ; (1/2)log 2 = %.6f < 0.347" % (2 / sqrt(3) / floor4, 0.5 * log(2)))
assert 2 / sqrt(3) / floor4 < 0.347 and 0.5 * log(2) < 0.347

# ---------------------------------------------------------------------------
# B. direction errors
# ---------------------------------------------------------------------------
def reachable(w):
    lo = sum(0 if c == 0 else (2 * abs(c) - 1) ** 2 for c in w)
    hi = sum((2 * abs(c) + 1) ** 2 for c in w)
    return lo < 64 < hi


classes = sorted({min(tuple(map(abs, w)), tuple(map(abs, w))[::-1])
                  for w in product(range(-4, 5), repeat=3) if any(w) and reachable(w)})
assert len(classes) == 30


def eps_sup(a, steps=400):
    """sup over the cell of |a|^2 - (a.u)^2: minimise a.u over u = v/8, v in the box, |v| = 8.
    Scan v_k (k = coordinate with the largest box) on a grid and solve the 2-D remainder
    in closed form (minimum of a linear form on a circle arc inside a rectangle)."""
    lo = [max(0, 2 * x - 1) for x in a]
    hi = [2 * x + 1 for x in a]
    best = None
    for k in range(3):
        o = [i for i in range(3) if i != k]
        for s in range(steps + 1):
            vk = lo[k] + (hi[k] - lo[k]) * s / steps
            rest = 64 - vk * vk
            if rest < 0:
                continue
            r = sqrt(rest)
            # candidate points of the arc v_o0^2 + v_o1^2 = rest inside the rectangle:
            cands = []
            for v0 in (lo[o[0]], hi[o[0]]):
                if v0 * v0 <= rest:
                    cands.append((v0, sqrt(rest - v0 * v0)))
            for v1 in (lo[o[1]], hi[o[1]]):
                if v1 * v1 <= rest:
                    cands.append((sqrt(rest - v1 * v1), v1))
            for v0, v1 in cands:
                if lo[o[0]] - 1e-12 <= v0 <= hi[o[0]] + 1e-12 and lo[o[1]] - 1e-12 <= v1 <= hi[o[1]] + 1e-12:
                    dot = a[k] * vk + a[o[0]] * v0 + a[o[1]] * v1
                    best = dot if best is None else min(best, dot)
    return sum(x * x for x in a) - best * best / 64


wb_lines = [json.loads(l) for l in open(sys.argv[1])]
author_eps = {k: Fr(v, 100) for k, v in wb_lines[0]["error_upper_over_100"].items()}
eps = {}
worst_gap = 0
for a in classes:
    key = "".join(map(str, a))
    e = min(0.75, eps_sup(a))
    eps[a] = e
    assert author_eps[key] >= e - 1e-9, (a, author_eps[key], e)
    worst_gap = max(worst_gap, float(author_eps[key]) - e)
print("B. direction errors: author's rounded-up values >= recomputed sup for all 30 rows;"
      " largest rounding slack %.4f" % worst_gap)
print("   eps by row:", {"".join(map(str, a)): round(eps[a], 4) for a in classes})

# ---------------------------------------------------------------------------
# C. verify every weighted certificate
# ---------------------------------------------------------------------------
LOG2_LO = Fr(6931471805599453, 10 ** 16)
LOG2_HI = LOG2_LO + Fr(1, 10 ** 16)
# certify LOG2_LO < log 2 < LOG2_HI with log 2 = sum_{k>=1} 1/(k 2^k), tail <= 1/((n+1) 2^n)
_n = 70
_s = sum(Fr(1, k * 2 ** k) for k in range(1, _n + 1))
assert LOG2_LO < _s and _s + Fr(1, (_n + 1) * 2 ** _n) < LOG2_HI


def target(H):
    """B(H) = ceil(0.347 (H log2 + 0.347)) - 1, robust to the log 2 interval."""
    vals = []
    for l2 in (LOG2_LO, LOG2_HI):
        x = Fr(347, 1000) * (H * l2 + Fr(347, 1000))
        c = -(-x.numerator // x.denominator)
        vals.append(c - 1)
    assert vals[0] == vals[1]
    return vals[0]


def cr(a):
    return a[0] * a[1] + a[0] * a[2] + a[1] * a[2]


checked = 0
H_weighted = {}
for d in wb_lines[1:-1]:
    a, b = tuple(d["a"]), tuple(d["b"])
    key = (a, b)
    if d["status"] != "weighted certificate":
        H_weighted[key] = None
        continue
    ca, cb = d["weight_numerators"]
    S = d["denominator"]
    x, y, n = d["z"], d["t"], d["cells"]
    A = [S * v * v - ca for v in a]
    B = [S * v * v - cb for v in b]
    T = sum(A) + sum(B)
    p = sum(map(sum, n))
    assert x >= S * cr(b) and y >= S * cr(a) and min(min(r) for r in n) >= 0
    assert x + y + p == T
    for i in range(3):
        assert x + sum(n[i]) >= A[i]
    for j in range(3):
        assert y + sum(n[i][j] for i in range(3)) >= B[j]
    neg = sum(max(0, -v) for v in A + B)
    C = Fr(2 * p, S) + Fr(5 * neg, 3 * S) + Fr(13, 3) * (cr(a) + cr(b))
    ea, eb = author_eps["".join(map(str, a))], author_eps["".join(map(str, b))]
    margin = min(Fr(ca, S) - ea, Fr(cb, S) - eb)
    assert margin > 0
    H = 1 + C / (2 * margin)
    assert H == Fr(d["height_bound_over_log2"]), (a, b, H, d["height_bound_over_log2"])
    assert target(H) == d["sieve_B"]
    H_weighted[key] = H
    checked += 1
print("C. weighted certificates verified from the definitions:", checked)

# original (Part 3) bounds, recomputed here
def part3(a, b):
    A = [v * v - 1 for v in a]
    B = [v * v - 1 for v in b]
    budget = sum(A) + sum(B)
    Z = sum(v == 0 for v in a + b)
    best = None
    for x in range(cr(b), budget + 1):
        for y in range(cr(a), budget - x + 1):
            p = budget - x - y
            if sum(max(0, v - x) for v in A) > p or sum(max(0, v - y) for v in B) > p:
                continue
            C = 2 * p + Fr(5, 3) * Z + Fr(13, 3) * (cr(a) + cr(b))
            best = C if best is None else min(best, C)
    return None if best is None else 2 * best + 1


orbits = list(combinations_with_replacement(classes, 2))
orig = {}
for a, b in orbits:
    H = part3(a, b)
    if H is not None and sum(v != 0 for v in a + b) == 2:
        H = Fr(47, 46)                       # direct comparison for the three coordinate pairs
    orig[(a, b)] = H
# keys in the author's output are in boundary_sections' row order; canonicalise
def canon(a, b):
    ra, rb = min(a, a[::-1]), min(b, b[::-1])
    return tuple(sorted((ra, rb)))


Hw = {canon(*k): v for k, v in H_weighted.items()}
Ho = {canon(*k): v for k, v in orig.items()}
assert set(Hw) == set(Ho) and len(Ho) == 465

# ---------------------------------------------------------------------------
# D. distributions
# ---------------------------------------------------------------------------
best = {}
for k in Ho:
    opts = [h for h in (Ho[k], Hw[k]) if h is not None]
    best[k] = min(opts) if opts else None
B_best = {k: (target(h) if h is not None else None) for k, h in best.items()}
B_orig = {k: target(h) for k, h in Ho.items() if h is not None}
orig393 = [k for k in Ho if Ho[k] is not None]
new = [k for k in Ho if Ho[k] is None and Hw[k] is not None]
print("D. original certified:", len(orig393), " max B (Part 3 bounds):", max(B_orig.values()),
      " max B after weighting:", max(B_best[k] for k in orig393))
for N in (25, 40, 56, 73):
    print("   B <= %d: original %d, new %d, total %d" % (
        N, sum(B_best[k] <= N for k in orig393), sum(B_best[k] <= N for k in new),
        sum(B_best[k] is not None and B_best[k] <= N for k in Ho)))
print("   new weighted orbits:", len(new), " max B among them:", max(B_best[k] for k in new))
b25 = [k for k in orig393 if B_best[k] == 25]
print("   original orbits at B = 25:", b25, " H =", sorted({str(best[k]) for k in b25}))
fails = sorted(k for k in Ho if best[k] is None)
print("   orbits with no weighted certificate:", fails)

# ---------------------------------------------------------------------------
# E. J0 obstruction for the ten failures
# ---------------------------------------------------------------------------
def j0_slack(a, b, la, lb):
    """(L_Phi - la M_R - lb M_C).C on the unit-sum lift of J0 (coordinate degrees 8)."""
    return 8 * (sum(v * v for v in a) - cr(a) + sum(v * v for v in b) - cr(b)) - 24 * (la + lb)


obstructed = [k for k in fails if j0_slack(k[0], k[1], eps[k[0]], eps[k[1]]) <= 0]
print("E. failures where even l = eps violates the J0 intersection condition:",
      len(obstructed), "of", len(fails))
viol = [k for k in Hw if Hw[k] is not None and j0_slack(k[0], k[1], eps[k[0]], eps[k[1]]) < 0]
print("   certified orbits violating it (should be none):", viol)

# ---------------------------------------------------------------------------
# F. radius-100 selectors
# ---------------------------------------------------------------------------
nine = [k for k in fails if k != ((2, 2, 2), (2, 2, 2))]
assert len(nine) == 9
random.seed(4)


def sample_dir(a):
    while True:
        v = [random.uniform(max(0, 2 * x - 1), 2 * x + 1) for x in a]
        nv = sqrt(sum(c * c for c in v))
        u = [c / nv for c in v]
        if all(abs(4 * ui - x) <= 0.5 for ui, x in zip(u, a)):
            return u


worstH, worst27, minc = 0, 10 ** 9, 10 ** 9
for a, b in nine:
    for _ in range(20000):
        al, be = sample_dir(a), sample_dir(b)
        A2 = [round(100 * x) for x in al]
        B2 = [round(100 * x) for x in be]
        assert max(A2 + B2) <= 85 and min(A2 + B2) >= 37
        s27 = sum(v * v for v in A2 + B2) - cr(A2) - cr(B2)
        worst27 = min(worst27, s27)
        minc = min(minc, cr(A2), cr(B2))
        N2 = sum(v * v for v in A2 + B2)
        p = (N2 - 27) - cr(A2) - cr(B2)
        C = 2 * p + Fr(13, 3) * (cr(A2) + cr(B2))
        eA = sum((100 * x - r) ** 2 for x, r in zip(al, A2))
        eB = sum((100 * x - r) ** 2 for x, r in zip(be, B2))
        assert eA <= 0.75 and eB <= 0.75
        H = 1 + float(C) / (2 * (4.5 - 0.75))
        worstH = max(worstH, H)
print("F. nine radius-100 orbits, 180,000 sampled direction pairs: min of |a'|^2+|b'|^2-c(a')-c(b') =",
      worst27, "(claim >= 27); min c(a') =", minc, "(claim > 7225); max height factor %.1f (claim <= 11789)" % worstH)

# ---------------------------------------------------------------------------
# G. elementary informativeness (exact suprema from part3_elementary)
# ---------------------------------------------------------------------------
def R_sup(a, steps=20000):
    def box(v):
        return (max(0.0, v - .5), v + .5)
    best = 0.0
    for k in range(3):
        o = [l for l in range(3) if l != k]
        lo, hi = box(a[k])
        for s in range(steps + 1):
            ck = lo + (hi - lo) * s / steps
            if ck <= 0 or 16 - ck * ck < 0:
                continue
            rho2 = 16 - ck * ck
            b0, b1 = box(a[o[0]]), box(a[o[1]])
            b0 = (b0[0], min(b0[1], ck))
            b1 = (b1[0], min(b1[1], ck))
            cands = [(sqrt(rho2 / 2), sqrt(rho2 / 2))]
            cands += [(u, sqrt(rho2 - u * u)) for u in b0 if rho2 >= u * u]
            cands += [(sqrt(rho2 - v * v), v) for v in b1 if rho2 >= v * v]
            for u, v in cands:
                if b0[0] - 1e-12 <= u <= b0[1] + 1e-12 and b1[0] - 1e-12 <= v <= b1[1] + 1e-12:
                    best = max(best, (u + v) / ck)
    return best + 1e-9


R = {a: R_sup(a) for a in classes}
cls = {"empty": [], "boundary": [], "one dominant": [], "balanced": []}
for k in Ho:
    if best[k] is None and k != ((2, 2, 2), (2, 2, 2)):
        pass
    a, b = k
    if R[a] < 1 and R[b] < 1:
        S2 = R[a] ** 2 + R[b] ** 2
        cls["empty" if S2 < 1 else "boundary"].append(k)
    elif R[a] < 1 or R[b] < 1:
        cls["one dominant"].append(k)
    else:
        cls["balanced"].append(k)
for name, ks in cls.items():
    print("G. %-13s orbits: %3d  (original 393: %3d, new 62: %2d, radius-100 nine: %d, (222,222): %d)" % (
        name, len(ks), sum(k in orig393 for k in ks), sum(k in new for k in ks),
        sum(k in nine for k in ks), sum(k == ((2, 2, 2), (2, 2, 2)) for k in ks)))
