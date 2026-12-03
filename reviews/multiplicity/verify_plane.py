"""Recompute the contact and arrangement certificates on a different rational plane."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import gcd, lcm

LABELS = ((1, 0, 0), (0, 1, 1), (2, 3, -1), (0, 0, 0),
          (-7, 2, 1), (4, -4, 9))
EDGES = tuple(combinations(range(6), 2))
CELLS = tuple(product(range(3), range(3, 6)))
LINES = {edge: tuple(a - b for a, b in zip(*(LABELS[i] for i in edge)))
         for edge in EDGES}
EDGE_BIT = {edge: 1 << i for i, edge in enumerate(EDGES)}


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def cross(left, right):
    a, b, c = left
    d, e, f = right
    return (b * f - c * e, c * d - a * f, a * e - b * d)


def primitive(row):
    divisor = gcd(*row)
    return [value // divisor for value in row] if divisor else row


def rank(rows):
    basis = []
    for row in rows:
        integer_scale = lcm(*(Fraction(value).denominator for value in row))
        row = primitive([int(value * integer_scale) for value in row])
        for pivot, other in basis:
            if row[pivot]:
                row = primitive([other[pivot] * a - row[pivot] * b
                                 for a, b in zip(row, other)])
        if any(row):
            pivot = next(i for i, value in enumerate(row) if value)
            basis.append((pivot, row))
    return len(basis)


def arms(cell):
    row, col = cell
    return ([(row, j) for j in range(3, 6) if j != col]
            + [(i, col) for i in range(3) if i != row])


def check_arrangement():
    for edge, other in combinations(EDGES, 2):
        point = cross(LINES[edge], LINES[other])
        assert any(point)
        labels = sorted(set(edge + other))
        expected = set(combinations(labels, 2)) if len(labels) == 3 else {edge, other}
        assert {candidate for candidate in EDGES if dot(LINES[candidate], point) == 0} == expected


def conic_rows(cell):
    line = LINES[cell]
    pivot = next(i for i, value in enumerate(line) if value)
    chart = [i for i in range(3) if i != pivot]
    for first, second in (chart, chart[::-1]):
        # On the line, set X_second=1 and X_first=t. Each coordinate is s*t+u.
        coords = [(0, 0)] * 3
        coords[first] = (1, 0)
        coords[second] = (0, 1)
        coords[pivot] = tuple(Fraction(-line[i], line[pivot]) for i in (first, second))

        def multiply(left, right):
            a, b = left
            c, d = right
            return a * c, a * d + b * c, b * d

        slopes, constants = zip(*coords)
        restrictions = [(dot(LINES[arm], slopes), dot(LINES[arm], constants))
                        for arm in arms(cell)]
        a, b, c, d = restrictions
        leading, linear, constant = (x - y for x, y in zip(multiply(a, b), multiply(c, d)))
        if leading:
            break
    assert leading and linear**2 - 4 * leading * constant
    # Evaluate in Q[t]/(leading*t^2 + linear*t + constant).
    remainders = []
    for i, j in combinations_with_replacement(range(3), 2):
        a, b, c = multiply(coords[i], coords[j])
        remainders.append((leading * b - linear * a, leading * c - constant * a))
    return tuple(zip(*remainders))


def check_contacts():
    for cell, other in combinations(CELLS, 2):
        point = cross(LINES[cell], LINES[other])
        a, b, c, d = [dot(LINES[arm], point) for arm in arms(cell)]
        assert a * b != c * d
    rows = {cell: conic_rows(cell) for cell in CELLS}
    counts = Counter()
    defective = set()
    for tetrad in combinations(CELLS, 4):
        dimension = rank(row for cell in tetrad for row in rows[cell])
        counts[dimension] += 1
        if dimension < 6:
            defective.add(frozenset(tetrad))
    assert counts == {5: 9, 6: 117}
    assert defective == {frozenset(arms(cell)) for cell in CELLS}
    print("Rational-plane conic ranks:", dict(sorted(counts.items())))


def clique(vertices):
    return sum(EDGE_BIT[edge] for edge in combinations(vertices, 2))


TRIPLES = {clique(vertices): primitive(cross(LINES[vertices[:2]], LINES[vertices[1:]]))
           for vertices in combinations(range(6), 3)}


@cache
def defect(selected, degree):
    if degree < 0:
        return len(selected)
    rows = ([x**i * y**j * z**(degree - i - j)
             for i in range(degree + 1) for j in range(degree - i + 1)]
            for x, y, z in (TRIPLES[key] for key in selected))
    return len(selected) - rank(rows)


def check_gap_covers():
    expected = {clique(vertices) for size in (3, 4)
                for vertices in combinations(range(6), size)}
    defects = set()
    for heavy in range(1 << len(EDGES)):
        selected = tuple(mask for mask in TRIPLES if heavy & mask == mask)
        if not selected:
            continue
        least_degree = (2 * heavy.bit_count() + 2) // 3 - 3
        value = defect(selected, least_degree)
        if value:
            assert heavy in expected and value == 1
            assert defect(selected, least_degree + 1) == 0
            defects.add(heavy)
    assert defects == expected
    cells = sum(EDGE_BIT[edge] for edge in CELLS)
    gaps = [((0, 1),), ((0, 1), (1, 2)), tuple(combinations(range(3), 2)),
            tuple(edge for edge in EDGES if edge not in CELLS)]
    counts = []
    for included in gaps:
        allowed = cells | sum(EDGE_BIT[edge] for edge in included)
        counts.append(sum(heavy & allowed == heavy for heavy in defects))
    assert counts == [3, 6, 13, 35]
    print("Rational-plane gap bounds:", counts)


if __name__ == "__main__":
    check_arrangement()
    check_contacts()
    check_gap_covers()
