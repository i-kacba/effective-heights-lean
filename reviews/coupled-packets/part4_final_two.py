"""Referee check of the two Delta = 10 arrays that survive PART4's rectangle stage.

Uses only the referee's own Part II local screen (part2_local_check.py), not the
author's code. For each array:
  * the labels generate Z^2 and Delta = 10, no opposites, no rectangle equality;
  * every mode passing the original inert test at p = 5 is listed (formal, order
    two, flex subgroup, good model); PART4 says only the flex maps survive the
    new local tests;
  * for each passing flex map, a packet with readings (x, x, -x) mod 3 is found
    whose minority mark and one majority mark are integer multiples [m]W, [n]W of
    a common primitive W with v_5(m) = v_5(n): the equal-depth contradiction.
Usage: python3 -B part4_final_two.py
"""
from itertools import combinations, product
from math import gcd

from part2_local_check import PACKETS, Field, thetas, test_G, test_F

ARRAYS = [
    [(2, -2), (2, -2), (0, -5), (1, 0), (0, 4), (-1, -2), (0, 1), (0, 2), (-2, 6)],
    [(1, 0), (1, 0), (10, 10), (-8, -8), (0, 1), (4, 3), (-4, -4), (-2, -2), (-9, -8)],
]


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def v5(n):
    k = 0
    while n % 5 == 0:
        n //= 5
        k += 1
    return k


def additive(a, b):
    return 3 * ((2 * (a + b)) % 3) + (2 * (a - b)) % 3


def small_modes(lab, p, m):
    out = []
    for h in [(1, 0)] + [(t, 1) for t in range(m)]:
        eps = [(h[0] * x + h[1] * y) % m for x, y in lab]
        if m == 2 and any(sum(eps[i] for i in pk) % 2 for pk in PACKETS):
            continue
        if m == 3 and any((1 in [eps[i] for i in pk]) != (2 in [eps[i] for i in pk]) for pk in PACKETS):
            continue
        for a, b in thetas(p):
            th = [(a * x + b * y) % p for x, y in lab]
            good = True
            for pk in PACKETS:
                nz = [i for i in pk if eps[i]]
                if not nz:
                    good = sum(pow(th[i], 3, p) for i in pk) % p == 0
                elif len(nz) == 2:
                    good = (th[nz[0]] + th[nz[1]]) % p == 0
                else:
                    single = next(i for i in nz if [eps[j] for j in nz].count(eps[i]) == 1)
                    good = th[single] == 0
                if not good:
                    break
            if good:
                out.append((h, (a, b), eps))
    return out


def depth_conflict(lab, eps):
    for pk in PACKETS:
        if not all(eps[i] for i in pk):
            continue
        vals = [eps[i] for i in pk]
        minor = next(i for i in pk if vals.count(eps[i]) == 1)
        for major in (i for i in pk if i != minor):
            if det(lab[minor], lab[major]) == 0:
                g1, g2 = gcd(*lab[minor]), gcd(*lab[major])
                W = (lab[minor][0] // g1, lab[minor][1] // g1)
                m = g1
                n = g2 if (lab[major][0] // g2, lab[major][1] // g2) == W else -g2
                if v5(m) == v5(n):
                    return pk, minor, major, W, m, n
    return None


def main():
    F = Field(5)
    for idx, lab in enumerate(ARRAYS, 1):
        dets = [det(u, v) for u, v in combinations(lab, 2)]
        g = 0
        for d in dets:
            g = gcd(g, d)
        assert g == 1 and max(abs(d) for d in dets) == 10
        assert not any((-u[0], -u[1]) == v for u, v in combinations(lab, 2))
        M = {(a, b): lab[additive(a, b)] for a, b in product(range(3), repeat=2)}
        rect = [((a, b), (c, d)) for a, b in combinations(range(3), 2) for c, d in combinations(range(3), 2)
                if tuple(x + y for x, y in zip(M[a, c], M[b, d])) == tuple(x + y for x, y in zip(M[a, d], M[b, c]))]
        assert not rect
        print(f"array {idx}: generates Z^2, Delta = 10, no opposites, no rectangle equality")
        print("  p = 5 original inert test: formal", test_F(lab, 5), "| good model", test_G(lab, F))
        two = small_modes(lab, 5, 2)
        print("  order-two modes passing:", len(two))
        three = small_modes(lab, 5, 3)
        maps = sorted({h for h, _, _ in three})
        print("  flex maps passing (projective):", maps, "with", len(three), "(map, slope) pairs")
        for h in maps:
            eps = next(e for hh, _, e in three if hh == h)
            c = depth_conflict(lab, eps)
            assert c is not None
            pk, minor, major, W, m, n = c
            print(f"  map {h}: packet {pk}, readings {[eps[i] for i in pk]}, minority cell {minor} = [{m}]{W},"
                  f" majority cell {major} = [{n}]{W}, v5 equal -> equal depth, contradiction")


if __name__ == "__main__":
    main()
