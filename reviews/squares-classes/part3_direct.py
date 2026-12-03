"""Referee check of the PART3 axis search (squares/classes/PART3.md, section 2).

For selected rank-three classes and a half-radius R, independently of the author's code:
  * compute the exact abscissa of every mark 2(aG1+bG2+cG3), one sign representative per label;
  * count exact progressions x_- + x_+ = 2 x_0 over all unordered endpoint pairs (no screening);
  * recompute the author's screen counts from the exact abscissae (2- and 3-adic depth and digits,
    seven good primes 3 mod 8, then the two large primes), to compare with the "stages" line
    printed by the author's join at the same radius.
Only the author's basis table and prime lists are read.
"""
import argparse
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BASES = ROOT / "squares" / "classes" / "ranks-20000.jsonl"
SMALL = (11, 19, 43, 59, 67, 83, 107, 131, 139, 163, 179, 211)
LARGE = (1000000007, 1000000009)


def add(n, P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2:
        if y1 + y2 == 0:
            return None
        lam = (3 * x1 * x1 - n * n) / (2 * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return x3, lam * (x1 - x3) - y1


def neg(P):
    return None if P is None else (P[0], -P[1])


def val(m, p):
    v = 0
    while m % p == 0:
        m //= p
        v += 1
    return v


def local_state(x, p, n):
    """(capped depth, digit) as defined in the report, computed from the exact abscissa."""
    d = val(x.denominator, p)
    assert d % 2 == 0
    r = min(d // 2, 4)
    k = (min(5, 4 * r + 2 * val(n, 2)) if p == 2 else 3) if 0 < r < 4 else 0
    if not k:
        return r, 0, 1
    m = p ** k
    y = x * p ** (2 * r)
    return r, y.numerator * pow(y.denominator, -1, m) % m, m


def residue(x, p):
    return None if x.denominator % p == 0 else x.numerator * pow(x.denominator, -1, p) % p


def passes(a, b, c, p):
    poles = (a is None) + (b is None) + (c is None)
    if poles:
        return poles == 3 or (poles == 2 and p % 8 != 3)
    return (a + c - 2 * b) % p == 0


def run(row, R, prefix=9):
    n = row["n"]
    G = [tuple(map(F, g)) for g in row["basis"]]
    for x, y in G:
        assert y * y == x ** 3 - n * n * x
    doubles = [add(n, g, g) for g in G]
    tables = []
    for d in doubles:
        t = {0: None}
        for k in range(1, R + 1):
            t[k] = add(n, t[k - 1], d)
            t[-k] = neg(t[k])
        tables.append(t)
    labels = [v for v in product(range(-R, R + 1), repeat=3) if v > (0, 0, 0)]
    xs = []
    for a, b, c in labels:
        P = add(n, add(n, tables[0][a], tables[1][b]), tables[2][c])
        xs.append(P[0])
    assert len(set(xs)) == len(xs)
    small = [p for p in SMALL if n % p][:7][:prefix - 2]
    keys = []
    for x in xs:
        s2, s3 = local_state(x, 2, n), local_state(x, 3, n)
        keys.append((s2, s3, tuple(residue(x, p) for p in small), tuple(residue(x, p) for p in LARGE)))
    index, by_large = {}, {}
    for j, (s2, s3, sm, lg) in enumerate(keys):
        key = (s2[:2], s3[:2], sm)
        index.setdefault(key, set()).add(j)
        by_large.setdefault((key, lg[0]), []).append(j)   # middles by residue at the first large prime
    xset = {x: j for j, x in enumerate(xs)}
    exact = 0
    counts = [0, 0, 0]
    N = len(xs)
    for i in range(N):
        s2i, s3i, smi, lgi = keys[i]
        xi = xs[i]
        for k in range(i + 1, N):
            s2k, s3k, smk, lgk = keys[k]
            # exact progression, no screening
            j = xset.get((xi + xs[k]) / 2)
            if j is not None and j not in (i, k):
                exact += 1
            if s2i[0] != s2k[0] or s3i[0] != s3k[0]:
                continue
            m2, m3 = s2i[2], s3i[2]
            t2 = (s2i[1] + s2k[1]) % m2
            if m2 > 1:
                if t2 % 2:
                    continue
                mids2 = {t2 // 2, t2 // 2 + m2 // 2}
            else:
                mids2 = {0}
            mid3 = (s3i[1] + s3k[1]) * pow(2, -1, m3) % m3 if m3 > 1 else 0
            mid_small = []
            ok = True
            for p, u, w in zip(small, smi, smk):
                if u is None or w is None:
                    if u is not None or w is not None:
                        ok = False
                        break
                    mid_small.append(None)
                else:
                    mid_small.append((u + w) * pow(2, -1, p) % p)
            if not ok:
                continue
            for u2 in mids2:
                key = ((s2i[0], u2), (s3i[0], mid3), tuple(mid_small))
                middles = index.get(key)
                if not middles:
                    continue
                # stage 0: every middle with the required prefix key, other than the endpoints
                counts[0] += len(middles) - (i in middles) - (k in middles)
                # stages 1, 2: the two large primes.  Without an endpoint pole at the first large prime
                # only middles with the midpoint residue can pass; otherwise test every middle.
                if lgi[0] is None or lgk[0] is None:
                    candidates = middles
                else:
                    p = LARGE[0]
                    candidates = by_large.get((key, (lgi[0] + lgk[0]) * pow(2, -1, p) % p), ())
                for j in candidates:
                    if j in (i, k):
                        continue
                    lgj = keys[j][3]
                    if passes(lgi[0], lgj[0], lgk[0], LARGE[0]):
                        counts[1] += 1
                        if passes(lgi[1], lgj[1], lgk[1], LARGE[1]):
                            counts[2] += 1
    return len(labels), counts, exact


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("radius", type=int)
    ap.add_argument("classes", type=int, nargs="+")
    ap.add_argument("--prefix", type=int, default=9, help="2 local levels plus prefix-2 good primes, as in the join")
    args = ap.parse_args()
    rows = {r["n"]: r for r in map(json.loads, BASES.read_text().splitlines())}
    for n in args.classes:
        size, counts, exact = run(rows[n], args.radius, args.prefix)
        print("class", n, "labels", size, "prefix", args.prefix, "stages", *counts, "exact", exact, flush=True)


if __name__ == "__main__":
    main()
