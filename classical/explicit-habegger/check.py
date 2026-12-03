"""Exact graph, Eisenstein-minor and rational-constant checks."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, log


EDGES = tuple((u, v) for u in range(3) for v in range(3, 6))
SLOTS = set(range(9))
ONE = (1, 0)
ZERO = (0, 0)
OMEGA = (0, 1)


def connected(indices):
    seen = {0}
    while True:
        enlarged = seen | {v for i in indices for v in EDGES[i] if seen.intersection(EDGES[i])}
        if enlarged == seen:
            return len(seen) == 6
        seen = enlarged


def add(z, w):
    return z[0] + w[0], z[1] + w[1]


def mul(z, w):
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c - b * d


def conjugate(z):
    return z[0] - z[1], -z[1]


def norm(z):
    a, b = z
    return a * a - a * b + b * b


def determinant(matrix):
    size = len(matrix)
    total = ZERO
    for permutation in permutations(range(size)):
        inversions = sum(permutation[i] > permutation[j] for i, j in combinations(range(size), 2))
        term = (-1 if inversions % 2 else 1, 0)
        for i, j in enumerate(permutation):
            term = mul(term, matrix[i][j])
        total = add(total, term)
    return total


def gram(matrix):
    out = []
    for i in range(9):
        row = []
        for j in range(9):
            value = ZERO
            for source in matrix:
                value = add(value, mul(conjugate(source[i]), source[j]))
            row.append(value)
        out.append(row)
    return out


def minor(matrix, rows, columns):
    return determinant([[matrix[i][j] for j in columns] for i in rows])


def test_mixed_intersections(cotrees):
    for rows in (2, 6, 7):
        matrix = [[ONE if i == j else ZERO for j in range(9)] for i in range(rows)]
        for i, row in enumerate(matrix):
            row[rows + i % (9 - rows)] = OMEGA if i % 2 else ONE
        g = gram(matrix)
        column_weights = {}
        for k in range(5):
            for columns in combinations(range(9), k):
                gram_minor = minor(g, columns, columns)
                squares = sum(norm(minor(matrix, rr, columns)) for rr in combinations(range(rows), k))
                assert gram_minor == (squares, 0)
                column_weights[columns] = squares
        s_values = [sum(column_weights[j] for b in cotrees for j in combinations(b, k))
                    for k in range(5)]
        for t in (0, 1, 2, 3, 4):
            shifted = [[add(g[i][j], (t, 0)) if i == j else g[i][j]
                        for j in range(9)] for i in range(9)]
            direct = sum(minor(shifted, b, b)[0] for b in cotrees)
            assert direct == sum(s_values[k] * t**(4 - k) for k in range(5))
        print(f"Mixed matrix {rows} x 9: sums S_0,...,S_4 = {s_values}")


def test_constants(claimed_minima):
    eps = Fraction(1, 10**6)
    d_seg = 3**4 * 472392
    rad_square = 2025
    error = (rad_square + 1) * eps
    e_min = d_seg * Fraction(8, 81) * 35**8
    loss = 4 * d_seg * (
        error * rad_square**3
        + (42 + error) * ((rad_square + error)**3 - rad_square**3)
    )
    assert loss < e_min / 32
    graph_degree = (rad_square + 1)**4 * d_seg
    graph_minimum = (rad_square + 1) * 45 + 9 * (7 + rad_square * 9)
    h_graph = 5 * graph_degree * graph_minimum
    shift_threshold = (43 * h_graph + (rad_square + error)**4 * d_seg) / (e_min / 32)
    assert shift_threshold < 2 * 10**11 * Fraction(2, 3)

    max_e = rad_square**4 * d_seg
    max_b = rad_square**3 * d_seg
    assert 32 * (4 * (max_e - 1) * max_b + 9) + 1 < 3 * 10**40

    for s, delta in ((6, Fraction(17, 4)), (7, Fraction(23, 5))):
        assert delta**2 >= 3 * s
        margin = claimed_minima[s] * (40 - delta)**8 / (40 + delta)**6
        assert Fraction(6 * s, 1) / margin < Fraction(15, 16)
        # 2/3 < log(2) < 0.6932 follows from the atanh series at 1/3.
        # The lower bound is the first term. For the upper bound sum five terms
        # and majorize the rest by a geometric series.
        atanh_lower = 2 * sum(Fraction(1, (2 * j + 1) * 3**(2 * j + 1)) for j in range(5))
        atanh_upper = atanh_lower + Fraction(2, 11 * 3**11) * Fraction(9, 8)
        assert Fraction(2, 3) < atanh_lower < atanh_upper < Fraction(6932, 10000)
        cap = (2 * 10**11 * atanh_upper + 9 * (s + 9 * 6 * s)) / (9 * s)
        assert cap < {6: 257 * 10**7, 7: 221 * 10**7}[s]
        assert (3 * cap + 27) / 2 < {6: 386 * 10**7, 7: 332 * 10**7}[s]
        print(f"s={s}, ratio after rounding > {float(margin):.6f}, "
              f"candidate box log10(size) = {2*s*9*log(93, 10):.2f}, "
              f"top h_M < {float(cap):.4g}")
    print(f"Arithmetic shift threshold < {float(shift_threshold):.6g}; exact inequalities passed.")


def main():
    cotrees = [b for b in combinations(range(9), 4) if connected(SLOTS - set(b))]
    assert len(cotrees) == 81 and len(cotrees) * 24 * 3**5 == 472392
    claimed = {4: Fraction(0), 5: Fraction(0), 6: Fraction(4, 37), 7: Fraction(7, 44)}
    for s, value in claimed.items():
        stats = Counter()
        for i in combinations(range(9), s):
            overlap = [len(set(i).intersection(b)) for b in cotrees]
            stats[(overlap.count(4), sum(comb(j, 3) for j in overlap))] += 1
        assert min(Fraction(a, b) for a, b in stats if b) == value
        print(f"Coordinate {s}-planes: {sorted(stats.items())}; minimum {value}")
    test_mixed_intersections(cotrees)
    test_constants(claimed)


if __name__ == "__main__":
    main()
