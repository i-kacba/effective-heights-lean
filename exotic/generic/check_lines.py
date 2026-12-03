"""Certify that a value line through a positive distinct grid has at least four zeros."""
from fractions import Fraction
from itertools import permutations, product
from math import gcd, lcm


def primitive(row):
    divisor = gcd(*row) or 1
    return tuple(value // divisor for value in row)


def null_coordinates(rows):
    """The nine coordinate functionals on the solution space, in a free basis."""
    matrix = [[Fraction(x) for x in row] for row in rows]
    pivots = []
    for col in range(9):
        r = len(pivots)
        index = next((i for i in range(r, len(rows)) if matrix[i][col]), None)
        if index is None:
            continue
        matrix[r], matrix[index] = matrix[index], matrix[r]
        pivot = matrix[r][col]
        matrix[r] = [x / pivot for x in matrix[r]]
        for i, row in enumerate(matrix):
            if i != r and row[col]:
                matrix[i] = [x - row[col] * y for x, y in zip(row, matrix[r])]
        pivots.append(col)
    free = [j for j in range(9) if j not in pivots]
    coords = []
    for j in range(9):
        if j in free:
            coords.append(tuple(int(f == j) for f in free))
        else:
            coords.append(tuple(-matrix[pivots.index(j)][f] for f in free))
    return coords


def positive_feasible(coords):
    """Fourier–Motzkin for strict homogeneous inequalities row.x > 0."""
    rows = set()
    for row in coords:
        denominator = lcm(*(x.denominator for x in row))
        rows.add(primitive(tuple(int(x * denominator) for x in row)))
    while rows:
        if any(not any(row) for row in rows):
            return False
        pos = [r for r in rows if r[-1] > 0]
        neg = [r for r in rows if r[-1] < 0]
        reduced = {r[:-1] for r in rows if r[-1] == 0}
        for a in pos:
            for b in neg:
                reduced.add(primitive(tuple(a[-1]*y - b[-1]*x
                                            for x, y in zip(a[:-1], b[:-1]))))
        rows = reduced
    return True


def check(labels):
    directions = ((1, 0), (0, 1), (1, 1))
    rows = []
    for i, j in product((1, 2), repeat=2):
        for coord in (0, 1):
            row = [0] * 9
            for e, sign in ((0, 1), (3*i+j, 1), (3*i, -1), (j, -1)):
                row[e] = sign * directions[labels[e]][coord]
            rows.append(row)
    coords = null_coordinates(rows)
    if any(labels[i] == labels[j] and coords[i] == coords[j]
           for i in range(9) for j in range(i)):
        return "forced equal entries"
    if not positive_feasible(coords):
        return "no strictly positive coefficients"
    raise AssertionError(("surviving support", labels, coords))


def masks():
    perm = list(permutations(range(3)))
    for rs, cs in product(perm, repeat=2):
        yield tuple(3*i+j for i in rs for j in cs)
        yield tuple(3*j+i for i in rs for j in cs)


if __name__ == "__main__":
    from collections import Counter
    symmetries = list(masks())
    for n in (2, 3):
        seen, counts = set(), Counter()
        for labels in product(range(n), repeat=9):
            if len(set(labels)) != n or labels in seen:
                continue
            counts[check(labels)] += 1
            for mask in symmetries:
                other = tuple(labels[i] for i in mask)
                seen.add(other)
                seen.add(tuple(1-x if x < 2 else x for x in other))
        print(n, "directions:", len(seen), "labelings;", dict(counts))

