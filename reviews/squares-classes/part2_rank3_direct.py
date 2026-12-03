"""Referee check (PART2): direct enumeration in the rank-three classes, from the definitions.

Own code (the group law and progression tests are those of direct_progressions.py in this
folder; nothing is taken from join.cpp or search.py).

For each rank-three class with table basis A, B, C: every double is 2(aA + bB + cC), and
(a,b,c), (-a,-b,-c) give the same abscissa.  The script computes x(2R) exactly for all
sign representatives with max(|a|,|b|,|c|) <= r, checks that x and x -+ n are squares and
the abscissae are distinct, finds every exact progression by dictionary lookup, builds the
modular candidate set (homogeneous progression congruence at every prime; at p = 3 mod 8 all
three poles or none), and compares it exactly with the author's join run with --rank=3.
"""

import json
import subprocess
import sys
from fractions import Fraction as Q
from itertools import product

from direct_progressions import add, mul, is_square, exact_progressions, modular


def labels3(r):
    return [v for v in product(range(-r, r + 1), repeat=3) if v > (0, 0, 0)]


def abscissae3(row, r):
    n = row["n"]
    gens = [tuple(Q(c) for c in g) for g in row["basis"]]
    for x, y in gens:
        assert y * y == x ** 3 - n * n * x
    mult = [{k: mul(n, k, g) for k in range(-r, r + 1)} for g in gens]
    xs = {}
    for lab in labels3(r):
        R = None
        for i in range(3):
            R = add(n, R, mult[i][lab[i]])
        assert R is not None and R[1] != 0
        x, y = R
        x2 = ((x * x + n * n) / (2 * y)) ** 2
        assert is_square(x2) and is_square(x2 - n) and is_square(x2 + n)
        xs[lab] = x2
    assert len(set(xs.values())) == len(xs)
    return xs


def author_join3(binary, row, r, primes):
    line = f"{row['n']} " + " ".join(v for g in row["basis"] for v in g) + "\n"
    proc = subprocess.run([binary, str(r), *map(str, primes), "--rank=3"], input=line,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    assert proc.returncode == 0, proc.stderr
    out = set()
    for ln in proc.stdout.splitlines():
        if ln.startswith("hit"):
            v = list(map(int, ln.split()[2:]))
            i, j, k = tuple(v[0:3]), tuple(v[3:6]), tuple(v[6:9])
            out.add((frozenset((i, k)), j))
    return out


if __name__ == "__main__":
    table, binary, r = sys.argv[1], sys.argv[2], int(sys.argv[3])
    only = set(map(int, sys.argv[4].split(",")))
    configs = [list(map(int, c.split(","))) for c in sys.argv[5:]]
    rows = [json.loads(l) for l in open(table)]
    rows = [w for w in rows if w.get("rank") == 3 and w["n"] in only]
    assert {w["n"] for w in rows} == only
    compared = total = exact_total = 0
    for row in rows:
        n = row["n"]
        xs = abscissae3(row, r)
        exact = exact_progressions(xs)
        exact_total += len(exact)
        for cfg in configs:
            primes = [p for p in cfg if n % p]
            if primes[0] != cfg[0]:
                continue
            mine = modular(xs, primes)
            theirs = author_join3(binary, row, r, primes)
            assert mine == theirs, (n, primes, len(mine), len(theirs))
            compared += 1
            total += len(mine)
        print(f"class {n}: {len(xs)} sign representatives, exact progressions {len(exact)}", flush=True)
    print(f"rank three, radius {r}: {len(rows)} classes, {compared} class/prime-set comparisons, all identical; "
          f"{total} modular candidates; exact progressions {exact_total}")
