"""Verify local pattern witnesses and the exact conic-relaxation counterexamples."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod

CELLS = list(product(range(3), repeat=2))
TRANSVERSALS = [tuple(3 * i + p[i] for i in range(3)) for p in permutations(range(3))]
PAIRS = list(combinations(range(9), 2))
AXIS_PAIRS = [
    (i, j) for i, j in PAIRS
    if CELLS[i][0] == CELLS[j][0] or CELLS[i][1] == CELLS[j][1]
]
OFF_AXIS = [pair for pair in PAIRS if pair not in AXIS_PAIRS]


def vp(n, p):
    assert n != 0
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def coefficients(m, r, s):
    P, Q = [m + x for x in r], [-y for y in s]
    e2 = lambda a: sum(x * y for x, y in combinations(a, 2))
    E1 = sum(P) - sum(Q)
    E2 = e2(P) - e2(Q)
    E3 = prod(P) - prod(Q)
    return E1, E2, E3


def discriminant(m, r, s):
    E1, E2, E3 = coefficients(m, r, s)
    return E2**2 - 4 * E1 * E3


def local_data(p, m, r, s):
    values = [m + r[i] + s[j] for i, j in CELLS]
    valuations = [vp(v, p) for v in values]
    cubes = {pow(a, 3, p) for a in range(1, p)}
    assert all(e % 3 == 0 and v // p**e % p in cubes for v, e in zip(values, valuations))
    orders = [
        sum(valuations[k] // 3 for k in range(9)
            if k != j and (CELLS[k][0] == i or CELLS[k][1] == l))
        for j, (i, l) in enumerate(CELLS)
    ]
    V = vp(discriminant(m, r, s), p)
    depths = [max(F(0), F(V - 3 * h, 6)) for h in orders]
    bonuses = {}
    for pair in AXIS_PAIRS:
        a, b = pair
        if depths[a] != depths[b]:
            bonuses[pair] = F(0)
            continue
        i, j = CELLS[a]
        k, l = CELLS[b]
        third = 3 * i + (3 - j - l) if i == k else 3 * (3 - i - k) + j
        G = values[third] * (values[a] - values[b])
        bonuses[pair] = max(F(0), vp(G, p) + F(V, 2) - 3 * min(orders[a], orders[b]) - 3 * depths[a])
    return depths, bonuses


def opposite_pairs(cell):
    return [tuple(t for t in line if t != cell) for line in TRANSVERSALS if cell in line]


def witnesses():
    p = 73
    r, s = (0, 8, 9), (0, 55, 71)
    m = 1
    deriv = ((discriminant(m + p, r, s) - discriminant(m, r, s)) // p) % p
    assert deriv == 15
    for exponent in range(1, 6):
        modulus = p**exponent
        D = discriminant(m, r, s)
        assert D % modulus == 0
        m += modulus * (-(D // modulus) * pow(deriv, -1, p) % p)
    if discriminant(m, r, s) % p**7 == 0:
        m += p**6
    depths, bonuses = local_data(p, m, r, s)
    assert depths == [1] * 9 and all(b == 0 for b in bonuses.values())
    print(f"Common-pole record: p={p}, m={m}, r={r}, s={s}")

    p = 31
    shifts = (0, -1, -1 + p**4)
    singleton_depths, singleton_bonuses = local_data(p, 2 + p**3, shifts, shifts)
    assert singleton_depths == [1] + [0] * 8

    p = 13
    depths, axes = local_data(p, 1, (0, 4, 7), (0, p, 2 * p))
    assert depths == [0] * 9
    assert all(b == (i // 3 == j // 3) for (i, j), b in axes.items())
    print("PASS: common, single-pole, and pure same-row bonus records")
    return singleton_bonuses, axes


def atom(depths, bonuses, agreements):
    # With matching pair constraints, independently uniform global phases in
    # each component leave all other pair agreement probabilities at 1/3.
    result = {(i, i): h for i, h in enumerate(depths)}
    for pair in AXIS_PAIRS:
        agreement = agreements.get(pair, F(1, 3))
        result[pair] = bonuses[pair] * (1 - 3 * agreement) / 6
    for line in TRANSVERSALS:
        minimum = min(depths[i] for i in line)
        for cell in line:
            pair = tuple(i for i in line if i != cell)
            agreement = agreements.get(pair, F(1, 3))
            result[pair] = (depths[cell] - minimum) * (3 * agreement - 1) / 2
    return result


def verify_model(vectors, singleton_bonuses, pure_axis_bonuses):
    def dot(i, j):
        return sum(a * b for a, b in zip(vectors[i], vectors[j]))

    G = atom([F(1)] * 9, dict.fromkeys(AXIS_PAIRS, 0), {})
    assert len(set(vectors)) == 9
    for cell in range(9):
        excess = dot(cell, cell) - 1
        agreements = {
            pair: (1 + F(2 * dot(*pair), excess)) / 3 for pair in opposite_pairs(cell)
        }
        assert all(0 <= a <= 1 for a in agreements.values())
        r, s = CELLS[cell]
        permutation = [
            3 * ((i + r) % 3) + (j + s) % 3 for i, j in CELLS
        ]
        shift_bonuses = {tuple(sorted((permutation[i], permutation[j]))): b
                        for (i, j), b in singleton_bonuses.items()}
        part = atom([F(i == cell) for i in range(9)], shift_bonuses, agreements)
        for pair in G:
            G[pair] += excess * part[pair]

    transpose = lambda i: 3 * (i % 3) + i // 3
    pure_col_bonuses = {tuple(sorted((transpose(i), transpose(j)))): b
                        for (i, j), b in pure_axis_bonuses.items()}
    for i, j in AXIS_PAIRS:
        target = dot(i, j)
        if target == 0:
            continue
        bonuses = pure_axis_bonuses if i // 3 == j // 3 else pure_col_bonuses
        assert bonuses[i, j] == 1
        part = atom([F(0)] * 9, bonuses, {(i, j): F(0) if target > 0 else F(1)})
        mass = 6 * target if target > 0 else -3 * target
        for pair in G:
            G[pair] += mass * part[pair]

    assert len(G) == 45 and all(g == dot(i, j) for (i, j), g in G.items())
    assert all(any(v) for v in vectors)
    rank = len(vectors[0])
    # The first and last rows generate a unit vector by consecutive differences.
    assert tuple(b - a for a, b in zip(*vectors[:2])) == (1,) + (0,) * (rank - 1)
    assert tuple(b - a for a, b in zip(*vectors[6:8])) == (0,) * (rank - 1) + (1,)
    if rank == 3:
        assert tuple(b - a for a, b in zip(*vectors[3:5])) == (0, 1, 0)
    print(f"PASS: rank {rank}, 45/45 entries, integer lattice minimum 1")


def main():
    singleton, axes = witnesses()
    plane = [(a, 0) for a in (20, 21, 22)]
    plane += [(b, b) for b in (14, 15, 16)]
    plane += [(0, a) for a in (20, 21, 22)]
    verify_model(plane, singleton, axes)
    space = [tuple(a * int(i == j) for j in range(3)) for i, a in product(range(3), (20, 21, 22))]
    verify_model(space, singleton, axes)

    def dot(i, j):
        return sum(a * b for a, b in zip(plane[i], plane[j]))

    violations = []
    for cell in range(9):
        (i, j), (k, l) = opposite_pairs(cell)
        W = dot(cell, cell) - 1
        g1, g2 = dot(i, j), dot(k, l)
        implied_extra_height = max(0, 2 * (g1 + g2) - W)
        q = sum((a + b - c - d)**2 for a, b, c, d in zip(plane[i], plane[j], plane[k], plane[l]))
        if q and q < 1 + implied_extra_height - F(354, 1000):
            violations.append(cell)
        if cell == 0:
            assert (W, g1, g2, implied_extra_height, q) == (399, 330, 336, 933, 1)
    assert violations == [0, 1, 2, 6, 7, 8]

    # Uniform near-common-depth rank >= 4 bound.
    def trace_expression(K, floor_correction):
        a = (F(23, 40) * K + F(367, 1000) + floor_correction / 2) / (K - F(522, 1000))
        b = (F(1, 20) * K + F(2255, 1000)) / (K - F(522, 1000))
        return 10 * a * a + 11 * b * b

    assert trace_expression(14, F(354, 1000)) < F(14, 3)
    assert trace_expression(14, F(5216, 10000)) > F(14, 3)
    assert trace_expression(15, F(5216, 10000)) < F(14, 3)
    print("PASS: six overlap-cut violations and both rank-four thresholds")


if __name__ == "__main__":
    main()
