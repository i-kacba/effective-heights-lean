"""Replay the footprint check and test primary-offset integer directions."""

import argparse
from itertools import product


OMEGA_POWERS = ((1, 0), (0, 1), (-1, -1))
ORIGIN = (0, 0)
PACKETS = (
    *(tuple(3 * i + j for j in range(3)) for i in range(3)),
    *(tuple(3 * i + j for i in range(3)) for j in range(3)),
)


def multiply(left, right):
    a, b = left
    c, d = right
    return a * c - b * d, a * d + b * c - b * d


def det(first, second):
    left = multiply(first[0], second[1])
    right = multiply(first[1], second[0])
    return left[0] - right[0], left[1] - right[1]


def norm(value):
    a, b = value
    return a * a - a * b + b * b


def matched_rows(rows, arms):
    left, right = (rows[arm] for arm in arms)
    return tuple(
        tuple((a + real * b, imag * b) for a, b in zip(left, right))
        for real, imag in OMEGA_POWERS
    )


def phase_options(rows, centre):
    row, col = (tuple(i for i in line if i != centre)
                for line in PACKETS if centre in line)
    pole = tuple((coefficient, 0) for coefficient in rows[centre])
    return tuple(
        (i, j)
        for (i, first), (j, second) in product(
            enumerate(matched_rows(rows, row)), enumerate(matched_rows(rows, col))
        )
        if first != second and det(first, second) == ORIGIN
        and norm(det(first, pole)) > 1 and norm(det(second, pole)) > 1
    )


def footprints():
    counts = {}
    for mask in product((False, True), repeat=9):
        support = {i for i in range(9) if mask[i]}
        degrees = [len(support.intersection(line)) for line in PACKETS]
        if 2 in degrees:
            continue
        full = [line for line, degree in zip(PACKETS, degrees) if degree == 3]
        if not full:
            assert max(degrees) <= 1
            kind = f"matching of size {len(support)}"
        elif len(support) == 9:
            kind = "full array"
        elif len(full) == 1:
            assert support == set(full[0]) and 1 in degrees
            kind = "single full packet"
        else:
            assert len(full) == 2 and len(set(full[0]).intersection(full[1])) == 1
            assert support == set(full[0]).union(full[1]) and 1 in degrees
            kind = "two full packets"
        counts[kind] = counts.get(kind, 0) + 1
    assert sorted(counts.values()) == [1, 1, 6, 6, 9, 9, 18]
    return counts


def fermat_points(p):
    affine = sum((x**3 + y**3 + 1) % p == 0 for x, y in product(range(p), repeat=2))
    infinity = sum((x**3 + 1) % p == 0 for x in range(p))
    return affine + infinity


def check_constants():
    ambient_dimension = 3**9 - 1
    surface_degree = 18 * 254_042
    curve_degree = 3 * 508_084
    height = (243 + 5 * ambient_dimension + 20_000) * surface_degree
    assert height + (10**6 + 162) * curve_degree < 2_100_000_000_000
    target_count = 54 * 224**2
    # log 2 < 1 and these integer powers of two bound the local norms.
    assert 2058 * 97**3 < 2**31
    assert 484 < 2**9 and 224**2 < 2**16 and 448**2 < 2**18
    assert 6 * 448**2 < 2**21
    local_allowance = 18 * 31 + 54 * (9 + 16) + 81 * 18 + 3 * 21 + 1
    assert target_count * 2_100_000_000_000 + local_allowance < 5_700_000_000_000_000_000
    assert 5 * (51 * 10**18 // 6 + 6 * 10**12) + 6 * (57 * 10**17) + 6 < 8 * 10**19
    print("Maximum number of torsion targets per direction and offset:", target_count)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entries", nargs="*", type=int, help="18 entries in packet order")
    args = parser.parse_args()
    if args.entries:
        if len(args.entries) != 18:
            parser.error("expected 18 entries")
        for e in range(9):
            print(e, phase_options(tuple(zip(args.entries[::2], args.entries[1::2])), e))
    else:
        print(footprints())
        assert fermat_points(7) == fermat_points(13) == 9
        from sector_bounds import example

        example()
        witness = ((1, 0), (0, -1), (-1, -1), (-3, -4), (4, -3),
                   (-6, -1), (-1, -6), (-7, 2), (2, 7))
        failing_centres = [e for e in range(9) if not phase_options(witness, e)]
        assert failing_centres == list(range(9))
        print("Part 4 lattice witness fails at centres:", failing_centres)
        check_constants()
