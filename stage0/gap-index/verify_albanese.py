"""Exact upper bounds from plane-section character eigensheaves."""

from collections import Counter
from itertools import combinations
from math import comb


PRIME = 1009
VERTICES = range(6)
EDGES = tuple(combinations(VERTICES, 2))
BIT = {edge: 1 << i for i, edge in enumerate(EDGES)}
CELLS = tuple((i, j) for i in range(3) for j in range(3, 6))
CELL_MASK = sum(BIT[edge] for edge in CELLS)
GAPS = tuple(edge for edge in EDGES if edge not in CELLS)
FULL_MASK = (1 << len(EDGES)) - 1
LABEL_FORMS = ((1, 0, 0), (1, 1, 0), (1, 0, 1), (0, 0, 0),
               (-13, -11, -1), (-6, -1, -18))
LINES = {e: tuple((a - b) % PRIME for a, b in zip(LABEL_FORMS[e[0]], LABEL_FORMS[e[1]]))
         for e in EDGES}


def dot(left, right):
    return sum(a * b for a, b in zip(left, right)) % PRIME


def cross(left, right):
    return tuple((left[(i+1) % 3] * right[(i+2) % 3] -
                  left[(i+2) % 3] * right[(i+1) % 3]) % PRIME for i in range(3))


def multiply(left, right):
    product = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            product[i + j] = (product[i + j] + a * b) % PRIME
    return product


def subtract(left, right, coefficient=1):
    return [(a - coefficient * b) % PRIME for a, b in zip(left, right)]


def remainder(polynomial, divisor):
    result = list(polynomial) + [0] * max(0, len(divisor) - 1 - len(polynomial))
    inverse = pow(divisor[-1], -1, PRIME)
    for i in range(len(result) - 1, len(divisor) - 2, -1):
        leading = result[i] * inverse % PRIME
        for j, value in enumerate(divisor):
            k = i + j - len(divisor) + 1
            result[k] = (result[k] - leading * value) % PRIME
    return result[:len(divisor) - 1]


def squarefree(polynomial):
    a = polynomial
    b = [i * v % PRIME for i, v in enumerate(a)][1:]
    while True:
        while b and not b[-1]:
            b.pop()
        if not b:
            return len(a) == 1
        a, b = b, remainder(a, b)


def discriminant(point, direction):
    cells = {edge: [dot(LINES[edge], point), dot(LINES[edge], direction)] for edge in CELLS}
    s = [sum(cells[i, i + 3][k] for i in range(3)) % PRIME for k in range(2)]
    m = cells[0, 3]
    b = multiply(cells[0, 4], cells[0, 5])
    e = multiply(cells[1, 3], cells[2, 3])
    ordinate = subtract(subtract(b, e, -1), multiply(s, m))
    return subtract(multiply(ordinate, ordinate), multiply(b, e), 4)


def triangle_points():
    for e, f in combinations(EDGES, 2):
        point = cross(LINES[e], LINES[f])
        assert any(point) and discriminant(point, (0, 0, 0))[0] != 0
        concurrent = {g for g in EDGES if dot(LINES[g], point) == 0}
        expected = ({e, f} if not set(e) & set(f)
                    else set(combinations(sorted(set(e) | set(f)), 2)))
        assert concurrent == expected
    return tuple((sum(BIT[e] for e in combinations(triple, 2)),
                  cross(LINES[triple[:2]], LINES[triple[1:]]))
                 for triple in combinations(VERTICES, 3))


def contact_points():
    result = {}
    for edge, line in LINES.items():
        i = next(i for i, v in enumerate(line) if v)
        others = [j for j in range(3) if j != i]
        basis = [tuple(int(k == j) - int(k == i) * line[j] * pow(line[i], -1, PRIME)
                       for k in range(3)) for j in others]
        point = basis[0]
        for t in range(PRIME):
            direction = tuple((a + t*b) % PRIME for a, b in zip(basis[1], basis[0]))
            restriction = discriminant(point, direction)
            if restriction[-1]:
                break
        else:
            raise AssertionError('quartic contains line')
        if edge in GAPS:
            assert squarefree(restriction)
            continue
        i, j = edge
        terms = {e: [dot(LINES[e], point), dot(LINES[e], direction)] for e in CELLS}
        b = multiply(*(terms[i, k] for k in range(3, 6) if k != j))
        e = multiply(*(terms[k, j] for k in range(3) if k != i))
        quadratic = subtract(b, e)
        assert quadratic[-1] and multiply(quadratic, quadratic) == restriction
        assert squarefree(quadratic)
        result[BIT[edge]] = (point, direction, quadratic)
    return result


