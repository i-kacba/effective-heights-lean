#!/usr/bin/env python3
"""Referee checks for squares/exceptional/PART3.md section 4 (standard library only).

    nice -n 19 python3 -I part3_orbits.py > part3_orbits.out

1. Recompute, independently of boundary_sections.py, the 465 split orbits, the
   divisor witnesses (x, y, n_ij), the constant C and the bound log e/log 2 = 2C+1.
2. Check the divisor bookkeeping on the blown-up plane for every certified orbit:
   all exceptional coefficients, and the boundary coefficients needed to absorb the
   worst-case same-axis terms a_i a_j (Delta^+ - Delta^-), are non-negative.
3. Decide, orbit by orbit, whether the selection condition can be met at large
   height under the elementary constraints (see the REVIEW for the model):
     - every mark has hhat <= (1/2) log e^2 + O(1);
     - any two marks recover the board:  log m <= h(X_k) + h(X_l) + log 2;
     - each axis relation sum c_i P_i = 0 with c in the rounding cell of the row
       forces the triangle inequality |c_k| sqrt(hhat_k) <= sum_{l != k} |c_l| sqrt(hhat_l).
   An orbit is "elementarily empty" when both rows force a small mark and the two
   forced bounds add up to less than the pair bound.
"""
from fractions import Fraction as Fr
from itertools import product, combinations_with_replacement
from math import sqrt, log


def reachable(w):
    lo = sum(0 if c == 0 else (2 * abs(c) - 1) ** 2 for c in w)
    hi = sum((2 * abs(c) + 1) ** 2 for c in w)
    return lo <= 64 <= hi


rows_all = [w for w in product(range(-4, 5), repeat=3) if any(w) and reachable(w)]
classes = sorted({min(tuple(map(abs, w)), tuple(map(abs, w))[::-1]) for w in rows_all})
assert len(rows_all) == 314 and len(classes) == 30
orbits = list(combinations_with_replacement(classes, 2))
assert len(orbits) == 465


def cr(a):
    return a[0] * a[1] + a[0] * a[2] + a[1] * a[2]


def best_witness(a, b):
    A = [w * w - 1 for w in a]
    B = [w * w - 1 for w in b]
    budget = sum(A) + sum(B)
    Z = sum(w == 0 for w in a + b)
    best = None
    for x in range(cr(b), budget + 1):
        for y in range(cr(a), budget - x + 1):
            p = budget - x - y
            da = [max(0, v - x) for v in A]
            db = [max(0, v - y) for v in B]
            if sum(da) > p or sum(db) > p:
                continue
            C = 2 * p + Fr(5, 3) * Z + Fr(13, 3) * (cr(a) + cr(b))
            if best is None or C < best[0]:
                # build the cell matrix by north-west corner after padding
                da[0] += p - sum(da)
                db[0] += p - sum(db)
                n = [[0] * 3 for _ in range(3)]
                ra, rb = da[:], db[:]
                for i in range(3):
                    for j in range(3):
                        n[i][j] = min(ra[i], rb[j])
                        ra[i] -= n[i][j]
                        rb[j] -= n[i][j]
                assert not any(ra + rb)
                best = (C, x, y, n)
    return best


# --- divisor bookkeeping on the blown-up plane -------------------------------
def norm_line(v):
    from math import gcd
    g = 0
    for c in v:
        g = gcd(g, abs(c))
    v = tuple(c // g for c in v)
    for c in v:
        if c:
            return v if c > 0 else tuple(-x for x in v)


def meet(a, b):
    return norm_line((a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]))


idx = (-1, 0, 1)
T0, Z0 = norm_line((0, 1, 0)), norm_line((0, 0, 1))
cell = {(i, j): norm_line((1, i, j)) for i in idx for j in idx}
lines = [T0, Z0] + list(cell.values())
points = {}
for u in range(len(lines)):
    for v in range(u + 1, len(lines)):
        points.setdefault(meet(lines[u], lines[v]), set()).update({lines[u], lines[v]})
rowc = {i: norm_line((-i, 1, 0)) for i in idx}
colc = {j: norm_line((-j, 0, 1)) for j in idx}
P100 = norm_line((1, 0, 0))


