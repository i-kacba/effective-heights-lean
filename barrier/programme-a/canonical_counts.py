"""Exact graph weights for ordinary and canonical intersections."""

from collections import Counter
from itertools import combinations


EDGES = tuple((r, c+3) for r in range(3) for c in range(3))


def connected(edges):
    reached = {0}
    for _ in range(5):
        for u, v in edges:
            if u in reached or v in reached:
                reached.update((u,v))
    return len(reached) == 6


def cycle_size(removed):
    remaining = set(EDGES) - set(removed)
    if not connected(remaining):
        return 0
    return sum(connected(remaining-{edge}) for edge in remaining)


if __name__ == "__main__":
    bases = [J for J in combinations(EDGES,4) if connected(set(EDGES)-set(J))]
    assert len(bases)==81
    triples = [J for J in combinations(EDGES,3) if len({r for r,c in J})==3]
    counts = Counter(cycle_size(J) for J in triples)
    assert counts == {0:3, 4:18, 6:6}
    print("four-edge bases", len(bases))
    print("three-row minors by complementary cycle length", dict(sorted(counts.items())))
    print("degree", 3**5*sum(n*k for k,n in counts.items()))
    print("arithmetic genus", 1+3**5*sum(n*(k-1) for k,n in counts.items() if k))
