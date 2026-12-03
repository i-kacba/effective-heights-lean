"""Replay the modular join and confirm every survivor over the rationals."""

import argparse
from fractions import Fraction
from itertools import combinations, product
import json
from math import isqrt
from pathlib import Path
import subprocess


def rank_rows(path, rank):
    with open(path) as stream:
        return [r for line in stream if (r := json.loads(line))["rank"] == rank]


def rank_two(path):
    return rank_rows(path, 2)


def add(n, p, q):
    if p is None:
        return q
    if q is None:
        return p
    x, y = p
    u, v = q
    if x == u and y == -v:
        return None
    slope = (3*x*x-n*n) / (2*y) if p == q else (v-y)/(u-x)
    w = slope*slope-x-u
    return w, slope*(x-w)-y


def multiply(n, k, p):
    if k < 0:
        k, p = -k, (p[0], -p[1])
    q = None
    while k:
        if k & 1:
            q = add(n, q, p)
        k //= 2
        if k:
            p = add(n, p, p)
    return q


def exact_x(row, *label):
    n = row["n"]
    point = None
    for coefficient, gen in zip(label, row["basis"], strict=True):
        point = add(n, point, multiply(n, 2*coefficient, tuple(map(Fraction, gen))))
    return point[0]


def direct(row, radius, primes):
    # Independent from the C++ reduction and join. Compute the rational group
    # law first, then test all three choices of midpoint by cross multiplication.
    rank = row["rank"]
    labels = [v for v in product(range(-radius, radius+1), repeat=rank) if v > (0,)*rank]
    exact = [exact_x(row, *label) for label in labels]
    assert len(set(exact)) == len(labels)
    result = set()
    true_hits = set()
    for i, j, k in combinations(range(len(labels)), 3):
        for u, v, w in ((i, j, k), (i, k, j), (j, i, k)):
            a, b, c = (exact[t] for t in (u, v, w))
            A, B, C = a.denominator, b.denominator, c.denominator
            F = (a.numerator*B*C - 2*b.numerator*A*C + c.numerator*A*B)
            hit = tuple(t for l in (u, v, w) for t in labels[l])
            def passes(p):
                # If only some entries have poles, a unique deepest term
                # cannot cancel, and two cannot cancel at p = 3 mod 8.
                finite = sum(d % p != 0 for d in (A, B, C))
                return F % p == 0 and (p % 8 != 3 or finite in (0, 3))

            if all(passes(p) for p in primes):
                result.add(hit)
            if F == 0:
                true_hits.add(hit)
    return result, true_hits


def is_prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p)+1))


def square(x):
    return x >= 0 and isqrt(x.numerator)**2 == x.numerator and isqrt(x.denominator)**2 == x.denominator


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("join", type=Path)
    parser.add_argument("radius", type=int)
    parser.add_argument("primes", type=int, nargs="+")
    parser.add_argument("--table", type=Path, default="squares/classes/table.jsonl")
    parser.add_argument("--rank", type=int, choices=(2, 3), default=2)
    parser.add_argument("--direct", action="store_true")
    parser.add_argument("--only", type=int, nargs="+")
    args = parser.parse_args()
    assert all(p > 2 and is_prime(p) for p in args.primes)
    rows = {r["n"]: r for r in rank_rows(args.table, args.rank)
            if not args.only or r["n"] in args.only}
    assert rows and (not args.only or set(rows) == set(args.only))
    if args.direct:
        assert args.radius <= (6 if args.rank == 2 else 2)

    inp = "\n".join(f"{n} " + " ".join(v for g in r["basis"] for v in g) for n, r in rows.items())
    print("radius", args.radius, "primes", *args.primes, "classes", len(rows), flush=True)
    by_class = {n: set() for n in rows}
    cmd = [str(args.join.resolve()), str(args.radius), *map(str, args.primes)]
    if args.rank == 3:
        cmd.append("--rank=3")
    completed = set()
    total = [0] * len(args.primes)
    total_exact = 0
    with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as proc:
        # The input is at most 53 short lines, before the first case's output.
        proc.stdin.write(inp)
        proc.stdin.close()
        for line in proc.stdout:
            tag, n, *values = line.split()
            n = int(n)
            data = tuple(map(int, values))
            if tag == "hit":
                assert data not in by_class[n]
                by_class[n].add(data)
                continue
            assert tag == "case" and n not in completed
            size, poles, *counts = data
            expected_size = ((2*args.radius+1)**args.rank-1)//2
            assert size == expected_size and counts[-1] == len(by_class[n])
            candidates = by_class[n]
            cache = {}
            hits = set()
            rank = args.rank
            for hit in sorted(candidates):
                assert len(hit) == 3*rank
                abscissae = []
                for i in range(0, 3*rank, rank):
                    key = hit[i:i+rank]
                    if key not in cache:
                        cache[key] = exact_x(rows[n], *key)
                    abscissae.append(cache[key])
                x, y, z = abscissae
                if x + z == 2*y:
                    assert len(set(abscissae)) == 3
                    assert all(square(w+t*n) for w in abscissae for t in (-1, 0, 1))
                    hits.add(hit)
                    print("exact AP", n, *hit, flush=True)
            if args.direct:
                other, exact = direct(rows[n], args.radius, args.primes)
                assert other == candidates and exact == hits, n
            total_exact += len(hits)
            total = [a+b for a, b in zip(total, counts, strict=True)]
            print("class", n, "labels", size, "poles", poles, "stages", *counts,
                  "exact", len(hits), flush=True)
            completed.add(n)
        assert proc.wait() == 0
    assert completed == set(rows)
    print("total", *total, "exact", total_exact, "direct", int(args.direct), flush=True)


if __name__ == "__main__":
    main()
