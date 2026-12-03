"""Referee's independent replay of PART2 section 3 (complete cube height balls).

Independent of the author's script except for the final call to the refereed
finite-list grid search (exotic/wildcard/grid_search.py), which is the reduction
under review. Steps:

1. Height intervals for A, B, A+B, A-B from n exact duplications of the
   invariant t = x^3/k, with the refereed constants
   -log(72)/6 <= hhat - h(t)/6 <= log(9)/6 (general/gram-formula, Theorem 1 (5)).
   Logarithms of big integers are taken in floating point with an explicit
   1e-9 safety margin (a cross-check, not a certificate).
2. A lower quadratic form, and the full list of (i, j) in its ellipse.
3. Packet search on that list modulo two primes below 2^31 (numpy, vectorised),
   using u(y) = (y + s)/(y - s), s^2 = k: the packet equation
   y_a y_b + y_b y_c + y_c y_a = -k holds iff u_a u_b u_c = 1 (when no y = +-s).
   Collisions of u-values are allowed (multimap), so nothing is asserted away.
4. Exact rational test of every surviving triple, a combinatorial test for two
   orthogonal partitions of nine marks into packets (necessary for a square),
   and the refereed grid search on the exact survivors.

Usage: python independent_ball.py D H0 [N_DUPLICATIONS]
"""

import math
import sys
import time
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "exotic" / "wildcard"))
from grid_search import add, grids  # noqa: E402  (refereed search, used only at the end)

GENS = {
    68: ((-8, 24), (16, 72)),
    181: ((12, 68), (Q(220, 9), Q(3572, 27))),
    199: ((Q(249, 4), Q(3955, 8)), (Q(2041, 225), Q(211589, 3375))),
}
L_E = math.log(72) / 6
U_E = math.log(9) / 6
MARGIN = 1e-9


def logint(n):
    n = abs(n)
    b = n.bit_length()
    if b <= 1000:
        return math.log(n)
    shift = b - 900
    return math.log(n >> shift) + shift * math.log(2)


def height_interval(k, x, dup):
    t = Q(x) ** 3 / k
    a, b = t.numerator, t.denominator
    for _ in range(dup):
        # t(2P) = t (t - 8)^3 / (64 (t + 1)^3)
        a, b = a * (a - 8 * b) ** 3, 64 * b * (a + b) ** 3
        g = math.gcd(a, b)
        a, b = a // g, b // g
    if b < 0:
        a, b = -a, -b
    h = max(logint(a), logint(b))
    scale = 4 ** dup
    return h / (6 * scale) - L_E / scale - MARGIN, h / (6 * scale) + U_E / scale + MARGIN


def neg(p):
    return (p[0], -p[1])


