#!/usr/bin/env python3
"""Referee checks for squares/exceptional/PART2.md (standard library only).

    nice -n 19 python3 -I check_part2.py > check_part2.out

Independent of geometry_orbits.py: chi(O_Y) is obtained from Noether's formula
(Euler number of the cover by stratification, K^2 from the canonical class)
and only compared with the eigensheaf sum; inertia vectors are recomputed from
the radicands; the orbit counts use an explicit group action on matrices.
"""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd, log

idx = (-1, 0, 1)
MARKS = ["R-1", "R0", "R1", "C-1", "C0", "C1"]


# ---------------------------------------------------------------------------
# A. Arrangement, inertia, crossings
# ---------------------------------------------------------------------------
def norm_line(v):
    g = 0
    for c in v:
        g = gcd(g, abs(c))
    v = tuple(c // g for c in v)
    for c in v:
        if c:
            return v if c > 0 else tuple(-x for x in v)


def meet(a, b):
    return norm_line((a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]))


# lines as coefficient vectors of r, t, z.  Radicands (degree-0 classes):
# row i: z * prod_j L_ij, column j: t * prod_i L_ij  (Part 1, section 1)
lines = {}
for a, i in enumerate(idx):
    for b, j in enumerate(idx):
        lines[norm_line((1, i, j))] = frozenset({a, 3 + b})      # L_ij odd in row i and column j
lines[norm_line((0, 1, 0))] = frozenset({3, 4, 5})                # t = 0 odd in all columns
lines[norm_line((0, 0, 1))] = frozenset({0, 1, 2})                # z = 0 odd in all rows


def vec(s):
    return sum(1 << k for k in s)


inertia = {L: vec(s) for L, s in lines.items()}
assert len(set(inertia.values())) == 11 and 0 not in inertia.values()

points = {}
for a, b in combinations(lines, 2):
    points.setdefault(meet(a, b), set()).update({a, b})
mult = {p: len(ls) for p, ls in points.items()}
hist = {}
for m in mult.values():
    hist[m] = hist.get(m, 0) + 1
print("A. crossings by multiplicity:", sorted(hist.items()), " total", len(points))
assert hist == {2: 13, 3: 2, 4: 6}

centers = {norm_line((-i, 1, 0)) for i in idx} | {norm_line((-j, 0, 1)) for j in idx}
assert {p for p, m in mult.items() if m == 4} == centers
eps = {}
for p, ls in points.items():
    s = 0
    for L in ls:
        s ^= inertia[L]
    eps[p] = s
print("   every exceptional line branched (nonzero inertia sum):", all(eps.values()))
# After blowing up all crossings the branch divisor consists of 11 disjoint strict
# transforms and 21 disjoint exceptional lines; the only crossings are (strict
# transform of L) x E_p for p on L.  A1 points arise exactly where the two
# inertia vectors coincide.
a1 = [(L, p) for p, ls in points.items() for L in ls if inertia[L] == eps[p]]
ncross = sum(mult.values())
print("   crossings on the blow-up S:", ncross, " crossings with equal inertia (A1):", len(a1))

# Euler number of the cover W' (degree 64, inertia 2 on every branch component)
e_S = 3 + len(points)
comps = 11 + len(points)
e_B = 2 * comps - ncross
e_open = e_S - e_B
e_comp_open = sum(2 - len([p for p in points if L in points[p]]) for L in lines) + \
    sum(2 - mult[p] for p in points)
e_W = 64 * e_open + 32 * e_comp_open + 16 * (ncross - len(a1)) + 32 * len(a1)
e_Y = e_W + 32 * len(a1)          # each A1 point replaced by a (-2)-curve
# canonical class on S-level: K = pi^*( 5/2 H + sum_p c_p E_p ), c_p = 1 - m/2 + eps/2
c = {p: Fr(1) - Fr(mult[p], 2) + Fr(1 if eps[p] else 0, 2) for p in points}
K2 = 64 * (Fr(25, 4) - sum(cp * cp for cp in c.values()))
chi_noether = (K2 + e_Y) / 12
print("   e(S) =", e_S, " e(W') =", e_W, " e(Y) =", e_Y, " K_Y^2 =", K2, " chi (Noether) =", chi_noether)


