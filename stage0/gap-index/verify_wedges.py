"""Exact quotient-rank certificates for the Fermat and Heron coordinates."""

from collections import Counter
from itertools import combinations
from math import prod


PRIME = 1_000_003
VERTICES = range(6)
EDGES = tuple(combinations(VERTICES, 2))
PIVOT = (0, 3)
EDGE_INDEX = {e: k for k, e in enumerate(e for e in EDGES if e != PIVOT)}
POINT = (1, 418790, 914039, 0, 818133, 526924)


def char_mask(edges):
    return sum(1 << EDGE_INDEX[e] for e in edges if e != PIVOT)


def multiply(*factors):
    value = prod(f[0] for f in factors)
    gradient = tuple(
        sum(f[1][k] * prod(g[0] for j, g in enumerate(factors) if i != j)
            for i, f in enumerate(factors))
        for k in range(4)
    )
    return value, gradient


def combine(left, right, coefficient=1):
    return left[0] + coefficient * right[0], tuple(
        a + coefficient * b for a, b in zip(left[1], right[1])
    )


def wedge_ratio(numerator, denominator):
    return tuple(denominator[0] * a - numerator[0] * b
                 for a, b in zip(numerator[1], denominator[1]))


def coordinates(point):
    gradient = {v: tuple(int(v == k) for k in (1, 2, 4, 5)) for v in VERTICES}
    difference = {
        (u, v): (point[u] - point[v],
                 tuple(a - b for a, b in zip(gradient[u], gradient[v])))
        for u, v in EDGES
    }
    zero = (0, (0, 0, 0, 0))
    s = zero
    for u in range(3):
        s = combine(s, difference[u, u + 3])

    heron = {}
    disc = None
    for i in range(3):
        for j in range(3, 6):
            row = tuple((i, k) for k in range(3, 6) if k != j)
            col = tuple((k, j) for k in range(3) if k != i)
            b = multiply(*(difference[e] for e in row))
            e = multiply(*(difference[e] for e in col))
            ordinate = combine(combine(b, e), multiply(s, difference[i, j]), -1)
            cell_disc = combine(multiply(ordinate, ordinate), multiply(b, e), -4)
            if disc is None:
                disc = cell_disc
            assert disc == cell_disc
            column = wedge_ratio(ordinate, disc)
            column = tuple(a + disc[0] * b for a, b in zip(column, ordinate[1]))
            heron['H', (i, j)] = (char_mask(row + col), column, 1)
    assert disc[0] % PRIME and all(v[0] % PRIME for v in difference.values())

    mixed_heron = {}
    for i, j in EDGES:
        if (i < 3) != (j < 3):
            continue
        incident_i = tuple((i, k) if i < 3 else (k, i)
                           for k in (range(3, 6) if i < 3 else range(3)))
        incident_j = tuple((j, k) if j < 3 else (k, j)
                           for k in (range(3, 6) if j < 3 else range(3)))
        first = multiply(*(difference[e] for e in incident_i))
        second = multiply(*(difference[e] for e in incident_j))
        gap_square = multiply(difference[i, j], difference[i, j])
        ordinate = combine(combine(first, second), multiply(s, gap_square), -1)
        gap_disc = multiply(disc, gap_square)
        assert gap_disc == combine(multiply(ordinate, ordinate), multiply(first, second), -4)
        column = wedge_ratio(ordinate, gap_disc)
        column = tuple(a + gap_disc[0] * b for a, b in zip(column, ordinate[1]))
        mixed_heron['M', (i, j)] = (char_mask(incident_i + incident_j + ((i, j),)), column, 1)

    pencils = {}
    for a, b, c in combinations(VERTICES, 3):
        edges = ((a, b), (a, c), (b, c))
        pencils['T', (a, b, c)] = (
            char_mask(edges), wedge_ratio(difference[a, b], difference[a, c]), 0)
    for a, b, c, d in combinations(VERTICES, 4):
        numerator = multiply(difference[a, b], difference[c, d])
        denominator = multiply(difference[a, c], difference[b, d])
        pencils['C', (a, b, c, d)] = (
            char_mask(combinations((a, b, c, d), 2)), wedge_ratio(numerator, denominator), 0)
    return pencils, heron, mixed_heron


def character_sum(characters):
    ones = twos = sextic = 0
    for char, _, exponent in characters:
        ones, twos = (ones & ~char) | (char & ~(ones | twos)), (twos & ~char) | (ones & char)
        sextic += exponent
    return ones, twos, sextic % 6


def full_rank(columns):
    rows = [list(col) for col in columns]
    for j in range(4):
        pivot = next((i for i in range(j, 4) if rows[i][j] % PRIME), None)
        if pivot is None:
            return False
        rows[j], rows[pivot] = rows[pivot], rows[j]
        inv = pow(rows[j][j], -1, PRIME)
        for i in range(j + 1, 4):
            coefficient = rows[i][j] * inv % PRIME
            for k in range(j + 1, 4):
                rows[i][k] = (rows[i][k] - coefficient * rows[j][k]) % PRIME
    return True


def wedge_certificate(coords, target):
    assert len({(mask, exponent) for mask, _, exponent in coords}) == len(coords)
    items = list(combinations(range(len(coords)), 4))
    weights = [character_sum(coords[i] for i in item) for item in items]
    counts = Counter(weights)
    good = set()
    for item, weight in zip(items, weights):
        if counts[weight] == 1 and full_rank(coords[i][1] for i in item):
            good.add(item)

    # Surviving prefixes are exactly the sets with no usable quartet.
    survivors = [0] * (target + 1)
    examples = {}

    def recurse(prefix, start):
        size = len(prefix)
        survivors[size] += 1
        examples[size] = prefix
        if size == target:
            return
        triples = tuple(combinations(prefix, 3))
        for i in range(start, len(coords)):
            if all(triple + (i,) not in good for triple in triples):
                recurse(prefix + (i,), i + 1)

    recurse((), 0)
    return len(good), survivors, examples.get(target)


def embeddings():
    pencils, heron, mixed_heron = coordinates(POINT)
    gaps = [(0, 1), (1, 2), (0, 2)]

    def supported(mixed_gaps):
        return {key: column for key, column in pencils.items()
                if all((e[0] < 3) != (e[1] < 3) or e in mixed_gaps
                       for e in combinations(key[1], 2))}

    mixed = {name: col for name, col in pencils.items()
             if name[0] == 'T' and name[1] not in ((0, 1, 2), (3, 4, 5))}
    triangles = {name: col for name, col in pencils.items() if name[0] == 'T'}
    return {
        'gaps18': (mixed, 10),
        'joint27': (mixed | heron, 10),
        'triangles20': (triangles, 11),
        'pencils35': (pencils, 16),
        'joint44': (pencils | heron, 16),
        'joint33': (mixed | heron | mixed_heron, 10),
        'joint50': (pencils | heron | mixed_heron, 16),
        'two_gaps6': (supported(gaps[:2]), 5),
        'axis13': (supported(gaps), 10),
    }


if __name__ == '__main__':
    import sys

    expected = {'joint33': 29979, 'joint44': 112554, 'joint50': 172689}
    for name, (coords, target) in embeddings().items():
        if sys.argv[1:] and name not in sys.argv[1:]:
            continue
        count, survivors, example = wedge_certificate(tuple(coords.values()), target)
        print(name, len(coords), target, count, survivors, flush=True)
        if example:
            print('  surviving set:', tuple(list(coords)[i] for i in example), flush=True)
        assert survivors[-1] == 0
        if name in expected:
            assert count == expected[name]
