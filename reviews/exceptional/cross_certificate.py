"""Referee check C: brute-force replay of the F_3 three-arm rank certificate.

Crosses are built from the actual transversal structure: the centre is a cell,
its row arms are the other two cells of its EVEN transversal and its column arms
the other two cells of its ODD transversal (a row and a column of the mark
table).  For every choice of one omitted arm at each of the nine centres
(4^9 = 262144 choices) the nine rows (+1 on retained row arms, -1 on retained
column arms) are reduced over F_3 by full Gaussian elimination, with no prefix
pruning.  Reported: the minimum rank and the rank distribution.
"""

from collections import Counter
from itertools import product

from common import CELLS, EVEN, ODD, cells_of


def rank3(rows):
    m = [list(r) for r in rows]
    rank = 0
    for col in range(9):
        piv = next((i for i in range(rank, len(m)) if m[i][col]), None)
        if piv is None:
            continue
        m[rank], m[piv] = m[piv], m[rank]
        if m[rank][col] == 2:
            m[rank] = [(2 * a) % 3 for a in m[rank]]
        for i in range(len(m)):
            if i != rank and m[i][col]:
                f = m[i][col]
                m[i] = [(a - f * b) % 3 for a, b in zip(m[i], m[rank])]
        rank += 1
    return rank


def cross_options():
    options = []
    for centre in CELLS:
        te = next(t for t in EVEN if centre in cells_of(t))
        to = next(t for t in ODD if centre in cells_of(t))
        row_arms = [c for c in cells_of(te) if c != centre]
        col_arms = [c for c in cells_of(to) if c != centre]
        opts = []
        for omitted in row_arms + col_arms:
            v = [0] * 9
            for c in row_arms:
                if c != omitted:
                    v[CELLS.index(c)] = 1
            for c in col_arms:
                if c != omitted:
                    v[CELLS.index(c)] = 2          # -1 mod 3
            opts.append(v)
        options.append(opts)
    return options


if __name__ == '__main__':
    options = cross_options()
    hist = Counter()
    for choice in product(range(4), repeat=9):
        hist[rank3([options[k][choice[k]] for k in range(9)])] += 1
    print('rank distribution over F_3 of the nine three-arm rows (all 4^9 choices):', dict(sorted(hist.items())))
    assert sum(hist.values()) == 4 ** 9 and min(hist) >= 6
    print('minimum rank', min(hist), '>= 6: no choice fits in a rank-four direction (at most 5 relations)')
    print('all assertions passed')
