#!/usr/bin/env python3
"""Replay the small residue tables for the determinant-six exclusion."""

from itertools import combinations_with_replacement, product


P = 5
LABELS = (
    (1, 0), (0, 6), (-1, -4),
    (-1, -2), (-1, 1), (-1, -2),
    (0, -4), (1, 1), (-1, -5),
)
PACKETS = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
)


def points(b):
    return [None] + [
        (x, y) for x, y in product(range(P), repeat=2)
        if (y * y - x**3 - b) % P == 0
    ]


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
        slope = 3 * x * x * pow(2 * y, -1, P) % P
    else:
        slope = (v - y) * pow(u - x, -1, P) % P
    new_x = (slope * slope - x - u) % P
    return new_x, (slope * (x - new_x) - y) % P


def multiple(k, a):
    result = None
    for _ in range(k % 6):
        result = add(result, a)
    return result


def passes_trace(marks, b):
    rows = [(1, 0) if mark is None else (mark[1], 1) for mark in marks]
    for i, j, k in PACKETS:
        (x, a), (y, c), (z, d) = rows[i], rows[j], rows[k]
        if (x * y * d + x * z * c + y * z * a + b * a * c * d) % P:
            return False
    return True


def direct(b, subgroup):
    return {
        (u, v) for u, v in product(subgroup, repeat=2)
        if passes_trace([add(multiple(a, u), multiple(c, v)) for a, c in LABELS], b)
    }


def cyclic(b, subgroup):
    # Independently tabulate the ordinates along the chosen cyclic generators.
    # Finite triples, triples with one origin, and the all-origin triple are
    # screened separately. No call to the group operation or passes_trace.
    readings = [None if q is None else q[1] for q in subgroup]
    m = len(readings)
    allowed = set()
    for ids in combinations_with_replacement(range(m), 3):
        ys = [readings[i] for i in ids if i]
        if not ys or (
            len(ys) == 2 and sum(ys) % P == 0
        ) or (
            len(ys) == 3 and (ys[0] * sum(ys[1:]) + ys[1] * ys[2] + b) % P == 0
        ):
            allowed.add(ids)
    out = set()
    for u, v in product(range(m), repeat=2):
        indices = tuple((a * u + c * v) % m for a, c in LABELS)
        if all(tuple(sorted(indices[i] for i in line)) in allowed for line in PACKETS):
            out.add((subgroup[u], subgroup[v]))
    return out


def main():
    assert max(abs(a * d - b * c) for (a, b), (c, d) in product(LABELS, repeat=2)) == 6
    assert LABELS[1] == (0, 6) and LABELS[0] == (1, 0) and LABELS[2] == (-1, -4)
    first_two = {
        (u, v): tuple(sum((a * u + b * v)**3 for a, b in LABELS[i:i + 3]) % P
                      for i in (0, 3))
        for u, v in ((1, 0), *((a, 1) for a in range(P)))
    }
    assert (0, 0) not in first_two.values()
    print("All formal slopes (first and second packet)", first_two)

    tables = [
        ("good square", 1, [None, (2, 2), (0, 4), (4, 0), (0, 1), (2, 3)]),
        ("good nonsquare", 2, [None, (4, 1), (3, 3), (2, 0), (3, 2), (4, 4)]),
        ("bad two-torsion", 1, [None, (4, 0)]),
        ("bad flex", 1, [None, (0, 1), (0, 4)]),
    ]
    for name, b, subgroup in tables:
        expected = cyclic(b, subgroup)
        if name.startswith("good"):
            assert set(points(b)) == set(subgroup)
        assert expected == direct(b, subgroup)
        for u, v in expected - {(None, None)}:
            assert u is not None and u[0] != 0
            assert add(v, v) is None
        print(name, [(u, v) for u, v in product(subgroup, repeat=2) if (u, v) in expected])


if __name__ == "__main__":
    main()
