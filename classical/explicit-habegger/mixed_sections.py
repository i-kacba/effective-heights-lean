"""Exact checks for one mixed lattice and the coefficients of its sections."""

from itertools import combinations, product
from math import gcd, isqrt

# Packet order. The two columns express the marks in terms of U and V.
WEIGHTS = ((2, -2), (2, -2), (2, 0), (1, -1), (0, -2),
           (1, 0), (0, 2), (-2, 0), (0, 1))
PIVOTS = (5, 8)
RELATION_SLOTS = tuple(i for i in range(9) if i not in PIVOTS)
PACKETS = tuple(tuple(3 * i + j for j in range(3)) for i in range(3)) + tuple(
    tuple(3 * i + j for i in range(3)) for j in range(3)
)


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def order2(word):
    common = gcd(*word)
    return max(abs(c // common) for c in word) if common else 0


def check_board():
    assert tuple(WEIGHTS[i] for i in PIVOTS) == ((1, 0), (0, 1))
    assert max(abs(det(u, v)) for u, v in combinations(WEIGHTS, 2)) == 4
    local = []
    for i, j, k in PACKETS:
        u, v, w = WEIGHTS[i], WEIGHTS[j], WEIGHTS[k]
        local.append(order2((det(v, w), det(w, u), det(u, v))))
    assert local == [1, 2, 2, 2, 1, 2]
    frame = ((-4, -4), (-4, -4), (-4, 0), (-2, -2), (0, -4),
             (-2, 0), (0, 4), (4, 0), (0, 2))
    assert frame == tuple((-2 * a, 2 * b) for a, b in WEIGHTS)
    print("Cramer board:", frame)


def polynomial_remainder(a, b):
    while a and a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def check_cayley():
    exponents = (1, 1, -2, -4, -3, 7, 3, 2, -5)
    assert all(sum(exponents[i] for i in packet) == 0 for packet in PACKETS)
    # F(q^4)=q^-1 and F(q^7)=q^-2 give monic Z-polynomials.
    # Their mod-2 reductions are q^15-1 and q^26-1.
    a, b = (1 << 15) | 1, (1 << 26) | 1
    while b:
        a, b = b, polynomial_remainder(a, b)
    assert a == 0b11
    print("Exact Cayley gcd: q - 1")


# Eisenstein coefficients are pairs a + b*omega.
ZERO, ONE, PHASES = (0, 0), (1, 0), ((1, 0), (0, 1), (-1, -1))


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def neg(a):
    return -a[0], -a[1]


def mul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1]


def norm(a):
    return a[0] ** 2 - a[0] * a[1] + a[1] ** 2


def vector_det(a, b):
    return add(mul(a[0], b[1]), neg(mul(a[1], b[0])))


def restrict(row):
    values = [ZERO, ZERO]
    for coeff, weights in zip(row, WEIGHTS):
        for j, weight in enumerate(weights):
            values[j] = add(values[j], mul(coeff, (weight, 0)))
    return tuple(values)


def origin_rows():
    """Yield the explicit target rows u for the 81 origin components."""
    for i in range(9):
        pairs = [tuple(j for j in p if j != i) for p in PACKETS if i in p]
        for phases in product(PHASES, repeat=2):
            rows = [[ZERO] * 9 for _ in range(3)]
            rows[0][i] = ONE
            for row, (p, q), phase in zip(rows[1:], pairs, phases):
                row[p], row[q] = phase, ONE
            a, b, c = map(restrict, rows)
            cofactors = vector_det(b, c), neg(vector_det(a, c)), vector_det(a, b)
            assert any(cofactor != ZERO for cofactor in cofactors)
            row = []
            for t, u, v in zip(*rows):
                row.append(add(add(mul(cofactors[0], t), mul(cofactors[1], u)),
                               mul(cofactors[2], v)))
            divisor = gcd(*(a for coeff in row for a in coeff))
            row = tuple((a // divisor, b // divisor) for a, b in row)
            assert restrict(row) == (ZERO, ZERO)
            yield tuple(row[j] for j in RELATION_SLOTS)


def check_sections():
    squared_norms = [sum(map(norm, row)) for row in origin_rows()]
    assert len(squared_norms) == 81 and min(squared_norms) > 0
    total = sum(squared_norms)
    scale = isqrt(total - 1) + 1
    assert (max(squared_norms), total, scale) == (131, 1908, 44)
    print("Boundary section: max target row squared norm =", max(squared_norms),
          "sum =", total, "scale =", scale)
    return scale


def ec_add(p, q, prime):
    if p is None or q is None:
        return p if q is None else q
    x, y = p
    X, Y = q
    if x == X and (y + Y) % prime == 0:
        return None
    if x == X:
        m = 3 * x * x * pow(2 * y, -1, prime) % prime
    else:
        m = (Y - y) * pow((X - x) % prime, -1, prime) % prime
    xr = (m * m - x - X) % prime
    return xr, (m * (x - xr) - y) % prime


def ec_mul(n, p, prime):
    if n < 0:
        return ec_mul(-n, (p[0], -p[1] % prime) if p else None, prime)
    answer = None
    for _ in range(n):
        answer = ec_add(answer, p, prime)
    return answer


def cayley(p, prime):
    if p is None:
        return 1
    y = p[1]
    if y == 4:
        return None  # infinity
    return (y + 4) * pow((y - 4) % prime, -1, prime) % prime


def torus_closure_test(values, prime):
    links = [[] for _ in range(6)]
    for i, w in enumerate(values):
        if w in (0, None):
            a, b = i // 3, 3 + i % 3
            if w is None:
                a, b = b, a
            links[a].append(b)
    # Every signed flex edge must belong to a directed cycle.
    for a, targets in enumerate(links):
        for b in targets:
            seen = {b}
            todo = [b]
            while todo:
                for c in links[todo.pop()]:
                    if c not in seen:
                        seen.add(c)
                        todo.append(c)
            if a not in seen:
                return False
    # In a union of directed cycles, the strongly connected components
    # coincide with the components of the undirected flex graph.
    components = []
    for v in range(6):
        component = {v}
        todo = [v]
        while todo:
            for c in links[todo.pop()]:
                if c not in component:
                    component.add(c)
                    todo.append(c)
        components.append(min(component))
    totals = [1] * 6
    for i, w in enumerate(values):
        if w not in (0, None):
            a, b = components[i // 3], components[3 + i % 3]
            totals[a] = totals[a] * w % prime
            totals[b] = totals[b] * pow(w, -1, prime) % prime
    return totals == [1] * 6


def check_torsion_boundary():
    prime = 31
    points = [None]
    points += [(x, y) for x in range(prime) for y in range(prime)
               if (y * y - x**3 - 16) % prime == 0]
    torsion = [p for p in points if ec_mul(6, p, prime) is None]
    assert len(torsion) == 36
    survivors = []
    for u, v in product(torsion, repeat=2):
        marks = [ec_add(ec_mul(a, u, prime), ec_mul(b, v, prime), prime)
                 for a, b in WEIGHTS]
        if torus_closure_test([cayley(p, prime) for p in marks], prime):
            survivors.append((u, v))
    print("E[6] reduction at", prime, "admissible pairs:", survivors)
    assert survivors == [(None, None), ((0, 4), (0, 27)), ((0, 27), (0, 4))]
    circulation = (-1, -1, 2, 2, 2, -4, -1, -1, 2)
    assert all(sum(circulation[i] for i in packet) == 0 for packet in PACKETS)
    u, v = survivors[1]
    for (a, b), e in zip(WEIGHTS, circulation):
        mark = ec_add(ec_mul(a, u, prime), ec_mul(b, v, prime), prime)
        assert cayley(mark, prime) == (0 if e > 0 else None)
    return prime, survivors


if __name__ == "__main__":
    check_board()
    check_cayley()
    check_sections()
    check_torsion_boundary()
