"""Exact checks for the coordinate sections, boundary strata and adjusted margins."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import ceil, comb, log


EDGES = tuple((i, j) for i in range(3) for j in range(3, 6))


def components(indices):
    labels = list(range(6))
    for k in indices:
        i, j = EDGES[k]
        labels = [labels[i] if label == labels[j] else label for label in labels]
    return labels


def cycle_rank(indices):
    return len(indices) - 6 + len(set(components(indices)))


def boundary_types():
    for k in range(10):
        for indices in combinations(range(9), k):
            boundary = set(indices)
            rank = cycle_rank(boundary)
            if all(cycle_rank(boundary - {j}) < rank for j in boundary):
                yield boundary, rank


def decoder_choices(boundary, missing):
    labels = components(boundary)
    vertices = sorted(set(labels))
    moving = set(range(9)) - boundary
    omitted = moving.intersection(missing)
    cuts = [
        {i for i in moving if (labels[EDGES[i][0]] in sub) != (labels[EDGES[i][1]] in sub)}
        for k in range(1, len(vertices)) for sub in map(set, combinations(vertices, k))
    ]
    choices = [
        sorted({tuple(sorted(cut - omitted)) for cut in cuts if cut.intersection(omitted) == {j}})
        for j in sorted(omitted)
    ]
    if any(not choice for choice in choices):
        return None

    def score(expressions):
        load = Counter(edge for expression in expressions for edge in expression)
        return max(load.values(), default=0), sum(load.values())

    return min(map(score, product(*choices)))


def boundary_check(missing):
    dimensions = Counter()
    types = Counter()
    support_cycles = Counter()
    pairs = [{3 * (j // 3) + i for i in range(3)} - {j} for j in missing]
    for boundary, rank in boundary_types():
        dimension = 4 - rank
        fibre = cycle_rank(boundary | missing) - rank
        dimensions[(dimension, fibre)] += 1
        decoded = decoder_choices(boundary, missing)
        assert (decoded is None) == (fibre > 0)
        if decoded is not None:
            load, terms = decoded
            types[(len(missing - boundary), load, terms)] += 1
        if rank == 1 and any(pair <= boundary for pair in pairs):
            support_cycles[len(boundary)] += 2
    expected = {
        3: {(0, 0, 0): 18, (1, 1, 2): 9, (2, 2, 4): 6, (3, 1, 6): 1},
        2: {(0, 0, 0): 25, (1, 1, 2): 10, (2, 2, 4): 2, (2, 1, 4): 1},
    }
    assert types == expected[len(missing)]
    assert support_cycles == {4: 4 * len(missing), 6: 2 * len(missing) + 2}
    assert sum(dimensions.values()) == 50
    print(f"missing slots {sorted(missing)}: strata/fibres {sorted(dimensions.items())}")
    print(f"decoders (missing, max load, total terms): {sorted(types.items())}")
    print(f"divisor flex components by cycle length: {dict(sorted(support_cycles.items()))}")


def all_coordinate_selectors(s, c_minus, c_plus, log2):
    states = Counter()
    physical_caps = []
    ordinary_caps = []
    for omitted in combinations(range(9), 9 - s):
        omitted = set(omitted)
        for boundary, _ in boundary_types():
            decoder = decoder_choices(boundary, omitted)
            if decoder is None:
                continue
            reuse, terms = decoder
            missing = len(omitted - boundary)
            states[(missing, reuse, terms)] += 1
            cap = (terms*c_minus + missing*c_plus) / (3*(1 - Fraction((reuse+1)*3*s, 1600)))
            ordinary_caps.append(cap)
            if not boundary:
                physical_caps.append(cap)
    assert max(ordinary_caps) < (Fraction(44, 10) if s == 6 else Fraction(307, 100))
    root_cap = 2*max(physical_caps) + 6*c_minus + 6*log2
    assert root_cap < (21 if s == 6 else Fraction(173, 10))
    print(f"all s={s} coordinate selectors: decoders {dict(sorted(states.items()))}, "
          f"physical 2 log Z < {float(root_cap):.8f}")


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                if b:
                    result[i + j] += a * b
    return tuple(result)


def subtract(left, right):
    length = max(len(left), len(right))
    left = left + (0,) * (length - len(left))
    right = right + (0,) * (length - len(right))
    return tuple(a - b for a, b in zip(left, right))


@lru_cache(maxsize=None)
def division_poly(n):
    """Polynomial part of psi_n after removing one factor 2y for even n."""
    initial = {0: (0,), 1: (1,), 2: (1,), 3: (0, 192, 0, 0, 3),
               4: (-4096, 0, 0, 640, 0, 0, 2)}
    if n in initial:
        return initial[n]

    def expanded_product(indices, divide_by_2y):
        exponent = sum(i % 2 == 0 for i in indices) - divide_by_2y
        poly = (1,)
        for i in indices:
            poly = multiply(poly, division_poly(i))
        for _ in range(exponent // 2):
            poly = multiply(poly, (64, 0, 0, 4))
        return poly

    half = n // 2
    if n % 2:
        return subtract(expanded_product((half + 2, half, half, half), 0),
                        expanded_product((half - 1, half + 1, half + 1, half + 1), 0))
    return subtract(expanded_product((half, half + 2, half - 1, half - 1), 1),
                    expanded_product((half, half - 2, half + 1, half + 1), 1))


def arms_check():
    a = [[int((i // 3 == j // 3 or i % 3 == j % 3) and i != j)
          for j in range(9)] for i in range(9)]
    assert all(sum(a[i][k] * a[k][j] for k in range(9)) + a[i][j] == 2 + 2*(i == j)
               for i in range(9) for j in range(9))


def arithmetic_bound(s, delta, threshold, bases, q, m, height_error):
    a, b = q - delta, q + delta
    r = b**2
    eps = Fraction(1, 10**6)
    d = 38263752
    e = d * Fraction(bases, 81) * a**8
    ratio = threshold * a**8 / b**6
    t = eps * (r + 1)
    margin = e * (1 - m / ratio) - 4 * d * (t * r**3 + (m + t) * ((r + t)**3 - r**3))
    assert m > height_error and margin > 0
    graph_height = 5 * (r + 1)**4 * d * ((r + 1) * 45 + 9 * (s + 9*r))
    shift_threshold = ((1 + eps)**4 * (m + eps) * graph_height + (r + t)**4 * d) / margin
    shift_index = ceil(Fraction(3, 2) * shift_threshold) + 1
    cap = (shift_index * Fraction(6932, 10000) + 9*(s + 9*m)) / (3*(m - height_error))
    return cap


def main():
    arms_check()
    psi = division_poly(40)
    assert len(psi) - 1 == 798 and psi[-1] == 20
    # psi_40 = 2y*psi; the support of psi^3 is computed as an x-polynomial.
    max_den_factor = 8 * max(map(abs, multiply(multiply(psi, psi), psi)))

    log2 = Fraction(6932, 10000)
    log3 = Fraction(10987, 10000)
    minus = log3 + log2 / 3
    assert 2 * sum(Fraction(1, (2*i+1)*3**(2*i+1)) for i in range(5)) + Fraction(9, 44*3**11) < log2
    assert 2 * sum(Fraction(1, (2*i+1)*2**(2*i+1)) for i in range(10)) + Fraction(8, 63*2**21) < log3
    square_h = Fraction(16, 3) * log2 / (1 - Fraction(15, 64))
    square_twice_log_e = Fraction(3, 32) * square_h + log2
    assert square_h < Fraction(484, 100)
    assert square_twice_log_e < Fraction(115, 100) < Fraction(4, 3)  # 2 log 2 > 4/3
    print(f"square orbit: h_M < {float(square_h):.8f}, 2 log e < {float(square_twice_log_e):.8f}")

    for s, missing in ((6, {0, 4, 8}), (7, {0, 4})):
        boundary_check(missing)
        cotrees = [indices for indices in combinations(range(9), 4)
                   if len(set(components(set(range(9)) - set(indices)))) == 1]
        intersections = [sum(comb(len(set(indices) - missing), i) for indices in cotrees)
                         for i in range(5)]
        assert intersections == ({6: [81, 216, 207, 84, 12],
                                 7: [81, 252, 285, 138, 24]})[s]
        ratio = Fraction(intersections[4], intersections[3])
        assert 11**2 * ratio <= 3*s + 1 < 12**2 * ratio
        m = 6 * s
        h_integer = max(comb(m, m // 2)**len(missing), max_den_factor**s)
        print(f"s={s}: log numerator coefficient height={len(missing)*log(comb(m, m//2)):.8f}, "
              f"log joint rational presentation height={log(h_integer):.8f}")
        top_h = len(missing)*(2*minus + log3) / (3*(1 - Fraction(6*s, 1600)))
        root_h = 2*top_h + 6*minus + 6*log2
        boundary_h = (4*minus + 2*log3) / (3*(1 - Fraction(9*s, 1600)))
        assert boundary_h < Fraction(27, 10)
        assert top_h < (Fraction(385, 100) if s == 6 else Fraction(258, 100))
        assert root_h < (20 if s == 6 else Fraction(173, 10))
        small_h = len(missing)*(2*minus + log3) / (3*(1 - Fraction(6*s, 12**2)))
        assert 2*small_h + 6*minus + 6*log2 < (23 if s == 6 else 20)
        print(f"top h_M < {float(top_h):.8f}, 2 log Z < {float(root_h):.8f}, "
              f"boundary h_M < {float(boundary_h):.8f}")
        all_coordinate_selectors(s, minus, log3, log2)

    for s, delta, ratio, bases, m, real_delta, real_m in (
        (6, Fraction(17, 4), Fraction(4, 37), 8, 70, Fraction(15, 4), 52),
        (7, Fraction(23, 5), Fraction(7, 44), 21, 89, Fraction(4), 67),
    ):
        complex_cap = arithmetic_bound(s, delta, ratio, bases, 75, m, 3*s)
        real_cap = arithmetic_bound(s, real_delta, ratio, bases, 65, real_m, Fraction(9*s, 4))
        assert complex_cap < (623 * 10**5 if s == 6 else 245 * 10**5)
        assert real_cap < (479 * 10**5 if s == 6 else 185 * 10**5)
        print(f"s={s}: adjusted arithmetic top caps {float(complex_cap):.4g} (CM), "
              f"{float(real_cap):.4g} (real)")


if __name__ == "__main__":
    main()
