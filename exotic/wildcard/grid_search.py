"""Enumerate positive additive cube grids from a list of rational cell marks."""

import argparse
import json
from fractions import Fraction
from itertools import permutations, product
from math import gcd, isqrt, lcm, prod

PERMUTATIONS = list(permutations(range(3)))
EVEN = [
    p for p in PERMUTATIONS
    if sum(p[i] > p[j] for i, j in ((0, 1), (0, 2), (1, 2))) % 2 == 0
]
ODD = [p for p in PERMUTATIONS if p not in EVEN]
INTERSECTIONS = [
    next((i, p[i]) for i in range(3) if p[i] == q[i])
    for p in EVEN
    for q in ODD
]


def add(left, right):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    z, w = right
    if x == z and y == -w:
        return None
    slope = (3 * x * x) / (2 * y) if left == right else (w - y) / (z - x)
    result_x = slope * slope - x - z
    return result_x, slope * (x - result_x) - y


def parse_point(point):
    if point is None:
        return None
    x, y = point
    return Fraction(x), Fraction(y)


def read_points(data):
    d = data["d"]
    if not isinstance(d, int) or d == 0:
        raise ValueError("d must be a nonzero integer")

    def checked(point):
        point = parse_point(point)
        if point is not None:
            x, y = point
            if y * y != x**3 + 16 * d:
                raise ValueError("input point is off the curve")
        return point

    if "points" in data:
        return d, [checked(point) for point in data["points"]]

    basis = [checked(point) for point in data["basis"]]
    bounds = data["bounds"]
    if len(basis) != len(bounds) or any(t is None for t in basis):
        raise ValueError("supply one bound per finite basis point")
    if any(not isinstance(bound, int) or bound < 0 for bound in bounds):
        raise ValueError("coefficient bounds must be nonnegative integers")
    torsion = [checked(point) for point in data.get("torsion", [None])]
    multiples = []
    for point, bound in zip(basis, bounds):
        positive = [None]
        for _ in range(bound):
            positive.append(add(positive[-1], point))
        negatives = [(x, -y) for x, y in positive[:0:-1]]
        multiples.append(negatives + positive)
    points = []
    for point, *terms in product(torsion, *multiples):
        for term in terms:
            point = add(point, term)
        points.append(point)
    return d, points


def square_root(value):
    if value <= 0:
        return None
    n, d = isqrt(value.numerator), isqrt(value.denominator)
    if n * n == value.numerator and d * d == value.denominator:
        return Fraction(n, d)
    return None


def raw_marks(roots):
    values = [[root**3 for root in row] for row in roots]
    magic_sum = sum(values[i][i] for i in range(3))
    marks = []
    for i, j in product(range(3), repeat=2):
        horizontal = [roots[i][k] for k in range(3) if k != j]
        vertical = [roots[k][j] for k in range(3) if k != i]
        u = prod(horizontal) * prod(vertical)
        L = prod(horizontal)**3 + prod(vertical)**3 - magic_sum * values[i][j]
        marks.append((4 * u, 4 * L))
    return marks


def reconstruct(d, ordinates, abscissae, require_distinct):
    points = [None] * 9
    for (i, j), y in zip(INTERSECTIONS, ordinates):
        points[3 * i + j] = abscissae[y], y
    u = [x / 4 for x, _ in points]
    row_products = [prod(u[i : i + 3]) for i in (0, 3, 6)]
    col_products = [prod(u[j::3]) for j in range(3)]
    recovery = [
        row_products[i] * col_products[j] / u[3 * i + j]
        for i, j in product(range(3), repeat=2)
    ]
    ratios = [square_root(b / recovery[0]) for b in recovery]
    if None in ratios:
        return None
    denominator = lcm(*(r.denominator for r in ratios))
    roots = [int(r * denominator) for r in ratios]
    divisor = gcd(*roots)
    roots = [r // divisor for r in roots]
    if require_distinct and len(set(roots)) != 9:
        return None
    values = [r**3 for r in roots]
    if any(values[3 * i + j] != values[3 * i] + values[j] - values[0]
           for i, j in product((1, 2), repeat=2)):
        return None
    grid = tuple(tuple(roots[i : i + 3]) for i in (0, 3, 6))
    original = raw_marks(grid)
    s = square_root(original[0][0] / points[0][0])
    if s is None:
        return None
    if any((x / s**2, y / s**3) != point for (x, y), point in zip(original, points)):
        return None
    if original[0][1]**2 - original[0][0]**3 != 16 * d * s**6:
        return None
    return grid


def grids(d, points, *, require_distinct=True):
    abscissae = {
        Fraction(y): Fraction(x)
        for x, y in (point for point in points if point is not None)
        if x > 0
    }

    def complete(y, z):
        if y + z:
            w = (-16 * d - y * z) / (y + z)
            if w in abscissae:
                return w
        return None

    for a, b in product(abscissae, repeat=2):
        c = complete(a, b)
        if c is None:
            continue
        for e in abscissae:
            g = complete(a, e)
            if g is None:
                continue
            for f in abscissae:
                h, i = complete(e, f), complete(b, f)
                if h is None or i is None:
                    continue
                j = complete(g, i)
                if j is None or j != complete(c, h):
                    continue
                grid = reconstruct(d, (a, b, c, e, f, h, g, i, j), abscissae, require_distinct)
                if grid is not None:
                    yield grid


def self_test():
    # 1^3 + 12^3 = 9^3 + 10^3. A repeated row and column make an exact control.
    grid = ((1, 9, 9), (10, 12, 12), (10, 12, 12))
    points = raw_marks(grid)
    d = (points[0][1]**2 - points[0][0]**3) // 16
    candidates = set(grids(d, points, require_distinct=False))
    assert grid in candidates and not set(grids(d, points))
    rescaled = [(4 * x, 8 * y) for x, y in points]
    assert candidates == set(grids(64 * d, rescaled, require_distinct=False))
    # On y^2 = x^3 + 16, (0, 4) and its negative complete the order-three subgroup.
    assert read_points({"d": 1, "basis": [[0, 4]], "bounds": [2]})[1] == [
        (0, 4), (0, -4), None, (0, 4), (0, -4)
    ]
    print(f"PASS: {len(candidates)} ordered repeated-cell controls; no distinct control")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=argparse.FileType())
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    elif args.input:
        d, points = read_points(json.load(args.input))
        for grid in grids(d, points):
            print(json.dumps(grid))
    else:
        parser.error("provide a JSON file or --self-test")


if __name__ == "__main__":
    main()
