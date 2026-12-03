#!/usr/bin/env python3
"""Tests of the elementary parts of PROOF-REWRITTEN.md: the board, the centre
floor, the Gram criterion and the rank-two lattice step.

Written from the rewritten proof, not from the repository's scripts.
Standard library only.  Run:  python3 board_gram_lattice.py   (about 1 minute)
"""
from fractions import Fraction as Fr
from math import gcd, isqrt, sqrt
import random
import sys

random.seed(20261203)
OK = True


def check(name, cond, detail=""):
    global OK
    print(("PASS  " if cond else "FAIL  ") + name + (("   " + detail) if detail else ""))
    if not cond:
        OK = False


def vp(n, p):
    n = abs(n)
    k = 0
    while n and n % p == 0:
        n //= p
        k += 1
    return k


def factor(n):
    n = abs(n)
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


# ---------------------------------------------------------------------------
# B0.  The magic squares form the 3-parameter family of section 1.
# Unknowns: nine cells; conditions: the eight line sums are equal.
# ---------------------------------------------------------------------------
def rank(rows):
    rows = [list(map(Fr, r)) for r in rows]
    rk = 0
    ncol = len(rows[0])
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                f = rows[i][col] / rows[rk][col]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


lines = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]
eqs = []
for ln in lines[1:]:
    row = [0] * 9
    for k in lines[0]:
        row[k] += 1
    for k in ln:
        row[k] -= 1
    eqs.append(row)
check("B0 the space of 3x3 magic squares has dimension 3", 9 - rank(eqs) == 3)


def layout(m, S, D):
    return [m + S, m - S - D, m + D, m - S + D, m, m + S - D, m - D, m + S + D, m - S]


ok = True
for _ in range(200):
    m, S, D = (random.randint(-50, 50) for _ in range(3))
    L = layout(m, S, D)
    ok &= all(sum(L[k] for k in ln) == 3 * m for ln in lines)
check("B0 the displayed layout is magic with all line sums 3m", ok)
check("B0 the layout family is 3-dimensional (so it is every magic square)",
      rank([layout(1, 0, 0), layout(0, 1, 0), layout(0, 0, 1)]) == 3)
check("B0 the layout cells are exactly m + iS + jD, i,j in {-1,0,1}",
      sorted(layout(1000, 30, 1)) == sorted(1000 + i * 30 + j for i in (-1, 0, 1) for j in (-1, 0, 1)))

# distinctness <=> S/D not in {0, +-1, +-2, +-1/2} (and D != 0)
ok = True
for S in range(-12, 13):
    for D in range(-12, 13):
        cells = {i * S + j * D for i in (-1, 0, 1) for j in (-1, 0, 1)}
        distinct = len(cells) == 9
        pred = D != 0 and S != 0 and abs(S) != abs(D) and abs(S) != 2 * abs(D) and abs(D) != 2 * abs(S)
        ok &= distinct == pred
        if distinct:
            offs = {abs(D), abs(S), abs(D) + abs(S), abs(abs(D) - abs(S))}
            ok &= len(offs) == 4 and 0 not in offs
check("B0 nine distinct cells <=> S,D nonzero and |S|/|D| not in {1,2,1/2}; then the four offsets D,S,D+S,|D-S| are distinct and positive", ok)

# residues
for mod in (3, 4):
    sq = {x * x % mod for x in range(mod)}
    ok = all(d % mod == 0 for a in range(mod) for d in range(mod)
             if all((a + k * d) % mod in sq for k in range(3)))
    check(f"B0 a three-term progression of squares modulo {mod} has difference 0", ok)
check("B0 odd squares are 1 mod 8", all((2 * k + 1) ** 2 % 8 == 1 for k in range(100)))

# ---------------------------------------------------------------------------
# B1.  The count of representations e^2 = X^2 + Y^2, X > Y > 0.
# ---------------------------------------------------------------------------
NMAX = 4000