# Eigensheaf sum (Pardini), own implementation
def chi_eigensum():
    total = 0
    for ch in range(64):
        odd = [L for L in lines if bin(ch & inertia[L]).count("1") % 2]
        l2 = len(odd)
        assert l2 % 2 == 0
        l = l2 // 2
        b = [sum(1 for L in points[p] if L in odd) // 2 for p in points]
        total += 1 + Fr(l * (l - 3) - sum(x * (x - 1) for x in b), 2)
    return total


print("   chi (eigensheaf sum) =", chi_eigensum())
assert chi_noether == 40 == chi_eigensum()


# Intersection numbers on S, pulled back with factor 64.  Classes: dict with key
# 'H' and points p.  2 M_k = pi^*(H - E_{center_k}).
def dot(x, y):
    return x.get("H", 0) * y.get("H", 0) - sum(x.get(p, 0) * y.get(p, 0) for p in points)


row_center = {a: norm_line((-i, 1, 0)) for a, i in enumerate(idx)}
col_center = {3 + b: norm_line((-j, 0, 1)) for b, j in enumerate(idx)}
center_of = {**row_center, **col_center}
K = {"H": Fr(5, 2), **{p: c[p] for p in points}}
Mk = {k: {"H": Fr(1, 2), center_of[k]: Fr(-1, 2)} for k in range(6)}
KM = [64 * dot(K, Mk[k]) for k in range(6)]
MM = [[64 * dot(Mk[k], Mk[l]) for l in range(6)] for k in range(6)]
print("   K.M_k =", KM, " M_k.M_l =", sorted({x for row in MM for x in row}), " M^2 =", sum(map(sum, MM)))
assert KM == [64] * 6 and sum(map(sum, MM)) == 480 and all(MM[k][k] == 0 for k in range(6))

# ---------------------------------------------------------------------------
# B. Riemann-Roch for 3D, both menus
# ---------------------------------------------------------------------------
chi0 = 40


def rr_split(u, v):
    D2 = 32 * u * v - 160 * (u + v) + 480
    KD = 64 * (u + v) - 384
    DL = 32 * u * v - 80 * (u + v)
    KL = 64 * (u + v)
    return chi0 + Fr(9 * D2 - 3 * KD, 2), 3 * DL - KL, 3 * (80 * (u + v) - 480)


win = [n for n in range(10, 24)]
real = [11, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22]   # squared norms of actual roundings (Part 1 review)
for name, S in (("window [10,23]", win), ("actual roundings", real)):
    vals = [rr_split(u, v) for u in S for v in S]
    print("B. split menu,", name, ": min chi(3D) =", min(x[0] for x in vals),
          " min (3D-K).L =", min(x[1] for x in vals), " max M.3D =", max(x[2] for x in vals))


def rr_gauss(s1, s2):
    det, tr = s1 * s2, s1 + s2
    D2 = 32 * det - 1120 * tr + 23520
    KD = 64 * tr - 7 * 384
    return chi0 + Fr(9 * D2 - 3 * KD, 2), 3 * (32 * det - 560 * tr) - 64 * tr, 3 * (80 * tr - 3360)


corners = [rr_gauss(a, b) for a in (169, 361) for b in (169, 361)]   # bilinear: extremes at corners
print("   general menu (s_i in [169,361]): min chi(3D) =", min(x[0] for x in corners),
      " min (3D-K).L =", min(x[1] for x in corners), " max M.3D =", max(x[2] for x in corners))

# ---------------------------------------------------------------------------
# C. Orbit counts with an explicit group action
# ---------------------------------------------------------------------------
def reachable(w):
    lo = sum(0 if c == 0 else (2 * abs(c) - 1) ** 2 for c in w)
    hi = sum((2 * abs(c) + 1) ** 2 for c in w)
    return lo <= 64 <= hi


window_rows = [w for w in product(range(-4, 5), repeat=3) if 10 <= sum(c * c for c in w) <= 23]
reach_rows = [w for w in window_rows if reachable(w)]


def orbits(rows):
    rows = set(rows)
    # group on (row-axis row, column-axis row): sign of each row (L invariant),
    # deck signs on each of the six coordinates, reversal of either axis
    # (plane maps t -> -t, z -> -z, with a whole-axis CM phase), swap of axes.
    def images(A, B):
        out = set()
        for sa in product((1, -1), repeat=3):
            for sb in product((1, -1), repeat=3):
                for ra, rb in product((0, 1), repeat=2):
                    a = tuple(x * s for x, s in zip(A, sa))
                    b = tuple(x * s for x, s in zip(B, sb))
                    a = a[::-1] if ra else a
                    b = b[::-1] if rb else b
                    out.add((a, b))
                    out.add((b, a))
        return out
    seen, count = set(), 0
    for A in rows:
        for B in rows:
            if (A, B) in seen:
                continue
            count += 1
            seen |= images(A, B)
    return count


print("C. rows: window", len(window_rows), " reachable", len(reach_rows))
print("   matrix orbits (signs, deck signs, reversals, swap): window", orbits(window_rows),
      " reachable", orbits(reach_rows))

# ---------------------------------------------------------------------------
# D. The coordinate-pair orbit (PART2 section 2)
# ---------------------------------------------------------------------------
print("D. explicit divisor for 2D, Phi = 4 e_x, 4 e_y (row i, column j)")
t0 = norm_line((0, 1, 0))
ok_all = True
for i, j in product(idx, repeat=2):
    p, q = norm_line((-i, 1, 0)), norm_line((-j, 0, 1))
    Lij = norm_line((1, i, j))
    # target class of 2D on S:  26H - 15E_p - 15E_q + sum_{other centers} E
    target = {"H": 26, p: -15, q: -15, **{cc: 1 for cc in centers if cc not in (p, q)}}
    # 15 * strict(L_ij) + 11 * strict(t=0) ;  strict(L) = H - sum_{crossings on L} E
    cls = {"H": 15 + 11}
    for pt, ls in points.items():
        cls[pt] = cls.get(pt, 0) - 15 * (Lij in ls) - 11 * (t0 in ls)
    need = {pt: target.get(pt, 0) - cls.get(pt, 0) for pt in points}
    assert cls["H"] == target["H"]
    ok = all(v >= 0 for v in need.values())
    ok_all &= ok
    assert p in points and q in points and Lij in points[p] and Lij in points[q]
print("   all nine (i,j): exceptional coefficients needed are >= 0:", ok_all)
# class of 2D: L = 16(M_x + M_y) (sum of 4-torsion points ~ 16 O), D = L - M
two_D = {"H": Fr(0)}
for k in range(6):
    coef = 2 * ((16 if k in (0, 3) else 0) - 1)
    for key, val in Mk[k].items():
        two_D[key] = two_D.get(key, 0) + coef * val
print("   2D for (x,y) = (R-1, C-1):", {("H" if k == "H" else ("p" if k == row_center[0] else ("q" if k == col_center[3] else "E"))): v
                                     for k, v in two_D.items() if v})
# [m:a:b] from a row abscissa x = (m+ia)/b and a column abscissa y = (m+jb)/a
for (m, a, b) in ((425, 120, 24), (1201, 384, 216), (999999, 4321, 1200)):
    for i, j in product(idx, repeat=2):
        x, y = Fr(m + i * a, b), Fr(m + j * b, a)
        v = (x * y - i * j, x + j, y + i)
        assert v[0] * a == v[1] * m and v[0] * b == v[2] * m or (m + i * a + j * b == 0)
# arithmetic:  log m <= h(x)+h(y)+log2 <= 2(hx+hy)+log2,  16(hx+hy) <= 3/4 hM,
# hM <= 3 log m + 5 log 2   =>  (1 - 9/32) log m <= (15/32 + 1) log 2
lhs, rhs = 1 - Fr(2 * 3, 64) * 3, Fr(2 * 3, 64) * 5 + 1
print("   coefficient of log m:", lhs, " of log 2:", rhs, " => log e <=", rhs / lhs / 2, "* log 2 =",
      float(rhs / lhs / 2 * Fr(log(2))))
assert rhs / lhs == Fr(47, 23)

# ---------------------------------------------------------------------------
# E. Chart count for the parameter elimination (PART2 section 4)
# ---------------------------------------------------------------------------
print("E. pivot-type x leading-monomial charts, degrees 3..80:", 5 * sum(d + 1 for d in range(3, 81)))
# exponent bookkeeping of the final bound:  log2 B vs 2^(10Q), Q = 2^65536.
# Work with log2(log2 .) in units of Q:  log2 G1 = 2^(4Q) (2 + 65536),
# log2 G2 = 2^(4Q) (2 + log2 G1) ~ 2^(8Q) * 65538, log2 W ~ log2 G2 + O(Q),
# log2 B = 100 Q log2 W  =>  log2 log2 B ~ 8Q + log2(65538*100) + 65536 < 10Q.
print("   log2 log2 B ~ 8Q + %.2f + 65536  (< 10Q since Q = 2^65536)" % (log(65538 * 100, 2)))
