"""Exact graph counts for the nine-coordinate grid image."""

from collections import Counter
from itertools import combinations, permutations


def components(edges):
    groups = [{vertex} for vertex in range(6)]
    for first, second in edges:
        left = next(group for group in groups if first in group)
        right = next(group for group in groups if second in group)
        if left is not right:
            left.update(right)
            groups.remove(right)
    return len(groups)


def parity(permutation):
    return sum(permutation[i] > permutation[j] for i, j in combinations(range(3), 2)) % 2


transversals = sorted(permutations(range(3)), key=parity)
cell_to_edge = {}
for i in range(3):
    for j in range(3):
        endpoints = tuple(k for k, transversal in enumerate(transversals) if transversal[i] == j)
        assert len(endpoints) == 2 and endpoints[0] < 3 <= endpoints[1]
        cell_to_edge[i, j] = endpoints

edges = tuple(cell_to_edge.values())
assert set(edges) == {(i, j) for i in range(3) for j in range(3, 6)}

rank_counts = []
for retained_count in range(10):
    counts = Counter()
    for omitted in combinations(edges, 9 - retained_count):
        fibre_dimension = len(omitted) - 6 + components(omitted)
        counts[4 - fibre_dimension] += 1
    rank_counts.append(counts)

minimum_ranks = tuple(min(counts) for counts in rank_counts)
assert minimum_ranks == (0, 1, 2, 2, 3, 3, 4, 4, 4, 4)
assert rank_counts[4][4] == 81
minimum_spans = tuple(
    9 - max(q for q, rank in enumerate(minimum_ranks) if 4 - rank >= dimension)
    for dimension in range(1, 5)
)
assert minimum_spans == (4, 6, 8, 9)

for deleted in edges:
    remaining = set(edges) - {deleted}
    for first, second in combinations(remaining, 2):
        cut = components(remaining - {first, second}) > 1
        expected_cut = any(vertex in first and vertex in second for vertex in deleted)
        assert cut == expected_cut

print('minimum ranks:', minimum_ranks)
print('minimum coset dimensions:', minimum_spans)
print('spanning trees:', rank_counts[4][4])
print('grid degree:', 24 * 3**5 * rank_counts[4][4])
