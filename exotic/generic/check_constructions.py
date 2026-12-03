"""Exact controls for graphic flats, the Gaussian quartic and the Hermitian grids."""
from collections import Counter
from itertools import product
from math import comb


def flat_counts():
    edges = list(product(range(3), range(3, 6)))
    flats = {}
    for mask in range(1 << len(edges)):
        labels = list(range(6))
        for i, (a, b) in enumerate(edges):
            if mask & (1 << i):
                old, new = labels[b], labels[a]
                labels = [new if label == old else label for label in labels]
        blocks = tuple(sorted({tuple(j for j in range(6) if labels[j] == x)
                               for x in labels}))
        simple = {tuple(sorted((labels[a], labels[b]))) for a, b in edges
                  if labels[a] != labels[b]}
        vanished = sum(labels[a] == labels[b] for a, b in edges)
        if len(blocks) > 1:
            flats[blocks] = (len(blocks) - 2, vanished, len(simple))
    counts = Counter(flats.values())
    for key in sorted(counts, reverse=True):
        print("dimension, vanished cells, remaining hyperplanes:", key, "count", counts[key])


def gaussian_cube(a, b):
    return (a*a*a - 3*a*b*b, 3*a*a*b - b*b*b)


def assert_rectangles(values, p=None):
    for i, j in product((1, 2), repeat=2):
        for coord in (0, 1):
            delta = (values[0][0][coord] + values[i][j][coord]
                     - values[i][0][coord] - values[0][j][coord])
            assert (delta % p if p else delta) == 0


def gaussian_quartic():
    # Rectangle polynomials have degree at most twelve.
    for t in range(13):
        s = 1 + t + t*t
        a, b = s - 3*(1+t), s - 3*t*(1+t)
        v = (a, b, -a-b)
        roots = [[(2*s*s-y*y, 0) for y in v],
                 [(s*s, s*y) for y in v], [(s*s, -s*y) for y in v]]
        cubes = [[gaussian_cube(x, y) for x, y in row] for row in roots]
        assert_rectangles(cubes)
        if t == 2:
            distinct = set(x for row in cubes for x in row)
            assert len(distinct) == 9 and (0, 0) not in distinct
    print("Gaussian quartic: all four identities and distinctness certified")


def f25_mul(x, y):
    a, b = x
    c, d = y
    return ((a*c + 2*b*d) % 5, (a*d + b*c) % 5)


def shifted_power(n, shift):
    # Coefficients in descending powers of T, in F5[theta]/(theta^2-2).
    coeffs, power = [], (1, 0)
    for k in range(n + 1):
        coeffs.append(f25_mul((comb(n, k) % 5, 0), power))
        power = f25_mul(power, shift)
    return coeffs


def hermitian():
    for q in (5, 125):
        degree = (q + 1) // 3
        # The cube of (T + shift)^degree is its (q+1)th power.
        values = [[shifted_power(3*degree, (i, j)) for j in range(3)] for i in range(3)]
        for k in range(q + 2):
            assert_rectangles([[poly[k] for poly in row] for row in values], p=5)
        assert len({tuple(poly) for row in values for poly in row}) == 9
        print("F25: root degree", degree, "verified in the polynomial ring")


if __name__ == "__main__":
    flat_counts()
    gaussian_quartic()
    hermitian()