def monomial_exponents(degree):
    return tuple((i, j, degree - i - j) for i in range(degree + 1) for j in range(degree + 1 - i))


def evaluations(degree, triangles, contacts):
    exponents = monomial_exponents(degree)
    evaluations = {}
    for mask, point in triangles:
        row = []
        for exponent in exponents:
            value = 1
            for variable, power in zip(point, exponent):
                value = value * pow(variable, power, PRIME) % PRIME
            row.append(value)
        evaluations[False, mask] = (row,)
    for bit, (point, direction, quadratic) in contacts.items():
        columns = []
        for exponent in exponents:
            polynomial = [1]
            for a, b, power in zip(point, direction, exponent):
                for _ in range(power):
                    polynomial = remainder(multiply(polynomial, [a, b]), quadratic)
            columns.append(remainder(polynomial, quadratic))
        evaluations[True, bit] = tuple(zip(*columns))
    return evaluations


def rank(rows):
    basis = {}
    for row in rows:
        row = list(row)
        for pivot, other in basis.items():
            coefficient = row[pivot]
            if coefficient:
                row = [(a - coefficient * b) % PRIME for a, b in zip(row, other)]
        pivot = next((i for i, value in enumerate(row) if value), None)
        if pivot is not None:
            inverse = pow(row[pivot], -1, PRIME)
            basis[pivot] = [value * inverse % PRIME for value in row]
    return len(basis)


def main():
    triangles = triangle_points()
    contacts = contact_points()
    schemes = {}
    evals = {}
    defects = Counter()
    mixed_supports = set()
    modes = {
        'one gap': (CELL_MASK | BIT[0, 1], 3),
        'two gaps': (CELL_MASK | BIT[0, 1] | BIT[1, 2], 6),
        'one axis': (CELL_MASK | BIT[0, 1] | BIT[1, 2] | BIT[0, 2], 13),
        'six gaps': (FULL_MASK, 35),
    }
    for heavy in range(1 << len(EDGES)):
        triangle_keys = tuple((False, mask) for mask, _ in triangles if heavy & mask == mask)
        contact_keys = tuple((True, bit) for bit in contacts if heavy & bit)
        if not triangle_keys and not contact_keys:
            continue
        n = heavy.bit_count()
        for quartic in range(6):
            keys = triangle_keys + (contact_keys if quartic == 5 else ())
            if not keys:
                continue
            length = sum(1 + contact for contact, _ in keys)
            for light in range((-2 * (n + quartic)) % 3, 16 - n, 3):
                degree = (2 * (n + quartic) + light) // 3 - 3
                state = (degree, keys)
                if state not in schemes:
                    if degree < 0:
                        schemes[state] = length
                    else:
                        if degree not in evals:
                            evals[degree] = evaluations(degree, triangles, contacts)
                        rows = [row for key in keys for row in evals[degree][key]]
                        schemes[state] = length - rank(rows)
                defect = schemes[state]
                if not defect:
                    break  # Homogeneous evaluation stays surjective in higher degree.
                defects[quartic, n, light, length, degree, defect] += comb(15 - n, light)
                if quartic == 5 and n == 7:
                    mixed_supports.add(heavy)
                if quartic == 0:
                    for name, (allowed, _) in modes.items():
                        free = (allowed & ~heavy).bit_count()
                        if not (heavy & ~allowed) and free >= light:
                            defects[name] += defect * comb(free, light)

    for name, (_, expected) in modes.items():
        assert defects.pop(name) == expected
        print(name, expected)
    for key, count in sorted(defects.items()):
        print(key, count)
    assert defects == {(0, 3, 0, 1, -1, 1): 20,
                       (0, 6, 0, 4, 1, 1): 15,
                       (5, 4, 0, 8, 3, 1): 9,
                       (5, 7, 0, 15, 5, 1): 6}
    assert mixed_supports == {BIT[gap] + sum(BIT[cell] for cell in CELLS if set(cell) & set(gap))
                              for gap in GAPS}


if __name__ == '__main__':
    main()
