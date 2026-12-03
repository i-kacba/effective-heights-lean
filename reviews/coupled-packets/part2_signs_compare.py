"""Referee check: the sign/axis screen of bounded.cpp (signs_pass) against a direct
implementation of the same mathematical condition (Part I, section 5).

The condition: there exist orderings of the additive rows and of the additive
columns (cell (i,j) of the packet array has additive coordinates (i+j, i-j) mod 3)
and a set S of positive-ordinate cells such that
  * S meets each packet (row/column of the packet array) at most once,
  * |S| = 3 if a C packet is present (D > 0), S nonempty if an A packet is present,
  * each opposite pair has exactly one member in S and lies on the SMALLEST
    additive row (resp. column) of the axis it shares,
  * each equal pair has both or neither member in S,
  * forced slots of A/C packets: S meets that packet exactly in its slot,
  * S is a lower set of the grid ordered by (row rank, column rank).
Only the combinatorial data (opp pairs, eq pairs, forced slots, nA, nC) enter, so
the two implementations can be compared on every such datum, not only on boards.

signs_pass_port is a line-by-line port of Search::signs_pass in bounded.cpp.
Usage: python3 -B part2_signs_compare.py
"""
from itertools import combinations, permutations, product
import random

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8)]


def axis(i, j):
    r, c, s, t = i // 3, i % 3, j // 3, j % 3
    if (r + c - s - t + 6) % 3 == 0:
        return 0
    if (r - c - s + t + 6) % 3 == 0:
        return 1
    return -1


def star(i, j):
    return i // 3 == j // 3 or i % 3 == j % 3


def signs_pass_port(opp, eq, pos, nA, nC):
    for r in permutations(range(3)):
        for c in permutations(range(3)):
            ok = True
            for i, j in opp:
                a = (i // 3 + i % 3) % 3
                b = (i // 3 - i % 3 + 3) % 3
                if (a != r[0]) if axis(i, j) == 0 else (b != c[0]):
                    ok = False
                    break
            if not ok:
                continue
            ordv = [None] * 9
            for i in range(9):
                ordv[3 * ((r[i // 3] + c[i % 3]) * 2 % 3) + ((r[i // 3] - c[i % 3] + 3) * 2 % 3)] = i
            sizes = [0, 1, 2, 3, 1, 2, 3]
            for z in range(7):
                n = sizes[z]
                if nC and n != 3:
                    continue
                if nA and n == 0:
                    continue
                mask = 0
                for j in range(n):
                    mask |= 1 << ordv[j if z < 4 else 3 * j]
                if any(((mask >> i) & 1) == ((mask >> j) & 1) for i, j in opp):
                    continue
                if any(((mask >> i) & 1) != ((mask >> j) & 1) for i, j in eq):
                    continue
                bad = False
                for k in range(6):
                    if pos[k] >= 0:
                        for j in LINES[k]:
                            if bool(mask & (1 << j)) != (j == pos[k]):
                                bad = True
                if bad:
                    continue
                return True
    return False


ADD = [((i // 3 + i % 3) % 3, (i // 3 - i % 3) % 3) for i in range(9)]


def direct(opp, eq, pos, nA, nC):
    forced = {}
    for k in range(6):
        if pos[k] >= 0:
            for j in LINES[k]:
                if forced.get(j, j == pos[k]) != (j == pos[k]):
                    return False
                forced[j] = (j == pos[k])
    opp_axes = [(axis(i, j), ADD[i][axis(i, j)]) for i, j in opp]
    for size in range(4):
        if nC and size != 3:
            continue
        if nA and size == 0:
            continue
        for S in combinations(range(9), size):
            S = set(S)
            if any(forced.get(k, k in S) != (k in S) for k in range(9)):
                continue
            if any(star(i, j) for i, j in combinations(S, 2)):
                continue
            if any((i in S) == (j in S) for i, j in opp):
                continue
            if any((i in S) != (j in S) for i, j in eq):
                continue
            for ro in permutations(range(3)):
                for co in permutations(range(3)):
                    if any((ro, co)[a][0] != val for a, val in opp_axes):
                        continue
                    rank = [(ro.index(ADD[k][0]), co.index(ADD[k][1])) for k in range(9)]
                    if any(rank[j][0] <= rank[i][0] and rank[j][1] <= rank[i][1]
                           for i in S for j in range(9) if j not in S):
                        continue
                    return True
    return False


def all_data():
    """Every combinatorial datum that can arise on a board: opp pairs (non-star,
    distinct axis families, <= 2), eq pair (star, <= 1, disjoint from opp cells),
    forced slots on A or C packets (not both kinds)."""
    nonstar = [(i, j) for i, j in combinations(range(9), 2) if not star(i, j)]
    starp = [(i, j) for i, j in combinations(range(9), 2) if star(i, j)]
    opps = [()]
    opps += [(p,) for p in nonstar]
    opps += [(p, q) for p, q in combinations(nonstar, 2) if axis(*p) != axis(*q)]
    eqs = [()] + [(p,) for p in starp]
    for opp in opps:
        for eq in eqs:
            yield opp, eq


def main():
    random.seed(7)
    mismatch = {"port rejects, direct accepts": 0, "port accepts, direct rejects": 0}
    examples = []
    total = 0
    for opp, eq in all_data():
        # forced slots: none, or one A packet / one C packet / two parallel A packets
        posopts = [([-1] * 6, 0, 0)]
        for k in range(6):
            for slot in LINES[k]:
                p = [-1] * 6
                p[k] = slot
                posopts.append((p, 1, 0))
                posopts.append((p, 0, 1))
        for pos, nA, nC in posopts:
            total += 1
            a = signs_pass_port(opp, eq, pos, nA, nC)
            b = direct(opp, eq, pos, nA, nC)
            if a != b:
                key = "port rejects, direct accepts" if b else "port accepts, direct rejects"
                mismatch[key] += 1
                if b and len(examples) < 5:
                    examples.append((opp, eq, pos, nA, nC))
    print("data tested", total)
    print(mismatch)
    for e in examples:
        print("  example (opp, eq, pos, nA, nC):", e)


if __name__ == "__main__":
    main()
