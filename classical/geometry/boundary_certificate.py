"""Boundary-repair checks: all signed supports and the degree-12 cross."""

from collections import Counter
from itertools import combinations, product
from math import prod

EDGES = tuple(product(range(3), range(3, 6)))


def reachable(arcs, start):
    seen = {start}
    while True:
        larger = seen | {v for u, v in arcs if u in seen}
        if larger == seen:
            return seen
        seen = larger


def contracted(pattern):
    directed = [(u, v) if sign > 0 else (v, u)
                for (u, v), sign in zip(EDGES, pattern) if sign]
    if any(u not in reachable(directed, v) for u, v in directed):
        return None
    undirected = directed + [(v, u) for u, v in directed]
    component = [min(reachable(undirected, v)) for v in range(6)]
    return [(component[u], component[v]) for (u, v), sign in zip(EDGES, pattern) if not sign]


def cycle_spaces(edges):
    # For one or two edges, test all small signed vectors. The incidence
    # matrix of a graph is totally unimodular, so these span the cycle space.
    return [weights for weights in product((-1, 0, 1), repeat=len(edges))
            if any(weights) and all(sum(w*((u == vertex)-(v == vertex))
                   for w, (u, v) in zip(weights, edges)) == 0 for vertex in range(6))]


support_counts = Counter()
counts = Counter()
for pattern in product((-1, 0, 1), repeat=9):
    remaining = contracted(pattern)
    if remaining is None:
        continue
    support_counts[9-len(remaining)] += 1
    for u, v in remaining:
        assert bool(cycle_spaces([(u, v)])) == (u == v)
        if u == v:
            counts['one loop'] += 1
    for first, second in combinations(remaining, 2):
        moves = [vector for vector in cycle_spaces([first, second]) if all(vector)]
        both_loops = first[0] == first[1] and second[0] == second[1]
        parallel = first[0] != first[1] and set(first) == set(second)
        assert len(moves) == (4 if both_loops else 2 if parallel else 0)
        if both_loops:
            counts['two loops'] += 1
        if parallel:
            counts['two parallel nonloops'] += 1

assert support_counts == {0: 1, 4: 18, 6: 48, 7: 108, 8: 216, 9: 102}
assert counts == {'one loop': 468, 'two loops': 144, 'two parallel nonloops': 144}
print('feasible signed supports by number of boundary edges:', dict(sorted(support_counts.items())))
print('moving sets across all signed supports:', dict(counts))

P, Q = (20, 20, 25), (0, 0, 9)
M = [[p-q for q in Q] for p in P]
S = sum(P)-sum(Q)
e2 = sum(P[i]*P[j]-Q[i]*Q[j] for i, j in combinations(range(3), 2))
D = e2*e2 - 4*S*(prod(P)-prod(Q))
ell = [[prod(M[i][k] for k in range(3) if k != j)
        + prod(M[k][j] for k in range(3) if k != i) - S*M[i][j]
        for j in range(3)] for i in range(3)]
assert D == -280000
assert ell == [[-400, -400, -40], [-400, -400, -40], [-600, -600, -150]]
assert all(entry*entry != D for row in ell for entry in row)
print('referee cross: D =', D, 'and moving traces', ell[0][2], ell[2][0])
