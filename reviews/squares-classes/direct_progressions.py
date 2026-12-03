"""Referee check: direct enumeration of abscissa progressions of doubles, from the definitions.

Own code; nothing is shared with join.cpp or search.py.

Definitions.  E_n : y^2 = x^3 - n^2 x with the basis A, B of the table (rank two,
saturated, torsion E[2]).  A board whose step class is n gives three distinct rational
doubles on E_n whose abscissae are in arithmetic progression, and conversely.  Every
double is 2(aA + bB) (torsion is killed by 2), and the half-labels (a, b), (-a, -b) give
the same abscissa.

For each class the script computes, in exact rational arithmetic with its own group law,
x(2(aA + bB)) for all half-labels with max(|a|, |b|) <= r, one per sign pair.  It checks:
  * the abscissae are pairwise distinct, and x, x - n, x + n are rational squares;
  * EXACT: every unordered pair {i, k} with (x_i + x_k)/2 equal to some x_j, j != i, k
    (dictionary lookup, so the exact search is complete);
  * MODULAR: for a list of good odd primes, every triple (i, j, k) with i < k, j != i, k,
    such that at every prime  A_i B_j B_k - 2 B_i A_j B_k + B_i B_j A_k = 0 mod p
    (x = A / B in lowest terms) and, when p = 3 mod 8, the number of indices with p | B is
    0 or 3 (all poles or none; see REVIEW.md section 3).
It then runs the author's compiled join on the same class, radius and primes, and
compares the modular sets exactly.
"""

import json
import subprocess
import sys
from fractions import Fraction as Q
from math import isqrt


def add(n, P, R):
    if P is None:
        return R
    if R is None:
        return P
    (x1, y1), (x2, y2) = P, R
    if x1 == x2:
        if y1 == -y2:
            return None
        lam = (3 * x1 * x1 - n * n) / (2 * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return x3, lam * (x1 - x3) - y1


def mul(n, k, P):
    R, base = None, P
    if k < 0:
        k, base = -k, (P[0], -P[1])
    while k:
        if k & 1:
            R = add(n, R, base)
        base = add(n, base, base)
        k >>= 1
    return R


def is_square(q):
    return q >= 0 and isqrt(q.numerator) ** 2 == q.numerator and isqrt(q.denominator) ** 2 == q.denominator


def labels(r):
    out = []
    for a in range(-r, r + 1):
        for b in range(-r, r + 1):
            if (a, b) != (0, 0) and (a > 0 or (a == 0 and b > 0)):
                out.append((a, b))
    return out


def abscissae(row, r):
    n = row["n"]
    A, B = (tuple(Q(c) for c in g) for g in row["basis"])
    for x, y in (A, B):
        assert y * y == x ** 3 - n * n * x
    mA = {a: mul(n, a, A) for a in range(-r, r + 1)}
    mB = {b: mul(n, b, B) for b in range(-r, r + 1)}
    xs = {}
    for lab in labels(r):
        R = add(n, mA[lab[0]], mB[lab[1]])
        assert R is not None and R[1] != 0          # nontorsion half
        x, y = R
        x2 = ((x * x + n * n) / (2 * y)) ** 2       # x(2R)
        assert is_square(x2) and is_square(x2 - n) and is_square(x2 + n)
        xs[lab] = x2
    assert len(set(xs.values())) == len(xs)
    return xs


def exact_progressions(xs):
    inv = {v: k for k, v in xs.items()}
    labs = list(xs)
    found = []
    for i in range(len(labs)):
        for k in range(i + 1, len(labs)):
            mid = (xs[labs[i]] + xs[labs[k]]) / 2
            if mid in inv and inv[mid] not in (labs[i], labs[k]):
                found.append((labs[i], inv[mid], labs[k]))
    return found


def modular(xs, primes):
    labs = list(xs)
    res = {p: [(v.numerator % p, v.denominator % p) for v in (xs[l] for l in labs)] for p in primes}
    out = set()
    N = len(labs)
    for i in range(N):
        for k in range(i + 1, N):
            for j in range(N):
                if j in (i, k):
                    continue
                ok = True
                for p in primes:
                    (Ai, Bi), (Aj, Bj), (Ak, Bk) = res[p][i], res[p][j], res[p][k]
                    if (Ai * Bj * Bk - 2 * Bi * Aj * Bk + Bi * Bj * Ak) % p:
                        ok = False
                        break
                    if p % 8 == 3 and sum(B == 0 for B in (Bi, Bj, Bk)) in (1, 2):
                        ok = False
                        break
                if ok:
                    out.add((frozenset((labs[i], labs[k])), labs[j]))
    return out


def author_join(binary, row, r, primes):
    line = f"{row['n']} " + " ".join(v for g in row["basis"] for v in g) + "\n"
    proc = subprocess.run([binary, str(r), *map(str, primes)], input=line, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, text=True)
    assert proc.returncode == 0, proc.stderr
    out = set()
    for ln in proc.stdout.splitlines():
        if ln.startswith("hit"):
            v = list(map(int, ln.split()[2:]))
            i, j, k = (v[0], v[1]), (v[2], v[3]), (v[4], v[5])
            out.add((frozenset((i, k)), j))
    return out


if __name__ == "__main__":
    table, binary, r = sys.argv[1], sys.argv[2], int(sys.argv[3])
    configs = [list(map(int, c.split(","))) for c in sys.argv[4:]]
    rows = [json.loads(l) for l in open(table)]
    rows = [w for w in rows if w["rank"] == 2]
    total_mod, total_exact, compared = 0, 0, 0
    for row in rows:
        n = row["n"]
        xs = abscissae(row, r)
        exact = exact_progressions(xs)
        total_exact += len(exact)
        for cfg in configs:
            primes = [p for p in cfg if n % p and p % 2]
            if not primes or primes[0] != cfg[0]:
                continue
            mine = modular(xs, primes)
            theirs = author_join(binary, row, r, primes)
            assert mine == theirs, (n, primes, len(mine), len(theirs), mine ^ theirs)
            total_mod += len(mine)
            compared += 1
        print(f"class {n}: {len(xs)} labels, exact progressions {len(exact)}", flush=True)
    print(f"radius {r}: {len(rows)} classes, {compared} class/prime-set comparisons, all identical; "
          f"{total_mod} modular candidates in total; exact progressions {total_exact}")
