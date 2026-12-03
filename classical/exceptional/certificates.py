"""Finite certificates for the physical exceptional-fibre analysis."""

from itertools import combinations


def graph_rank(edges):
    groups = [{vertex} for vertex in range(6)]
    for i, j in edges:
        left = next(group for group in groups if i in group)
        right = next(group for group in groups if j in group)
        if left is not right:
            left.update(right)
            groups.remove(right)
    return 6 - len(groups)


edges = [(i, j) for i in range(3) for j in range(3, 6)]
minimum_ranks = []
for retained in range(10):
    omitted_count = 9 - retained
    minimum_ranks.append(min(
        4 - omitted_count + graph_rank(omitted)
        for omitted in combinations(edges, omitted_count)
    ))
assert minimum_ranks == [0, 1, 2, 2, 3, 3, 4, 4, 4, 4]


def anomaly_types(index):
    return [(e, h, 9-h) for e in range(1, 4) for h in range(e+1, 9)
            if e > index + h - 9]


assert anomaly_types(6) == [(1, 2, 7), (1, 3, 6), (2, 3, 6), (2, 4, 5), (3, 4, 5), (3, 5, 4)]
assert anomaly_types(7) == [(1, 2, 7), (2, 3, 6), (3, 4, 5)]
for index in (6, 7):
    for dimension in range(1, 4):
        for span in range(dimension, 9):
            if dimension > index + span - 9:
                assert minimum_ranks[9-span] > 4-dimension


def cross_options(center):
    i, j = divmod(center, 3)
    row = {3*i + k for k in range(3) if k != j}
    col = {3*k + j for k in range(3) if k != i}
    for discarded in sorted(row | col):
        yield tuple(0 if k == discarded else int(k in row) - int(k in col) for k in range(9))


def insert_row(basis, row):
    vector = [entry % 3 for entry in row]
    for pivot, other in basis:
        factor = vector[pivot]
        if factor:
            vector = [(entry - factor * base) % 3 for entry, base in zip(vector, other)]
    pivot = next((i for i, entry in enumerate(vector) if entry), None)
    if pivot is None:
        return basis
    factor = vector[pivot]
    new_row = tuple(entry * factor % 3 for entry in vector)
    return tuple(sorted((*basis, (pivot, new_row))))


def check_crosses(depth=0, basis=()):
    if len(basis) >= 6:
        return 4**(9-depth)
    assert depth < 9, ('rank too small', basis)
    return sum(check_crosses(depth+1, insert_row(basis, row)) for row in cross_options(depth))


assert check_crosses() == 4**9

# Product-principal and Segre polarizations, then the degree bound in the report.
principal_degree = 24 * 81 * 3**5
seg_degree = 3**4 * principal_degree
first_cut = 2 * seg_degree // 3
exponent = (81 * 13 + 1)**2
assert (principal_degree, seg_degree, first_cut) == (472392, 38263752, 25509168)
assert exponent == 1110916

print('quotient rank floor:', minimum_ranks)
print('candidate physical dimension triples:', anomaly_types(6), anomaly_types(7))
print('all', 4**9, 'three-arm patterns have rank at least six over F_3')
print('Segre degree bound for maximal anomalies:', f'{first_cut}^{exponent}')