def reps(e):
    out = []
    for Y in range(1, e):
        X2 = e * e - Y * Y
        X = isqrt(X2)
        if X * X == X2 and X > Y:
            out.append((X, Y))
    return out


ok_formula = True
ok_T = True
first4 = None
counts = {}
for e in range(1, NMAX + 1):
    r = reps(e)
    prod = 1
    for p, k in factor(e).items():
        if p % 4 == 1:
            prod *= 2 * k + 1
    if len(r) != (prod - 1) // 2 or (prod - 1) % 2:
        ok_formula = False
    counts[e] = len(r)
    if len(r) >= 4 and first4 is None:
        first4 = e
    # step bound: every offset 2XY is at least T(e) = 2(e-1)sqrt(2e-1)
    for X, Y in r:
        if (2 * X * Y) ** 2 < 4 * (2 * e - 1) * (e - 1) ** 2:
            ok_T = False
        if not (X <= e - 1 and 2 * e - 1 <= Y * Y and 2 * Y * Y < e * e):
            ok_T = False
check(f"B1 #{{X>Y>0 : X^2+Y^2=e^2}} = (prod_(p=1 mod 4)(2v_p(e)+1) - 1)/2 for 1 <= e <= {NMAX}", ok_formula)
check("B1 the least e with four representations is 65", first4 == 65, f"reps(65) = {reps(65)}")
check("B1 offsets of 65: 2016, 3000, 3696, 4056 (distinct)", sorted(2 * X * Y for X, Y in reps(65)) == [2016, 3000, 3696, 4056])
check(f"B1 every offset 2XY >= T(e) (compared as squares) and 2e-1 <= Y^2 < e^2/2, e <= {NMAX}", ok_T)
check("B1 no e <= 64 has four representations (direct)", all(counts[e] < 4 for e in range(1, 65)))
# the correspondence offset <-> (X,Y): a^2 = e^2 - delta, b^2 = e^2 + delta
ok = True
for e in range(1, 400):
    offs = set()
    for delta in range(1, e * e):
        a2, b2 = e * e - delta, e * e + delta
        a, b = isqrt(a2), isqrt(b2)
        if a * a == a2 and b * b == b2 and a > 0:
            offs.add(delta)
    ok &= offs == {2 * X * Y for X, Y in reps(e)}
check("B1 offsets delta with e^2 -+ delta positive squares = {2XY}, e < 400 (direct)", ok)

# ---------------------------------------------------------------------------
# B2.  Contents and depths on random integer triples (m, D, S) with the
# congruence shape of a primitive board (m odd, 24 | D, 24 | S, gcd = 1).
# The square property is not available without a magic square; the gcd
# statements below do not use it.
# ---------------------------------------------------------------------------
ok_pc = ok_cross = ok_K = True
ntrip = 0
while ntrip < 4000:
    m = random.randrange(1, 10 ** 6, 2)
    D = 24 * random.randint(1, 5000) * random.choice([1, 1, 5, 7, 25, 49, 11 * 11])
    S = 24 * random.randint(1, 5000) * random.choice([1, 1, 5, 7, 25, 13 * 13])
    if gcd(gcd(m, D), S) != 1:
        continue
    ntrip += 1
    M = [m - S, m, m + S]
    N = [m - D, m, m + D]
    g = [gcd(x, D) for x in M]
    gp = [gcd(x, S) for x in N]
    ok_pc &= gcd(g[0], g[1]) == gcd(g[0], g[2]) == gcd(g[1], g[2]) == 1
    ok_pc &= gcd(gp[0], gp[1]) == gcd(gp[0], gp[2]) == gcd(gp[1], gp[2]) == 1
    for i in range(3):
        for j in range(3):
            cell = m + (i - 1) * S + (j - 1) * D
            ok_cross &= gcd(g[i], gp[j]) == 1 and cell % (g[i] * gp[j]) == 0
        ok_cross &= (M[i] * (M[i] ** 2 - D ** 2)) % (g[i] ** 3 * gp[0] * gp[1] * gp[2]) == 0
    # K_D as a sum over primes of the minimum pole depth
    rest = D // (g[0] * g[1] * g[2])
    ok_K &= D % (g[0] * g[1] * g[2]) == 0
    tot = 1
    for p, k in factor(D).items():
        depth2 = min(max(0, k - vp(x, p)) for x in M)   # = 2 * common depth in valuation units
        ok_K &= depth2 == k - max(vp(x, p) for x in g)
        tot *= p ** depth2
    ok_K &= tot == rest
