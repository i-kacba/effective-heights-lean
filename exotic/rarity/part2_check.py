"""Exact controls for frame reconstruction, a dependent algebraic grid and exponents."""

from fractions import Fraction as Q
from itertools import permutations
from math import factorial, isqrt


def packet(grid):
    return grid[0][1] * grid[1][0], grid[0][2] * grid[2][0], grid[1][2] * grid[2][1]


def frame_control():
    grid = tuple(tuple(11 + r + s for s in (0, 2, 23)) for r in (0, 5, 13))
    tested = set()
    for order in permutations(range(3)):
        ordered = tuple(tuple(grid[i][j] for j in order) for i in order)
        m = ordered[0][0]
        A, B, C = packet(ordered)

        # Both omissions at index 2. Use the actual frame and the packet ratios.
        rr, ss = ordered[1][0] - m, ordered[0][1] - m
        u, v = ordered[0][2], ordered[2][0]
        frame_A = ordered[0][1] * ordered[1][0]
        b, c = frame_A * Q(B, A), frame_A * Q(C, A)
        linear = c - b - rr * ss
        assert ss and rr and ss * u**2 - linear * u + rr * b == 0
        assert b / u == v
        tested.add((order[2], order[2]))

        # Row 2 and column 1 omitted. Reconstruct both missing shifts linearly.
        n, w, t = ordered[1][0], ordered[0][2], ordered[1][2]
        u, v = ordered[0][1], ordered[2][0]
        ratio, gamma = Q(B, A), Q(C, A)
        kappa = ratio * n / w
        denominator = t * (1 + kappa) - gamma * n
        assert denominator and t * m / denominator == u
        assert kappa * u == v
        tested.add((order[2], order[1]))
    assert len(tested) == 9
    return len(tested)


def sqrt_interval(value, scale=100_000):
    m = isqrt(value * scale * scale)
    return Q(m, scale), Q(m + 1, scale)


def algebraic_grid_control():
    # The first two rows consist of sqrt(a_j^3+d_j^2) +/- d_j.
    # The third row consists of sum_i sqrt(a_i^3+d_i^2) - 2 sqrt(a_j^3+d_j^2).
    shape = (3, 6, 7)
    shifts = (100, -99, -1)
    assert sum(shifts) == 0
    intervals = [sqrt_interval(a**3 + d*d) for a, d in zip(shape, shifts)]
    cells = []
    for sign in (-1, 1):
        for (lo, hi), d in zip(intervals, shifts):
            cells.append((lo + sign*d, hi + sign*d))
    for j in range(3):
        others = [i for i in range(3) if i != j]
        lo = sum(intervals[i][0] for i in others) - intervals[j][1]
        hi = sum(intervals[i][1] for i in others) - intervals[j][0]
        cells.append((lo, hi))
    cells.sort()
    assert cells[0][0] > 0
    assert all(lower[1] < upper[0] for lower, upper in zip(cells, cells[1:]))
    a, b, c = shape
    assert c * (a + b) == a*a + a*b + b*b
    assert (a**3 - b**3 - c**3)**2 != 4*b**3*c**3
    assert isqrt(a**3 + shifts[0]**2)**2 != a**3 + shifts[0]**2
    return len(cells)


def exp_lower(x, terms=24):
    return sum((x**j / factorial(j) for j in range(terms + 1)), Q(0))


def main():
    print(f"PASS: {frame_control()} frame inversions and {algebraic_grid_control()} distinct positive cells")
    assert 48 < 3**4
    assert 195**2 < 4 * 600 * 16 < 196**2
    assert exp_lower(Q(53, 10)) > 197
    assert 32 * Q(53, 10) - 16 + Q(16, 196) < 154
    assert (640 - 1)**2 > 4 * 600 * 170 and exp_lower(Q(13, 2)) > 640
    surface_exponent_remainder = Q(32, 25) - Q(2, 3) - Q(1, 2000)
    assert surface_exponent_remainder > 0 and surface_exponent_remainder**2 > Q(9, 24)
    assert Q(209, 170) < Q(5, 4) < Q(32, 25)
    assert (3100 - 1)**2 > 4 * 600 * 4000 and exp_lower(Q(33, 4)) > 3100
    assert Q(1 + 32 * Q(13, 2), 160) < Q(131, 100) < Q(4, 3)
    assert Q(1 + 32 * Q(33, 4), 4000) < Q(1, 15)
    assert 1 + Q(155, 500) < Q(33, 25) < Q(4, 3)
    assert 1 + Q(155, 4000) < Q(26, 25)
    assert 2 - Q(3, 2) * (1 - Q(2, 4)) == Q(5, 4)
    assert Q(4, 7) + Q(4, 7) < Q(6, 5)
    print("PASS: class cutoffs, tangent constants and packet exponents")


if __name__ == "__main__":
    main()
