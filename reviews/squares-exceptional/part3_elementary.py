#!/usr/bin/env python3
"""Exact-ish suprema for the elementary test of PART3 section 4 (standard library).

    nice -n 19 python3 -I part3_elementary.py > part3_elementary.out

For a rounded row a (absolute values), the rounding cell is
    {c : |c| = 4, |c_k - a_k| <= 1/2}.
R(a) = sup over the cell of (sum of the two smaller |c_l|) / (largest |c_k|).
If R(a) < 1, every relation in the cell violates the triangle inequality at the
largest coordinate k, and hhat(P_k) <= R(a)^2 * max_l hhat(P_l).

Elementary lemma used (see REVIEW-PART3.md, section 4):
  log m <= h(X_k) + h(X_l) + log 2 for any two marks (board recovery),
  h(X) <= 2 hhat for the normalised marks (dyadic correction absent),
  hhat <= (1/2)(log m + log 2) + (1/3) log 2.
If both rows of an orbit have R < 1 and S = R_a^2 + R_b^2 < 1, then
  log e <= (1 + 5S/3) / (2(1 - S)) * log 2.
The supremum is computed by a 1-D scan over the dominant coordinate with the
inner 2-D problem solved in closed form; it is then rounded UP by 1e-9.
"""
from itertools import product, combinations_with_replacement
from math import sqrt, log


def reachable(w):
    lo = sum(0 if c == 0 else (2 * abs(c) - 1) ** 2 for c in w)
    hi = sum((2 * abs(c) + 1) ** 2 for c in w)
    return lo <= 64 <= hi


rows_all = [w for w in product(range(-4, 5), repeat=3) if any(w) and reachable(w)]
classes = sorted({min(tuple(map(abs, w)), tuple(map(abs, w))[::-1]) for w in rows_all})


def box(v):
    return (max(0.0, v - .5), v + .5)


def inner_max(rho2, b1, b2):
    """max u+v with u^2+v^2 = rho2, u in b1, v in b2 (all >= 0); None if empty."""
    best = None
    cands = []
    r = sqrt(rho2) if rho2 > 0 else 0.0
    cands.append((r / sqrt(2), r / sqrt(2)))
    for u in b1:
        if rho2 - u * u >= 0:
            cands.append((u, sqrt(rho2 - u * u)))
    for v in b2:
        if rho2 - v * v >= 0:
            cands.append((sqrt(rho2 - v * v), v))
    for u, v in cands:
        if b1[0] - 1e-12 <= u <= b1[1] + 1e-12 and b2[0] - 1e-12 <= v <= b2[1] + 1e-12:
            best = u + v if best is None else max(best, u + v)
    return best


def R_exact(a, steps=200000):
    best = 0.0
    for k in range(3):            # candidate dominant coordinate
        others = [l for l in range(3) if l != k]
        lo, hi = box(a[k])
        for s in range(steps + 1):
            ck = lo + (hi - lo) * s / steps
            if ck <= 0:
                continue
            rho2 = 16 - ck * ck
            if rho2 < 0:
                continue
            m = inner_max(rho2, box(a[others[0]]), box(a[others[1]]))
            if m is None:
                continue
            # only count points where k is (one of) the largest coordinates
            # (if another coordinate exceeds ck the ratio w.r.t. the true max is smaller
            # than computed here only when ck is not the max; guard by requiring
            # the maximising inner point to have both entries <= ck)
            u_cap = min(box(a[others[0]])[1], ck)
            v_cap = min(box(a[others[1]])[1], ck)
            m2 = inner_max(rho2, (box(a[others[0]])[0], u_cap), (box(a[others[1]])[0], v_cap))
            if m2 is None:
                continue
            best = max(best, m2 / ck)
    return best + 1e-9


R = {a: R_exact(a) for a in classes}
dom = {a: r for a, r in R.items() if r < 1}
print("rows with R < 1 (exact sup, rounded up):")
for a, r in sorted(dom.items(), key=lambda kv: kv[1]):
    print("   ", a, round(r, 6))

empty = []
for a, b in combinations_with_replacement(classes, 2):
    if a in dom and b in dom:
        S = dom[a] ** 2 + dom[b] ** 2
        if S < 1:
            bound = (1 + 5 * S / 3) / (2 * (1 - S))
            empty.append((S, a, b, bound))
empty.sort()
print("orbits with S = R_a^2 + R_b^2 < 1:", len(empty))
print("   largest S:", round(empty[-1][0], 6), "for", empty[-1][1:3])
print("   elementary bound log e / log 2 <=", round(max(e[3] for e in empty), 4),
      " i.e. log e <=", round(max(e[3] for e in empty) * log(2), 3))
near = [(round(dom[a] ** 2 + dom[b] ** 2, 6), a, b) for a, b in combinations_with_replacement(classes, 2)
        if a in dom and b in dom and 1 <= dom[a] ** 2 + dom[b] ** 2 < 1.05]
print("orbits with 1 <= S < 1.05 (feasible only near the cell boundary):", near)