check("B2 contents on one axis pairwise coprime (4000 random triples)", ok_pc)
check("B2 gcd(g_i,g'_j)=1, g_i g'_j | cell, g_i^3 prod g'_j | M_i(M_i^2-D^2)", ok_cross)
check("B2 D/prod g_i = prod_p p^(min_i (v_p(D)-v_p(M_i))^+)  (K_D is the sum of common depths)", ok_K)

# ---------------------------------------------------------------------------
# G.  The Gram criterion and the vertex bound.
# ---------------------------------------------------------------------------


def det3(G):
    return (G[0][0] * (G[1][1] * G[2][2] - G[1][2] * G[2][1])
            - G[0][1] * (G[1][0] * G[2][2] - G[1][2] * G[2][0])
            + G[0][2] * (G[1][0] * G[2][1] - G[1][1] * G[2][0]))


ok_pd = ok_ineq = True
npd = 0
for _ in range(200000):
    h = [Fr(random.randint(1, 400), 100) for _ in range(3)]
    b = Fr(random.randint(0, 200), 100)
    if b * sum(1 / (x + b) for x in h) >= 1:
        continue
    npd += 1
    off = [Fr(random.randint(-int(b * 100), int(b * 100)), 100) for _ in range(3)]
    if random.random() < 0.5:   # extreme off-diagonals are the dangerous ones
        off = [random.choice([-b, b]) for _ in range(3)]
    G = [[h[0], off[0], off[1]], [off[0], h[1], off[2]], [off[1], off[2], h[2]]]
    lead = [G[0][0], G[0][0] * G[1][1] - G[0][1] ** 2, det3(G)]
    ok_pd &= all(x > 0 for x in lead)
    z = [Fr(random.randint(-9, 9)) for _ in range(3)]
    q = sum(G[i][j] * z[i] * z[j] for i in range(3) for j in range(3))
    lower = (1 - b * sum(1 / (x + b) for x in h)) * sum((h[i] + b) * z[i] ** 2 for i in range(3))
    ok_ineq &= q >= lower
    # product form of the criterion
    x, y, zz = h
    ok_ineq &= (x * y * zz > b * b * (x + y + zz) + 2 * b ** 3)
check(f"G  b*sum 1/(h_i+b) < 1  =>  positive definite (exact, {npd} random matrices incl. extreme signs)", ok_pd)
check("G  z'Gz >= (1 - b sum 1/(h_i+b)) sum (h_i+b) z_i^2  and the product form", ok_ineq)
# the criterion is not vacuous: the extreme matrix with all off-diagonals -b
# is singular exactly on the boundary in the equal-diagonal case h = 2b.
G = [[2, -1, -1], [-1, 2, -1], [-1, -1, 2]]
check("G  boundary example h=2b, off-diagonals -b: singular and b*sum 1/(h+b) = 1", det3(G) == 0)

ok_v = True
nv = 0
for _ in range(200000):
    u = random.uniform(0.05, 0.6)
    H = random.uniform(1.0, 1.3)
    T = random.uniform(max(3 * u, 1.5), 2.6)
    b = random.uniform(0.05, 0.5)
    midv = T - u - H
    if not (u < midv < H):
        continue
    # random feasible point: u <= h_i <= H, sum >= T
    h = [random.uniform(u, H) for _ in range(3)]
    if sum(h) < T:
        continue
    nv += 1
    val = sum(b / (x + b) for x in h)
    vert = b / (u + b) + b / (midv + b) + b / (H + b)
    ok_v &= val <= vert + 1e-12