def ellipse(d, h0, dup):
    k = 16 * d
    A, B = (tuple(map(Q, p)) for p in GENS[d])
    assert all(p[1] ** 2 == p[0] ** 3 + k for p in (A, B))
    hA = height_interval(k, A[0], dup)
    hB = height_interval(k, B[0], dup)
    hp = height_interval(k, add(A, B)[0], dup)
    hm = height_interval(k, add(A, neg(B))[0], dup)
    pair = ((hp[0] - hm[1]) / 4, (hp[1] - hm[0]) / 4)
    r = (pair[1] - pair[0]) / 2
    a, b, c = hA[0] - r, (pair[0] + pair[1]) / 2, hB[0] - r
    det = a * c - b * b
    assert a > 0 and det > 0
    xb = int(math.sqrt(h0 * c / det)) + 1
    yb = int(math.sqrt(h0 * a / det)) + 1
    idx = [(i, j) for i in range(-xb, xb + 1) for j in range(-yb, yb + 1)
           if (i or j) and a * i * i + 2 * b * i * j + c * j * j <= h0 * (1 + 1e-12)]
    return k, A, B, (hA, hB, pair, (a, b, c)), idx, (xb, yb)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def sqrt_mod(a, p):
    # p = 3 mod 4 chosen below
    r = pow(a, (p + 1) // 4, p)
    return r if r * r % p == a % p else None


def primes_for(k, start, count):
    out, p = [], start
    while len(out) < count:
        p -= 1
        if p % 4 == 3 and is_prime(p) and k % p and sqrt_mod(k % p, p) is not None:
            out.append(p)
    return out


def ec_add(P, R, p):
    if P is None:
        return R
    if R is None:
        return P
    (x1, y1), (x2, y2) = P, R
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if x1 == x2:
        lam = 3 * x1 * x1 * pow(2 * y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow((x2 - x1) % p, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    return x3, (lam * (x1 - x3) - y1) % p


def multiples(P, n, p):
    out = {0: None}
    cur = None
    for i in range(1, n + 1):
        cur = ec_add(cur, P, p)
        out[i] = cur
        out[-i] = None if cur is None else (cur[0], (-cur[1]) % p)
    return out


def red(q, p):
    q = Q(q)
    return q.numerator * pow(q.denominator, -1, p) % p


def u_values(A, B, idx, bounds, k, p):
    s = sqrt_mod(k % p, p)
    mA = multiples((red(A[0], p), red(A[1], p)), bounds[0], p)
    mB = multiples((red(B[0], p), red(B[1], p)), bounds[1], p)
    u = np.empty(len(idx), dtype=np.int64)
    for n, (i, j) in enumerate(idx):
        pt = ec_add(mA[i], mB[j], p)
        if pt is None or (pt[1] - s) % p == 0 or (pt[1] + s) % p == 0:
            raise SystemExit(f"degenerate reduction at {(i, j)} mod {p}: choose another prime")
        u[n] = (pt[1] + s) * pow((pt[1] - s) % p, -1, p) % p
    return u


def modular_pairs(u, p):
    """All index pairs a <= b such that (u_a u_b)^(-1) is some u_c (with multiplicity)."""
    inv = np.array([pow(int(v), -1, p) for v in u], dtype=np.int64)
    order = np.argsort(u, kind="stable")
    su = u[order]
    hits = []
    for a in range(len(u)):
        w = (inv[a] * inv[a:]) % p
        pos = np.searchsorted(su, w)
        pos[pos == len(su)] = 0
        ok = np.nonzero(su[pos] == w)[0]
        for o in ok:
            b = a + int(o)
            target = int(w[o])
            lo = int(np.searchsorted(su, target, "left"))
            hi = int(np.searchsorted(su, target, "right"))
            for c in order[lo:hi]:
                hits.append((a, b, int(c)))
    return hits


def main():
    d, h0 = int(sys.argv[1]), int(sys.argv[2])
    dup = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    t0 = time.time()
    k, A, B, info, idx, bounds = ellipse(d, h0, dup)
    hA, hB, pair, form = info
    print(f"d={d} k={k} h0={h0} duplications={dup}")
    print(f"  hA in [{hA[0]:.9f},{hA[1]:.9f}] hB in [{hB[0]:.9f},{hB[1]:.9f}] <A,B> in [{pair[0]:.9f},{pair[1]:.9f}]")
    print(f"  lower form (a,b,c) = ({form[0]:.9f},{form[1]:.9f},{form[2]:.9f}); ellipse points = {len(idx)}; bounds = {bounds}")
    p1, p2 = primes_for(k, 2**31 - 1, 2)
    print(f"  primes {p1} {p2}")
    u1 = u_values(A, B, idx, bounds, k, p1)
    hits1 = modular_pairs(u1, p1)
    print(f"  mod p1: {len(hits1)} (pair, third) hits; {len(set(u1.tolist()))} distinct u-values of {len(u1)}  [{time.time()-t0:.1f}s]")
    u2 = u_values(A, B, idx, bounds, k, p2)
    hits2 = [(a, b, c) for a, b, c in hits1 if int(u2[a]) * int(u2[b]) % p2 * int(u2[c]) % p2 == 1]
    print(f"  surviving mod p2: {len(hits2)}")

    # exact rational check
    cache = {}

    def point(n):
        if n not in cache:
            i, j = idx[n]
            P = None
            for _ in range(abs(i)):
                P = add(P, A if i > 0 else neg(A))
            for _ in range(abs(j)):
                P = add(P, B if j > 0 else neg(B))
            cache[n] = P
        return cache[n]

    exact = set()
    for a, b, c in hits2:
        ya, yb, yc = point(a)[1], point(b)[1], point(c)[1]
        if ya * yb + yb * yc + yc * ya == -k:
            exact.add(tuple(sorted((a, b, c))))
    print(f"  exact rational packet triples (as index sets): {len(exact)}")
    for tri in sorted(exact):
        pts = [idx[n] for n in tri]
        xs = [point(n)[0] for n in tri]
        print(f"    {pts}  x = {[str(x) for x in xs]}")

    # combinatorial necessary condition: two orthogonal partitions of a 9-set into packets
    triples = [frozenset(t) for t in exact if len(set(t)) == 3]
    found = 0
    for even in combinations(triples, 3):
        if len(frozenset().union(*even)) != 9:
            continue
        cells = frozenset().union(*even)
        odd_cands = [t for t in triples if t <= cells and all(len(t & e) == 1 for e in even)]
        for odd in combinations(odd_cands, 3):
            if len(frozenset().union(*odd)) == 9:
                found += 1
    print(f"  orthogonal packet frames on nine distinct marks: {found}")

    active = sorted({n for t in exact for n in t})
    hits = set(grids(d, [point(n) for n in active]))
    print(f"  points passed to the refereed grid search: {len(active)}; distinct grids: {len(hits)}")
    print(f"  elapsed {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
