#!/usr/bin/env python3
"""Verify the rational witness for the Gram and scalar word constraints."""

from fractions import Fraction as F
from itertools import combinations, permutations


BOARD = [
    (100, 0), (68, 69), (-55, 29),
    (34, -29), (84, 58), (7, 95),
    (83, 54), (43, 104), (23, -62),
]
METRIC = [
    (3659, (0, 0, 1, 0, 0, 1)),
    (2826, (1, 1, 0, 0, 1, 1)),
    (244, (2, 2, 0, 2, 1, 1)),
    (160, (2, 2, 0, 1, 2, 1)),
    (223, (2, 2, 0, 1, 1, 2)),
    (15, (0, 1, 0, 0, 0, 1)),
    (1641, (1, 0, 1, 1, 0, 1)),
    (4078, (1, 0, 1, 0, 1, 1)),
    (33, (1, 0, 1, 0, 0, 2)),
    (865, (1, 0, 2, 1, 1, 1)),
    (236, (0, 1, 1, 0, 1, 1)),
    (2229, (0, 1, 1, 1, 0, 1)),
    (2663, (1, 0, 0, 0, 0, 1)),
    (904, (0, 1, 2, 1, 1, 1)),
    (3442, (0, 2, 2, 2, 1, 1)),
]
GAP_PHASES = [
    (29165, 65, 77, 3, 3, 3, 3, 3),
    (12212, 3, 3, 3, 20367, 3, 1042, 3),
    (2922, 3, 3, 3, 16295, 4978, 3, 3),
    (17052, 610, 4498, 112, 3, 3, 3, 3),
    (3, 9382, 3, 9090, 3, 3, 3543, 4151),
    (3, 3, 3, 3, 8992, 5468, 3, 1509),
]


def inner(a, b):
    x, y = a
    z, w = b
    return x * z + y * w - (x * w + y * z) / 2


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def check(t):
    v = [tuple(F(a, 100) for a in xy) for xy in BOARD]
    v[0] = ((1 - 2 * t - 3 * t**2) / (1 + 3 * t**2), -4 * t / (1 + 3 * t**2))
    assert det(v[1], v[2]) != 0
    for mass, coords in METRIC:
        assert mass > 0 and sum(coords[:3]) == sum(coords[3:])

    def distance(a, b):
        return sum(F(m, 20000) * abs(z[a] - z[b]) for m, z in METRIC)

    def word(*terms):
        vector = tuple(sum(sign * v[i][k] for i, sign in terms) for k in range(2))
        return inner(vector, vector)

    h = [inner(x, x) for x in v]
    for i, hi in enumerate(h):
        assert hi == distance(i // 3, 3 + i % 3)

    slacks = []
    for a, b in combinations(range(9), 2):
        slacks.extend([word((a, 1), (b, -1)), word((a, 1), (b, 1))])

    def edge_labels(a, b):
        if a // 3 == b // 3:
            return 3 + a % 3, 3 + b % 3
        assert a % 3 == b % 3
        return a // 3, b // 3

    def detour(a, b):
        return h[a] + h[b] - distance(*edge_labels(a, b))

    gap_phase = {}
    gaps = [p for p in combinations(range(6), 2) if p[0] // 3 == p[1] // 3]
    for (a, b), record in zip(gaps, GAP_PHASES, strict=True):
        weights = [F(m, 30000) for m in record]
        d = distance(a, b)
        for i in range(3):
            x, y = (3 * a + i, 3 * b + i) if b < 3 else (3 * i + a - 3, 3 * i + b - 3)
            marginal = sum(w for mask, w in enumerate(weights) if mask & (1 << i))
            error = (d - 2 * inner(v[x], v[y])) / 3 - marginal
            if not t:
                assert error == 0
            weights[1 << i] += error
            weights[0] -= error
        assert sum(weights) == d
        assert min(weights) > 0
        gap_phase[a, b] = weights

    def joint(a, b, j, l):
        bits = (1 << j) | (1 << l)
        return sum(w for mask, w in enumerate(gap_phase[a, b]) if mask & bits == bits)

    diameters = [[], []]
    for a, b in combinations(range(9), 2):
        if a // 3 != b // 3 and a % 3 != b % 3:
            continue
        axis = int(a // 3 != b // 3)
        edge = word((a, 1), (b, -1))
        diameters[axis].append(edge)
        g = inner(v[a], v[b])
        m = distance(*edge_labels(a, b))
        slacks.extend([m - 2 * g, m + g, detour(a, b)])

        # At zero cell-depth records the three parallel bonuses are
        # three times m. These are the individual difference-word floors.
        phase_one = (m - 2 * g) / 3
        phase_other = m - phase_one
        assert phase_one > 0 and phase_other > 0
        assert edge >= 3 * phase_one
        assert h[a] + h[b] + g >= F(3, 2) * phase_other

    phase = [[] for _ in v]
    for perm in permutations(range(3)):
        packet = {3 * i + perm[i] for i in range(3)}
        for c in packet:
            a, b = sorted(packet - {c})
            g = inner(v[a], v[b])
            m = (h[c] + 2 * g) / 3
            phase[c].append(m)
            slacks.extend([
                m, h[c] - m,
                word((a, 1), (b, 1), (c, -2)) - m,
                word((a, 1), (b, 1)) - 3 * m,
                h[a] + h[b] - g - F(3, 2) * (h[c] - m),
            ])

    for i, k in combinations(range(3), 2):
        for j, l in combinations(range(3), 2):
            a, b, c, d = (3 * i + j, 3 * i + l, 3 * k + j, 3 * k + l)
            center = 3 * (3 - i - k) + 3 - j - l
            edges = ((a, b), (a, c), (b, d), (c, d))
            slacks.extend([
                sum(detour(x, y) for x, y in edges) - 2 * h[center],
                sum(word((x, 1), (y, -1)) for x, y in edges) / 2 - h[center],
            ])
            rectangle = word((a, 1), (d, 1), (b, -1), (c, -1))
            overlap = max(0, sum(phase[center]) - h[center])
            total = word((a, 1), (d, 1), (b, 1), (c, 1))
            all_overlaps = overlap + joint(i, k, j, l) + joint(3 + j, 3 + l, i, k)
            slacks.extend([rectangle, rectangle - 3 * all_overlaps, total - 3 * overlap])

    for q in map(max, diameters):
        slacks.extend([q - F(1, 2), 7 * q - max(h)])

    # Exhibit the common-kernel obstruction. At centre 0 all choices of
    # preferred sums from the two packets have nonzero Eisenstein determinant.
    units = ((1, 0), (0, 1), (-1, -1))
    a, b, c, d = (v[4], v[8], v[5], v[7])
    for i, (x, y) in enumerate(units):
        for j, (u, w) in enumerate(units):
            r, s = units[(i + j) % 3]
            determinant = (
                det(a, c) + u * det(a, d) + x * det(b, c) + r * det(b, d),
                w * det(a, d) + y * det(b, c) + s * det(b, d),
            )
            assert determinant != (0, 0)
    return min(slacks)


if __name__ == "__main__":
    margin = check(F(0))
    assert margin > F(1, 10000), margin
    assert check(F(1, 10**8)) > 0
    print(f"Rational scalar-floor witness verified. Minimum seed slack {margin}.")