check(f"G  vertex bound: sum b/(h_i+b) <= value at (u, T-u-H, H) on {nv} random feasible points", ok_v)

# ---------------------------------------------------------------------------
# L.  Rank-two lattice step.
# ---------------------------------------------------------------------------
ok_cov = ok_rel = True
nl = 0
for _ in range(20000):
    # a random positive definite binary form (basis Gram a, b, c)
    a = random.randint(1, 60)
    c = random.randint(1, 60)
    bb = random.randint(-40, 40)
    if a * c - bb * bb <= 0:
        continue
    nl += 1
    # minimum by enumeration (|x|,|y| <= bound from the determinant)
    det = a * c - bb * bb
    mu = min(a, c)
    R = isqrt(4 * mu * max(a, c) // det) + 3
    for x in range(-R, R + 1):
        for y in range(-R, R + 1):
            if (x, y) != (0, 0):
                v = a * x * x + 2 * bb * x * y + c * y * y
                if v < mu:
                    mu = v
    # covolume^2 = det >= (3/4) mu^2
    ok_cov &= 4 * det >= 3 * mu * mu
    # three lattice vectors, integer coordinates
    P = [(random.randint(-6, 6), random.randint(-6, 6)) for _ in range(3)]
    minors = [P[1][0] * P[2][1] - P[1][1] * P[2][0],
              P[2][0] * P[0][1] - P[2][1] * P[0][0],
              P[0][0] * P[1][1] - P[0][1] * P[1][0]]
    if minors == [0, 0, 0]:
        continue
    # the signed minors give a relation
    ok_rel &= all(sum(minors[i] * P[i][k] for i in range(3)) == 0 for k in range(2))
    gg = gcd(gcd(minors[0], minors[1]), minors[2])
    crow = [x // gg for x in minors]
    # area of a pair = |minor| * covolume <= product of lengths  (squared, exact)
    norm = [a * x * x + 2 * bb * x * y + c * y * y for x, y in P]
    pairs = [(1, 2), (2, 0), (0, 1)]
    for k, (i, j) in enumerate(pairs):
        ok_rel &= minors[k] ** 2 * det <= norm[i] * norm[j]
        # hence |c_k| <= |minor_k| <= max norm / covolume <= 2 max norm/(sqrt3 mu)
        ok_rel &= 3 * (crow[k] ** 2) * mu * mu <= 4 * max(norm) ** 2
check(f"L  covolume^2 >= (3/4) mu^2 on {nl} random binary forms (exact)", ok_cov)
check("L  signed minors give the relation; minor^2 det <= |P_i|^2 |P_j|^2; |c_k| <= 2 max|P|^2/(sqrt3 mu)", ok_rel)
check("L  hexagonal lattice attains covolume = (sqrt3/2) mu", 4 * (2 * 2 - 1) == 3 * 2 * 2)

# primitive rows of sup-norm <= 2 with even coordinate sum
rows = []
for c0 in range(-2, 3):
    for c1 in range(-2, 3):
        for c2 in range(-2, 3):
            if (c0, c1, c2) != (0, 0, 0) and gcd(gcd(c0, c1), c2) == 1 and (c0 + c1 + c2) % 2 == 0:
                rows.append(tuple(sorted(map(abs, (c0, c1, c2)))))
check("L  primitive rows with |c_i| <= 2 and even sum have magnitudes (0,1,1) or (1,1,2)",
      set(rows) == {(0, 1, 1), (1, 1, 2)}, f"{len(rows)} rows")

print()
print("ALL PASS" if OK else "SOME CHECK FAILED")
sys.exit(0 if OK else 1)
