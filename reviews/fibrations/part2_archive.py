"""Referee's independent archive check for PART2 section 5 (stock Python, own factoring).

For each of the 227 primitive eight-cube grids in exotic/fibrations/near_grids.csv:
  * the F_3-rank of the six axial gaps in Q^x/Q^x3 (Pollard-Brent factoring);
  * whether any of the nine gap products |r*c| (= |bc - ae| of a rectangle) or
    any permanent ae + bc lies in a cube class d in {1,2,3,4,5,10,11,14};
  * the relative near-hit quoted for data row 164.
Usage: python3 -B part2_archive.py [path to near_grids.csv]
"""
import csv
import random
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
from sys import argv

CLASSES = (1, 2, 3, 4, 5, 10, 11, 14)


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


def rho(n):
    if n % 2 == 0:
        return 2
    rng = random.Random(n)
    while True:
        y, c, m = rng.randrange(1, n), rng.randrange(1, n), 128
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r *= 2
        if g == n:
            while True:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
                if g > 1:
                    break
        if g != n:
            return g


def factor(n, out=None):
    out = {} if out is None else out
    n = abs(n)
    for p in range(2, 1000):
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
        else:
            d = rho(m)
            stack += [d, m // d]
    return out


def f3_rank(vectors):
    rows, rank = [list(v) for v in vectors], 0
    ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(rank, len(rows)) if rows[i][col] % 3), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = 1 if rows[rank][col] % 3 == 1 else 2
        rows[rank] = [x * inv % 3 for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col] % 3:
                f = rows[i][col]
                rows[i] = [(x - f * y) % 3 for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def cube_free_class(n):
    f = factor(n)
    out = 1
    for p, e in f.items():
        out *= p ** (e % 3)
    return out


def main():
    path = Path(argv[1]) if len(argv) > 1 else Path(__file__).parent / "../../exotic/fibrations/near_grids.csv"
    ranks, hits, n, best = {}, [], 0, None
    with open(path) as stream:
        for idx, rec in enumerate(csv.DictReader(stream), 1):
            a00, a01, a02, a10, a20 = (int(rec[k]) for k in ("a00", "a01", "a02", "a10", "a20"))
            n += int(rec["archive227"])
            # additive grid A_ij = A_i0 + A_0j - A_00
            col = (a00, a01, a02)
            row = (a00, a10, a20)
            A = [[row[i] + col[j] - a00 for j in range(3)] for i in range(3)]
            assert len({x for r in A for x in r}) == 9 and min(x for r in A for x in r) > 0
            gaps = [A[i][0] - A[k][0] for i, k in combinations(range(3), 2)] + \
                   [A[0][j] - A[0][l] for j, l in combinations(range(3), 2)]
            facs = [factor(g) for g in gaps]
            primes = sorted({p for f in facs for p in f})
            r = f3_rank([[f.get(p, 0) for f in facs] for p in primes])
            ranks[r] = ranks.get(r, 0) + 1
            for (i, k) in combinations(range(3), 2):
                for (j, l) in combinations(range(3), 2):
                    a, b, c, e = A[i][j], A[i][l], A[k][j], A[k][l]
                    assert a + e == b + c and b * c - a * e == (b - a) * (c - a)
                    det, per = abs(b * c - a * e), a * e + b * c
                    for d in CLASSES:
                        if cube_free_class(det) == d or cube_free_class(per) == d:
                            hits.append((idx, i, k, j, l, d))
                    if det:
                        for d in CLASSES:
                            q = round((det / d) ** (1 / 3))
                            for kk in (q - 1, q, q + 1):
                                if kk >= 0:
                                    err = abs(det - d * kk ** 3)
                                    key = (err / det, idx, (i, k, j, l), d, kk, det, err)
                                    best = key if best is None or key < best else best
    print("grids", n, "joint gap-class ranks", ranks)
    print("rectangle determinants/permanents in classes", CLASSES, ":", hits)
    rel, idx, pos, d, k, det, err = best
    print("nearest: row", idx, "rows/cols", pos, "d", d, "k", k, "product", det, "difference", err, "relative %.3e" % rel)


if __name__ == "__main__":
    main()