def bookkeeping(a, b, x, y, n):
    """Return the minimal coefficients (on S, before pullback) of the exceptional
    corrections and of the boundary multiplicities after the Delta terms."""
    A = {i: a[k] ** 2 - 1 for k, i in enumerate(idx)}
    B = {j: b[k] ** 2 - 1 for k, j in enumerate(idx)}
    # target diagonal class: (sum A + sum B) H - sum A_i E_{R_i} - sum B_j E_{C_j}
    target = {pt: 0 for pt in points}
    for i in idx:
        target[rowc[i]] -= A[i]
    for j in idx:
        target[colc[j]] -= B[j]
    deg = x + y + sum(map(sum, n))
    assert deg == sum(A.values()) + sum(B.values())
    mult = {pt: 0 for pt in points}       # multiplicity of the plane divisor at pt
    for pt, ls in points.items():
        mult[pt] = x * (Z0 in ls) + y * (T0 in ls) + sum(
            n[ii][jj] * (cell[(i, j)] in ls) for ii, i in enumerate(idx) for jj, j in enumerate(idx))
    # strict transforms carry -mult[pt] at E_pt; correction e_pt = target - (-mult)
    corr = {pt: target[pt] + mult[pt] for pt in points}
    # pullback multiplicities on reduced components of the cover (all 32 boundary
    # components are branched with inertia 2): t~ gets 2y, z~ gets 2x, E_[1:0:0]
    # gets 2*corr; worst-case Delta terms: -2 c(a) on t~, -2 c(b) on z~,
    # -2(c(a)+c(b)) on E_[1:0:0]; equal orders elsewhere.
    t_line = 2 * y - 2 * cr(a)
    z_line = 2 * x - 2 * cr(b)
    e100 = 2 * corr[P100] - 2 * (cr(a) + cr(b))
    return min(corr.values()), t_line, z_line, e100


# --- elementary feasibility ---------------------------------------------------
def ratio_max(a, steps=60):
    """max over the rounding cell of (sum of others)/(largest), by sampling the
    cube a + [-1/2,1/2]^3 and keeping radial projections that stay in the cell."""
    best = 0.0
    for di in range(steps + 1):
        for dj in range(steps + 1):
            for dk in range(steps + 1):
                w = (a[0] - .5 + di / steps, a[1] - .5 + dj / steps, a[2] - .5 + dk / steps)
                nw = sqrt(sum(c * c for c in w))
                if nw == 0:
                    continue
                c = [4 * abs(v) / nw for v in w]
                if any(abs(cc - aa) > .5 + 1e-12 for cc, aa in zip(c, a)):
                    continue
                mx = max(c)
                best = max(best, (sum(c) - mx) / mx)
    return best


R = {a: ratio_max(a) for a in classes}

certified, failed, empty, one_dom, balanced, border = [], [], [], [], [], []
worst = Fr(0)
for a, b in orbits:
    w = best_witness(a, b)
    if w is None:
        failed.append((a, b))
        continue
    C, x, y, n = w
    worst = max(worst, 2 * C + 1)
    mincorr, tl, zl, e100 = bookkeeping(a, b, x, y, n)
    assert min(mincorr, tl, zl, e100) >= 0, (a, b)
    certified.append((a, b, 2 * C + 1))
    Ra, Rb = R[a], R[b]
    if Ra < 1 and Rb < 1:
        s = Ra * Ra + Rb * Rb
        if s < 0.95:
            empty.append((a, b, round(Ra, 3), round(Rb, 3), 2 * C + 1))
        elif s < 1.05:
            border.append((a, b, round(Ra, 3), round(Rb, 3)))
        else:
            one_dom.append((a, b))
    elif Ra < 1 or Rb < 1:
        one_dom.append((a, b))
    else:
        balanced.append((a, b))

print("orbits", len(orbits), " certified", len(certified), " no witness", len(failed))
print("max log e / log 2 =", worst, "=", float(worst), "; times log 2:", float(worst) * log(2))
print("all certified divisors: exceptional and boundary coefficients >= 0 (asserted)")
print("rows with R < 1 (a coefficient dominates on the whole cell):",
      [(a, round(R[a], 3)) for a in classes if R[a] < 1])
print("certified orbits: both axes balanced-feasible", len(balanced),
      "; one axis dominant (one small mark forced)", len(one_dom) + 0,
      "; both dominant, elementarily empty", len(empty), "; borderline", len(border))
for e in empty:
    print("   elementarily empty:", e)
for e in border:
    print("   borderline:", e)


# the failed orbits: near (1,1,1) on both axes
def balance(a, b):
    sa, sb = sum(a), sum(b)
    return sa * sa + sb * sb - 3 * (sum(v * v for v in a) + sum(v * v for v in b)) + 12


print("failed orbits violating the necessary inequality c(a)+c(b) <= sum A + sum B:",
      sum(balance(a, b) > 0 for a, b in failed), "of", len(failed))
print("failed orbits with both rows having all entries >= 1:",
      sum(min(a) >= 1 and min(b) >= 1 for a, b in failed))
print("examples of failed orbits:", failed[:6])
# relation coefficient menu (refereed squares Gram report): ||c||_inf < 0.347 (log e + 0.347)
le = float(worst) * log(2)
print("coefficient menu for boards in certified orbits: ||c||_inf <", round(0.347 * (le + 0.347), 2))
