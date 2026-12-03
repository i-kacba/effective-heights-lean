"""Exact arithmetic checks for the rarity bounds."""

from fractions import Fraction as Q
from itertools import combinations
from math import factorial


def exp_lower(x, terms=24):
    return sum((x**j / factorial(j) for j in range(terms + 1)), Q(0))


def supports_connected():
    # A nonempty subgraph of K3,3 with no valence-one vertex is connected
    # after removing isolated vertices. Each component with an edge has a cycle.
    cells = [(i, j) for i in range(3) for j in range(3)]
    passed = 0
    for size in range(1, 10):
        for edges in combinations(cells, size):
            graph = {i: set() for i in range(6)}
            for i, j in edges:
                graph[i].add(j + 3)
                graph[j + 3].add(i)
            if any(len(neighbors) == 1 for neighbors in graph.values()):
                continue
            seen = set()
            pending = [edges[0][0]]
            while pending:
                node = pending.pop()
                if node not in seen:
                    seen.add(node)
                    pending.extend(graph[node] - seen)
            assert all(not neighbors or node in seen for node, neighbors in graph.items())
            passed += 1
    return passed


def main():
    graph_degree = 12 * 3**4 * (1 + 9 * 6)**4
    for r, expected in ((2, 55), (3, 77), (4, 94)):
        words, cuts = 1 + r * (9 - r), 9 - r
        power = Q(r, 2) * (words + 4 * cuts) + 12
        assert expected - 1 < power <= expected
        print(f"rank {r}: primitive log-power {power}; rounded bound {expected}")
    assert graph_degree == 8_894_407_500
    assert exp_lower(Q(347, 500)) > 2 and exp_lower(Q(11, 10)) > 3
    assert Q(367, 1000) + Q(347, 1500) < Q(3, 5)
    assert 9 * Q(11, 10) + 16 * Q(347, 500) < 22
    assert 3 / Q(74, 1000) < 41
    cutoff = Q(138, 10)
    assert (1 + cutoff) / 200 == Q(74, 1000)
    assert cutoff / 36 - Q(27, 100) >= (1 + cutoff) / 200
    assert Q(1, 36) > Q(1, 200)
    assert 500**2 < 4 * 600 * 108 < 510**2
    assert exp_lower(Q(25, 4)) > 511
    assert 216 * Q(25, 4) - 108 + Q(108, 501) < 1243
    assert (3100 - 1)**2 > 4 * 600 * 4000
    assert exp_lower(Q(33, 4)) > 3100
    assert Q(1 + 216 * Q(33, 4), 4000) < Q(9, 20)
    assert 1 + Q(1244, 4000) == Q(1311, 1000) < Q(4, 3)
    print(f"graph degree upper bound {graph_degree}")
    print(f"{supports_connected()} nonempty supports with no vertex of valence one")
    print("PASS: class exponent, tangent bound, logarithmic powers, and support checks")


if __name__ == "__main__":
    main()
