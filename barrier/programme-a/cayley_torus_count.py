"""Count smooth points by joining pairs on the off-slot Cayley correspondence."""

import argparse
from itertools import combinations
from math import isqrt
from time import monotonic

from cayley_intersection import TERMS


def count(p):
    start = monotonic()
    roots = {i*i % p: i for i in range(p)}
    nonsquare = next(i for i in range(2, p) if i not in roots)
    inverse = [0] + [pow(i, -1, p) for i in range(1, p)]
    zero, one = (0, 0), (1, 0)

    def scalar(a, b):
        return (a*b[0] % p, a*b[1] % p)

    def add(a, b):
        return ((a[0]+b[0]) % p, (a[1]+b[1]) % p)

    def multiply(a, b):
        return ((a[0]*b[0]+nonsquare*a[1]*b[1]) % p, (a[0]*b[1]+a[1]*b[0]) % p)

    def invert(a):
        return scalar(inverse[(a[0]*a[0]-nonsquare*a[1]*a[1]) % p], (a[0], -a[1]))

    def powers(a):
        result = [one]
        for _ in range(5):
            result.append(multiply(result[-1], a))
        return result

    def row(u, v):
        xs, ys = powers(u), powers(v)
        out = []
        for dx, dy in ((1, 0), (0, 1)):
            result = zero
            for c, i, j in TERMS:
                if i >= dx and j >= dy:
                    weight = c*(i if dx else j)
                    result = add(result, scalar(weight, multiply(xs[i-dx], ys[j-dy])))
            out.append(result)
        return out

    def smooth(slots, d, rows):
        deriv = [[zero] * 4 for _ in range(3)]
        for i, pair in enumerate(slots):
            a, b = rows[pair]
            deriv[i][i] = multiply(d, a)
            deriv[i][i-1 if i else 2] = b
            deriv[i][3] = scalar(-1, multiply(pair[1], b))
        for cols in combinations(range(4), 3):
            a, b, c = ([r[i] for i in cols] for r in deriv)
            acc = zero
            for i in range(3):
                j, k = (i+1) % 3, (i+2) % 3
                minor = add(multiply(b[j], c[k]), scalar(-1, multiply(b[k], c[j])))
                acc = add(acc, multiply(a[i], minor))
            if acc != zero:
                return True
        return False

    tableaux = [set(), set()]
    for t in range(1, p):
        quadratic = -t*(4*t*t+7*t+4) % p
        if not quadratic:
            continue
        a = (3*t*t+4*t+2) % p
        b = t*(2*t*t+4*t+3) % p
        mode = int(quadratic not in roots)
        root = roots[quadratic if mode == 0 else quadratic*inverse[nonsquare] % p]
        for n in (root, -root):
            U = (n % p, 0) if mode == 0 else (0, n % p)
            tU = scalar(t, U)
            numerators = (add((a,0), scalar(-1,tU)), add((b,0), scalar(-1,U)))
            denominators = (add((a,0),tU), add((b,0),U))
            if zero in numerators or zero in denominators:
                continue
            u, v = (multiply(num, invert(den)) for num, den in zip(numerators, denominators))
            if one not in (u, v, multiply(u, v)):
                tableaux[mode].add((u, v))

    answer = []
    for pairs in tableaux:
        rows = {pair: row(*pair) for pair in pairs}
        inverse_v = {v: invert(v) for _,v in pairs}
        grouped = [(u, v, inverse_v[v]) for u,v in pairs]
        total, good = 0, 0
        for u, v, _ in grouped:
            invu = invert(u)
            for s, w, invw in grouped:
                if u == s and v == w:
                    continue
                d = multiply(u, invw)
                third = (multiply(d, v), multiply(s, multiply(w, invu)))
                if third in pairs:
                    total += 1
                    good += smooth(((u,v),(s,w),third), d, rows)
        answer.append((total,good))
    result = sum(good for _,good in answer)
    assert result % 2 == 0
    print(f"prime {p}: (total,smooth) by orientation {answer}; smooth values {result//2}; "
          f"elliptic upper {p+1+isqrt(4*p)}; elapsed {monotonic()-start:.3f}s", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primes", nargs="+", type=int)
    args = parser.parse_args()
    for p in args.primes:
        count(p)
