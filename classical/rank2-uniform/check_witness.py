"""Verify the Gram/metric witness independently using rational arithmetic."""

import json
import sys
from fractions import Fraction as F
from itertools import combinations, permutations
from math import lcm


def inner(x, y):
    return x[0]*y[0] + x[1]*y[1]


def check(data):
    v = [tuple(map(F, xy)) for xy in data["points"]]
    weights = [tuple(map(F, row)) for row in data["singleton_masses"]]
    assert len(v) == len(set(v)) == len(weights) == 9
    assert all(len(m) == 4 and min(m) >= 0 and sum(m) == 1 for m in weights)
    assert not set(v) & {(-x, -y) for x, y in v}
    assert v[0][0]*v[1][1] != v[0][1]*v[1][0]
    gram = [[inner(x, y) for y in v] for x in v]
    assert all(gram[i][i] == 1 for i in range(9))

    reconstructed = [[F(int(i == j)) for j in range(9)] for i in range(9)]
    for cell in range(9):
        i, j = divmod(cell, 3)
        neighbors = []
        for perm in permutations(range(3)):
            if perm[i] == j:
                a, b = [3*r+perm[r] for r in range(3) if r != i]
                neighbors.append((a, b))
        for item, (a, b) in enumerate(neighbors):
            contribution = sum(m*(1 if ((k >> (1-item)) & 1) == 0 else F(-1, 2))
                               for k, m in enumerate(weights[cell]))
            reconstructed[a][b] += contribution
            reconstructed[b][a] += contribution
    for a, b in combinations(range(9), 2):
        i, j = divmod(a, 3)
        r, s = divmod(b, 3)
        if i != r and j != s:
            assert reconstructed[a][b] == gram[a][b]

    cut_weight = F(data["balanced_cut_weight"])
    cuts = [{i, 3+j} for i in range(3) for j in range(3)]
    assert all(len(cut & {0, 1, 2}) == len(cut & {3, 4, 5}) for cut in cuts)
    d = [[sum(cut_weight for cut in cuts if (a in cut) != (b in cut))
          for b in range(6)] for a in range(6)]
    assert all(d[i][3+j] == 1 for i in range(3) for j in range(3))
    for a, b, c in combinations(range(6), 3):
        assert 2*max(d[a][b], d[a][c], d[b][c]) <= d[a][b]+d[a][c]+d[b][c]
    for five in combinations(range(6), 5):
        for plus in combinations(five, 3):
            minus = set(five) - set(plus)
            assert (sum(d[a][b] for group in (plus, minus)
                        for a, b in combinations(group, 2))
                    <= sum(d[a][b] for a in plus for b in minus))

    diameters = {"row": F(0), "column": F(0)}
    detours = {}
    for a, b in combinations(range(9), 2):
        i, j = divmod(a, 3)
        r, s = divmod(b, 3)
        if i != r and j != s:
            continue
        axis, center, end = ("row", i, (3+j, 3+s)) if i == r else ("column", j+3, (i, r))
        x, y = end
        g = gram[a][b]
        assert max(2*g, -g) <= d[x][y] <= 2
        # The independent zero-cell local layers can split this
        # whole mixed depth between the two pairing phases.
        phase_one = (d[x][y]/2-g)*F(2, 3)
        assert 0 <= phase_one <= d[x][y]
        assert -phase_one+(d[x][y]-phase_one)/2 == g
        detour = d[center][x]+d[center][y]-d[x][y]
        assert 0 <= detour <= 2-2*g
        detours[a, b] = detour
        diameters[axis] = max(diameters[axis], 2-2*g)
    for i in range(3):
        for j in range(3):
            rectangle = [3*r+s for r in range(3) if r != i for s in range(3) if s != j]
            assert 2*d[i][3+j] <= sum(detours.get((a, b), 0)
                                      for a, b in combinations(rectangle, 2))
    assert all(q >= 1 and 100*q > 1 for q in diameters.values())

    # This required hard word fails in the stronger arithmetic model.
    # The anti-diagonal through the upper-left cell has only colour zero.
    c, a, b = 0, 5, 7
    hard_word = tuple(v[a][i]+v[b][i]-2*v[c][i] for i in range(2))
    demand = (1+2*gram[a][b])/3
    assert 0 < inner(hard_word, hard_word) < demand
    print("Rank-two Gram/metric witness checked. Both q >= 1.")
    print("Hard word height:", inner(hard_word, hard_word), "phase-one demand:", demand)

    if v[0] != (1, 0):
        x, y = v[1], v[2]
        area = x[0]*y[1]-x[1]*y[0]
        assert area
        s, t = y[1]/area, -x[1]/area
        multiple = lcm(s.denominator, t.denominator)
        assert all(multiple*(s*x[i]+t*y[i]) == multiple*(1-i) for i in range(2))
        short = (multiple*(v[0][0]-1), multiple*v[0][1])
        assert 0 < inner(short, short)
        print("Generated lattice has mu <=", inner(short, short))


if __name__ == "__main__":
    check(json.load(sys.stdin))
