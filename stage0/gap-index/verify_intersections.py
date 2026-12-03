"""Exact four-wedge blocks and Siu margin for the eighteen Fermat marks."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb

from verify_wedges import VERTICES, char_mask, character_sum


VARIABLES = (1, 2, 4, 5)
ZERO = (0,) * len(VARIABLES)
FORMS = {0: {ZERO: 1}, 3: {}}  # P_0 = 1, Q_0 = 0
for index, vertex in enumerate(VARIABLES):
    FORMS[vertex] = {tuple(int(i == index) for i in range(len(VARIABLES))): 1}


def add(left, right, sign=1):
    result = left.copy()
    for m, coefficient in right.items():
        result[m] = result.get(m, 0) + sign * coefficient
        if not result[m]:
            del result[m]
    return result


def multiply(left, right):
    result = defaultdict(int)
    for m, a in left.items():
        for n, b in right.items():
            result[tuple(i + j for i, j in zip(m, n))] += a * b
    return {m: a for m, a in result.items() if a}


def determinant(rows):
    if len(rows) == 1:
        return rows[0][0]
    result = {}
    for j, entry in enumerate(rows[0]):
        if entry:
            minor = determinant(tuple(row[:j] + row[j + 1:] for row in rows[1:]))
            result = add(result, multiply(entry, minor), (-1)**j)
    return result


def differential(triangle):
    a, b, c = triangle
    row = {a: add(FORMS[b], FORMS[c], -1),
           b: add(FORMS[c], FORMS[a], -1),
           c: add(FORMS[a], FORMS[b], -1)}
    return tuple(row.get(v, {}) for v in VARIABLES)


def mask(indices):
    return sum(1 << i for i in indices)


def main():
    names = tuple(t for t in combinations(VERTICES, 3) if t not in ((0, 1, 2), (3, 4, 5)))
    rows = tuple(differential(t) for t in names)
    groups = defaultdict(list)
    bases = set()
    for J in combinations(range(18), 4):
        det = determinant(tuple(rows[j] for j in J))
        if not det:
            continue
        key = character_sum((char_mask(combinations(names[j], 2)), None, 0) for j in J)
        groups[key].append((J, det))
        bases.add(mask(J))
    assert len(bases) == 2151
    assert Counter(map(len, groups.values())) == {1: 2133, 2: 9}
    for group in groups.values():
        if len(group) == 2:
            (J, det_j), (K, det_k) = group
            assert not (set(J) & set(K))
            support_j = Counter(e for j in J for e in combinations(names[j], 2))
            support_k = Counter(e for k in K for e in combinations(names[k], 2))
            assert support_j == support_k and set(support_j.values()) == {1}
            assert det_j == det_k or not add(det_j, det_k)
            print('collision:', J, K, '+' if det_j == det_k else '-')

    unique_bases = {mask(group[0][0]) for group in groups.values() if len(group) == 1}
    triple_weight = Counter(mask(j for j in range(18) if b & (1 << j) and j != i)
                            for b in bases for i in range(18) if b & (1 << i))
    histogram = Counter()
    attained = False
    for I in combinations(range(18), 10):
        v = sum(triple_weight[mask(J)] for J in combinations(I, 3))
        assert v > 0
        u = total = 0
        for J in combinations(I, 4):
            b = mask(J)
            u += b in unique_bases
            total += b in bases
        ratio = Fraction(u, v)
        assert ratio >= Fraction(35, 531)
        if ratio == Fraction(35, 531):
            histogram[u, v, total] += 1
            attained |= u == total
    assert attained
    degree = 24 * 3**6 * len(bases)
    rounded = Fraction(35, 531) * Fraction(92**8, 108**6)
    assert rounded > 120
    print('M^4 =', degree, 'Segre degree =', 3**4 * degree)
    print('sharp ratio = 35/531; attaining (u, v, total):', dict(histogram))
    print('rounded lower bound =', rounded, 'approximately', float(rounded))


if __name__ == '__main__':
    main()
