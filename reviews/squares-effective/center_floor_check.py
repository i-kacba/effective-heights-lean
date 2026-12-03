#!/usr/bin/env python3
"""Independent check of the centre floor of squares/effective/PART2.md section 2.

A board with centre e^2 has offsets t in {S, D, S+D, |S-D|}; each needs e^2 - t and e^2 + t squares,
i.e. (a + b)/2 = X, (b - a)/2 = Y with X^2 + Y^2 = e^2 and t = 2XY.  Here the representations of
e^2 as a sum of two squares are generated from the Gaussian factorisation of e (not from Euclid's
parametrisation as in the author's script).  Run: python3 -B center_floor_check.py [LIMIT]
"""

import sys
from math import isqrt


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 2 ** 18
    spf = list(range(limit + 1))
    for i in range(2, isqrt(limit) + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    two_sq = {}

    def gaussian(p):
        if p not in two_sq:
            for a in range(1, isqrt(p) + 1):
                b = isqrt(p - a * a)
                if a * a + b * b == p:
                    two_sq[p] = (a, b)
                    break
        return two_sq[p]

    def gmul(z, w):
        return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])

    def gpow(z, k):
        out = (1, 0)
        for _ in range(k):
            out = gmul(out, z)
        return out

    centres = 0
    pairs_total = 0
    step_pairs = 0
    boards = []
    for e in range(2, limit + 1):
        fac = {}
        n = e
        while n > 1:
            p = spf[n]
            fac[p] = fac.get(p, 0) + 1
            n //= p
        split = [(p, k) for p, k in fac.items() if p % 4 == 1]
        if not split:
            continue
        base = (1, 0)
        for p, k in fac.items():
            if p % 4 == 3:
                base = gmul(base, (p ** k, 0))
            elif p == 2:
                base = gmul(base, gpow((0, 2), k))     # (1+i)^(2k) = (2i)^k
        reps = [base]
        for p, k in split:
            a, b = gaussian(p)
            new = []
            for z in reps:
                for j in range(2 * k + 1):
                    new.append(gmul(z, gmul(gpow((a, b), j), gpow((a, -b), 2 * k - j))))
            reps = new
        offs = set()
        for x, y in reps:
            x, y = abs(x), abs(y)
            assert x * x + y * y == e * e
            if x and y and x != y:
                offs.add(2 * x * y)
        if not offs:
            continue
        centres += 1
        pairs_total += len(offs)
        if len(offs) < 4:
            continue
        o = sorted(offs)
        for k, d in enumerate(o):
            for s in o[:k]:
                if d == 2 * s:
                    continue
                step_pairs += 1
                if d + s in offs and d - s in offs:
                    boards.append((e, d, s))
    print("limit", limit, "centres with an offset", centres, "(centre, offset) pairs", pairs_total,
          "step pairs tested", step_pairs, "boards", boards)


if __name__ == "__main__":
    main()
