"""Exact checks of the rank criteria in exotic/wildcard section 3.1 (referee, independent code).

Pure Python 3.  Run: nice -n 19 python3 -B verify_rank_criterion.py
"""

from fractions import Fraction as F
from itertools import combinations, product

CELLS = list(product(range(3), repeat=2))
DIAG_LO, DIAG_HI = F(5216, 10000), F(36621, 100000)  # referee: [-0.5216, 0.36621] (D > 0)
TRANS = F(4504, 2000)  # referee: 2<P_a,P_b> - leading in [-4.504, 2.825], so |<,>| <= X + 2.252


def criterion(K, floor_const, diag_lo=F(522, 1000), diag_hi=F(367, 1000), trans=F(2255, 1000)):
    """10 a^2 + 11 b^2 < 14/3 at X = K/20, K_fg = 19K/20 (the worst case of the hypotheses)."""
    X, Kfg = K / 20, 19 * K / 20
    a = (K + X + diag_hi - (Kfg - floor_const) / 2) / (K - diag_lo)
    b = (X + trans) / (K - diag_lo)
    return 10 * a * a + 11 * b * b < F(14, 3), a, b


def threshold(floor_const, **kw):
    """Least K on a 1/1000 grid from which the criterion holds (a, b decrease in K)."""
    lo, hi = 1000, 100000  # K in thousandths
    assert not criterion(F(lo, 1000), floor_const, **kw)[0] and criterion(F(hi, 1000), floor_const, **kw)[0]
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if criterion(F(mid, 1000), floor_const, **kw)[0]:
            hi = mid
        else:
            lo = mid
    K = F(hi, 1000)
    assert all(criterion(K + F(n, 7), floor_const, **kw)[0] for n in range(0, 300))
    return K


from math import log

# Composition of the prior referee's floor constant for rational D > 0 from its component bounds:
# real place >= (1/8) log(7/8) - B_+/12 with B_+ = log 2 + (1/2) log(11/10); 3-adic >= -(1/4) log 3;
# 2-adic >= 0; other places >= 0.
floor_plus = -(log(7 / 8) / 8 - (log(2) + log(11 / 10) / 2) / 12) + log(3) / 4
assert floor_plus < 0.354 and log(2) / 3 < 0.354
print(f"PASS: floor constant recomposed: {floor_plus:.5f} <= 0.354 (D > 0); (log 2)/3 = {log(2)/3:.5f} (D < 0)")

ok, a, b = criterion(F(14), F(354, 1000))
assert ok
print(f"PASS: K=14 with floor 0.354: a={float(a):.5f}, b={float(b):.5f}, "
      f"10a^2+11b^2={float(10*a*a+11*b*b):.5f} < 14/3")
# the report's rounded constants dominate the referee's exact ones
assert F(522, 1000) >= DIAG_LO and F(367, 1000) >= DIAG_HI and F(2255, 1000) >= TRANS
t354 = threshold(F(354, 1000))
t5216 = threshold(F(5216, 10000))
print(f"threshold with floor K_fg-0.354 : K >= {float(t354):.3f}")
print(f"threshold with floor K_fg-0.5216 (the prior report's PROVEN floor): K >= {float(t5216):.3f}")
assert not criterion(F(14), F(5216, 10000))[0]
print("NOTE: K=14 needs the referee's 0.354; with 0.5216 the criterion first holds near K=%.2f"
      % float(t5216))

# Rank three: strict diagonal dominance of one transversal's 3x3 Gram.
Kmin = (F(522, 1000) + 2 * F(2255, 1000)) / (1 - F(2, 20))
assert 6 > Kmin
print(f"PASS: strict diagonal dominance for K > {float(Kmin):.4f}, so K >= 6 suffices")


# Abscissa coincidences: exhaustive over small positive additive value grids with distinct values.
def arm_product(M, i, j):  # u^3 = product of the four arm values
    r = [M[i][k] for k in range(3) if k != j]
    c = [M[k][j] for k in range(3) if k != i]
    return r[0] * r[1] * c[0] * c[1]


grids = collided = both = 0
# Up to a common shift: rows 0 < x < y, columns given by 0 < q0 < q1 < q2, M_ij = P_i + q_j.
# Then row 0 is the smallest row and column 0 (q0) the smallest column.
for x, y in combinations(range(1, 31), 2):
    for q in combinations(range(1, 31), 3):
        P = (0, x, y)
        M = [[P[i] + q[j] for j in range(3)] for i in range(3)]
        vals = [M[i][j] for i, j in CELLS]
        if min(vals) <= 0 or len(set(vals)) < 9:
            continue
        grids += 1
        U = {(i, j): arm_product(M, i, j) for i, j in CELLS}
        bad = [(p, q) for p, q in combinations(CELLS, 2)
               if (p[0] == q[0] or p[1] == q[1]) and U[p] == U[q]]
        if not bad:
            continue
        collided += 1
        rows = [pq for pq in bad if pq[0][0] == pq[1][0]]
        cols = [pq for pq in bad if pq[0][1] == pq[1][1]]
        assert len(rows) <= 1 and len(cols) <= 1, (P, q, bad)
        assert all(p[0] == 0 for p, _ in rows) and all(p[1] == 0 for p, _ in cols), (P, q, bad)
        both += bool(rows and cols)
        # two deletions in different rows and columns hitting every colliding pair
        found = False
        for d1, d2 in combinations(CELLS, 2):
            if d1[0] == d2[0] or d1[1] == d2[1]:
                continue
            if all(d1 in pq or d2 in pq for pq in bad):
                keep = [x for x in CELLS if x not in (d1, d2)]
                axis = sum(1 for p, q in combinations(keep, 2) if p[0] == q[0] or p[1] == q[1])
                assert axis == 10 and len(keep) * (len(keep) - 1) // 2 - axis == 11
                found = True
                break
        assert found
print(f"PASS: {grids} distinct positive additive grids (shifts <= 30): {collided} with an equal-abscissa "
      f"same-axis pair ({both} with both a row and a column pair); always at most one per rows and one "
      "per columns, only in the smallest row/column, and a seven-cell selection with 10 axis and "
      "11 transversal pairs exists")
