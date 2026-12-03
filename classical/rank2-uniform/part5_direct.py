#!/usr/bin/env python3
"""Verify the Part V cuts from the curve equation and the packet trace."""

from ast import literal_eval
from itertools import product
from pathlib import Path


P = 5
LINES = [tuple(3 * i + j for j in range(3)) for i in range(3)]
LINES += [tuple(3 * i + j for i in range(3)) for j in range(3)]
DIRECTIONS = [(a, 1) for a in range(P)] + [(1, 0)]


def points(b):
    return [None] + [(x, y) for x, y in product(range(P), repeat=2)
                     if (x**3 + b - y**2) % P == 0]


def add(a, b):
    if a is None:
        return b
    if b is None:
        return a
    x, y = a
    u, v = b
    if x == u:
        if (y + v) % P == 0:
            return None
        numerator, denominator = 3 * x**2, 2 * y
    else:
        numerator, denominator = v - y, u - x
    m = numerator * pow(denominator, -1, P) % P
    w = (m**2 - x - u) % P
    return w, (m * (x - w) - y) % P


def multiple(k, a):
    out = None
    for _ in range(k % 6):
        out = add(out, a)
    return out


def trace(marks, b):
    (y, a), (z, c), (w, d) = [(1, 0) if m is None else (m[1], 1) for m in marks]
    return y * z * d + y * w * c + z * w * a + b * a * c * d


def readings(board, a, b):
    return [add(multiple(m, a), multiple(n, b)) for m, n in board]


def value(v, s):
    return v[0] * s[0] + v[1] * s[1]


def multiply(a, b):
    return [sum(a[i] * b[j - i] for i in range(j + 1)) for j in range(4)]


def jets(centres, linear, line):
    ys, zs = [], []
    for i in line:
        u = linear[i]
        if centres[i] is None:
            ys.append((1, 0, 0, 0))
            zs.append((0, 0, 0, -u**3))
        else:
            x, y = centres[i]
            ys.append((y, 3 * x**2 * u, 6 * x * y * u**2, (4 * y**2 + 6 * x**3) * u**3))
            zs.append((1, 0, 0, 0))
    terms = [multiply(multiply(ys[i - 1], ys[i - 2]), zs[i]) for i in range(3)]
    terms.append(multiply(multiply(zs[0], zs[1]), zs[2]))
    return tuple(map(sum, zip(*terms)))


def jet_excluded(board, centres):
    def packet_jets(s):
        return [jets(centres, [value(v, s) for v in board], line) for line in LINES]

    ux, uy, uxy = [packet_jets(s) for s in ((1, 0), (0, 1), (1, 1))]
    assert all(row[0] == 0 for row in ux)
    for s in DIRECTIONS:
        coeff = packet_jets(s)
        if any(row[1] % P for row in coeff):
            continue
        cubic_rows = []
        for i, row in enumerate(coeff):
            if ux[i][2] == uy[i][2] == uxy[i][2] == 0:
                cubic_rows.append((ux[i][1], uy[i][1], row[3]))
        # A higher digit could supply a linear correction. Check consistency
        # only when the linear image has the same rank over Q and F_5.
        minor = [a * d - b * c for a, b, _ in cubic_rows for c, d, _ in cubic_rows]
        if any(minor) or (not any((a % P or b % P) for a, b, _ in cubic_rows)
                          and any((a or b) for a, b, _ in cubic_rows)):
            return False
        if any(all((a * u + b * v + c) % P == 0 for a, b, c in cubic_rows)
               for u, v in product(range(P), repeat=2)):
            return False
    return True


def flex_excluded(board, centres, ramified):
    if jet_excluded(board, centres):
        return True
    for axis in (0, 1):
        constraints = []
        for line in LINES:
            if any(centres[i] is None for i in line):
                break
            minority = next(i for i in line if sum(centres[j] == centres[i] for j in line) == 1)
            a, b = [j for j in line if j != minority]
            m = board[minority]
            c, d = board[a][1 - axis], board[b][1 - axis]
            if m[1 - axis] or c * d % P == 0:
                break
            constraints.append((m[axis], 2 * centres[minority][1] * (c * d)**3))
        else:
            if ramified:
                return True
            if any(a % P for a, _ in constraints):
                return all(any(((a * t)**3 - b) % P for a, b in constraints)
                           for t in range(P))
    return False


def verify(index, board):
    good_centres = {None: None, (4, 0): (-1, 0), (0, 1): (0, 1), (0, 4): (0, -1),
                    (2, 2): (2, -3), (2, 3): (2, 3)}
    for b in (1, 2):
        field_points = points(b)
        small_two = [q for q in field_points if add(q, q) is None]
        small_flex = [q for q in field_points if q is None or q[0] == 0]
        for mode, domain in (("good", field_points), ("inertia two", small_two),
                             ("inertia three", small_flex)):
            for a, c in product(domain, repeat=2):
                marks = readings(board, a, c)
                if any(trace([marks[i] for i in line], b) % P for line in LINES):
                    continue
                if all(q in small_two for q in marks):
                    assert jet_excluded(board, [None if q is None else (-1, 0) for q in marks])
                elif all(q in small_flex for q in marks):
                    assert flex_excluded(board, [good_centres[q] for q in marks], mode != "good")
                elif b == 1:
                    assert jet_excluded(board, [good_centres[q] for q in marks])
                else:
                    assert index == 447
                    assert board[:3] == ((1, 0), (-6, 6), (1, -2))
                    assert marks[0][0] and marks[2][0] and marks[1] is None
                    assert add(multiple(2, a), multiple(-2, c)) is None


if __name__ == "__main__":
    inputs = Path(__file__).with_name("part5_inputs.txt")
    ids = (20, 21, 25, 31, 32, 173, 174, 242, 243, 244, 271, 274, 294, 336, 371,
           *range(385, 404), 442, 446, 447)
    lines = [line.split(maxsplit=1) for line in inputs.read_text().splitlines()]
    assert tuple(int(i) for i, _ in lines) == ids
    for i, raw in lines:
        verify(int(i), literal_eval(raw))
    print(len(ids), "direct Q_5 exclusions")
