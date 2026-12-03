"""Independent completeness and soundness control for exotic/wildcard/grid_search.py.

Pure Python 3.  Run from this folder: nice -n 19 python3 -B search_control.py [R]

Brute force: every ordered primitive positive additive 3x3 grid of integral cubes with roots <= R
(repetitions allowed; no rational grid of nine distinct cubes is known) and D != 0.  Grids are grouped
by sextic class d; for each class the list of their marks on y^2 = x^3 + 16d (s > 0 normalisation),
their negatives and some chord sums is handed to the wildcard search.  Checked: every brute-force grid
of the class is returned (completeness), and every returned grid is a genuine positive additive grid
whose nine marks are in the list (soundness).  Marks are computed here from their definition.
"""

import importlib.util
import sys
from fractions import Fraction
from itertools import product
from math import gcd, prod
from pathlib import Path

sys.dont_write_bytecode = True
SRC = Path(__file__).resolve().parents[2] / "exotic" / "wildcard" / "grid_search.py"
spec = importlib.util.spec_from_file_location("wildcard_grid_search", SRC)
gs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gs)

CELLS = list(product(range(3), repeat=2))


def discriminant(M):
    P = [M[i][0] for i in range(3)]
    Q = [M[0][0] - M[0][j] for j in range(3)]
    e2 = lambda v: v[0] * v[1] + v[0] * v[2] + v[1] * v[2]
    S = sum(P) - sum(Q)
    return (e2(P) - e2(Q)) ** 2 - 4 * S * (prod(P) - prod(Q))


def sextic_class(D):
    s, k = 1, 2
    while k**6 <= abs(D):
        while D % k**6 == 0:
            D //= k**6
            s *= k
        k += 1
    return D, s


def marks(roots, s):
    M = [[r**3 for r in row] for row in roots]
    S = sum(M[i][i] for i in range(3))
    out = []
    for i, j in CELLS:
        u = prod(roots[i][k] for k in range(3) if k != j) * prod(roots[k][j] for k in range(3) if k != i)
        r = [M[i][k] for k in range(3) if k != j]
        c = [M[k][j] for k in range(3) if k != i]
        L = r[0] * r[1] + c[0] * c[1] - S * M[i][j]
        out.append((Fraction(4 * u, s**2), Fraction(4 * L, s**3)))
    return out


def enumerate_grids(R):
    cube = {k**3: k for k in range(1, R + 1)}
    found = []
    for row0 in product(range(1, R + 1), repeat=3):
        rows = []
        for c in range(1, R + 1):
            g = c**3 - row0[0] ** 3
            r1, r2 = cube.get(row0[1] ** 3 + g), cube.get(row0[2] ** 3 + g)
            if r1 and r2:
                rows.append((c, r1, r2))
        for row1, row2 in product(rows, repeat=2):
            grid = (row0, row1, row2)
            if gcd(*row0, *row1, *row2) != 1:
                continue
            D = discriminant([[x**3 for x in row] for row in grid])
            if D:
                found.append((grid, D))
    return found


def main():
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    grids = enumerate_grids(R)
    classes = {}
    for grid, D in grids:
        d, s = sextic_class(D)
        pts = marks(grid, s)
        for x, y in pts:
            assert y * y == x**3 + 16 * d
        classes.setdefault(d, []).append((grid, pts))
    print(f"R={R}: {len(grids)} ordered primitive positive grids with D != 0 in {len(classes)} classes")
    shape = {}
    for grid, _ in grids:
        key = (len({x for row in grid for x in row}), len(set(grid)), len(set(zip(*grid))))
        shape[key] = shape.get(key, 0) + 1
    print("  (distinct roots, distinct rows, distinct columns):", dict(sorted(shape.items())))
    assert all(k[0] < 9 for k in shape)
    total_out = extra = 0
    for d, members in sorted(classes.items()):
        points = {p for _, pts in members for p in pts}
        base = sorted(points)
        points |= {(x, -y) for x, y in base}
        for k in range(min(len(base), 6)):  # chord sums as decoys
            q = gs.add(base[k], base[-1 - k])
            if q is not None:
                points.add(q)
        points.add(None)
        out = set(gs.grids(d, list(points), require_distinct=False))
        expected = {grid for grid, _ in members}
        assert expected <= out, (d, expected - out)
        for grid in out - expected:
            extra += 1
            roots = [x for row in grid for x in row]
            assert min(roots) > 0 and gcd(*roots) == 1
            M = [[x**3 for x in row] for row in grid]
            assert all(M[i][j] - M[i][0] == M[0][j] - M[0][0] for i, j in CELLS)
            D = discriminant(M)
            dd, s = sextic_class(D)
            assert dd == d and set(marks(grid, s)) <= points
        assert not set(gs.grids(d, list(points)))  # no grid of nine distinct roots
        total_out += len(out)
    print(f"PASS: every brute-force grid recovered in its class; {total_out} grids returned, "
          f"{extra} beyond the box (each verified as a genuine grid with listed marks); "
          "the distinct filter returns nothing")


if __name__ == "__main__":
    main()
