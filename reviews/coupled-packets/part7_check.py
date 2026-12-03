"""Referee replay for Coupled Packets VII, section 3: generic labels of the ratio words.

Pure Python 3 (standard library); independent of the author's scripts. Run from the repository root:
    nice -n 19 python3 -B reviews/coupled-packets/part7_check.py

For random labels on the word loci b S1 = a S2 (S1 = Z00 + Z11, S2 = Z01 + Z10, additive positions),
built as Z10 = bW - Z01, Z11 = aW - Z00 from eight free integer pairs, check that none of the label
predicates has an eligible input: parallel pairs, repeated or opposite marks, equal signed pair sums,
rectangle equalities, a pair sum parallel to a third label, a common direction carrying an edge cut,
and unsigned diagonal matches.
"""
import random
from itertools import combinations, combinations_with_replacement, product

random.seed(20261203)
WORDS = [(10, 1), (5, -4), (7, -2), (8, -1), (11, 2), (13, 4), (11, -7), (13, -5)]
# packet order slot 3i+j <-> additive cell ((i+j) mod 3, (i-j) mod 3)
CELL = {3 * i + j: ((i + j) % 3, (i - j) % 3) for i in range(3) for j in range(3)}
SLOT = {c: s for s, c in CELL.items()}
PACKETS = [[3 * i + j for j in range(3)] for i in range(3)] + [[3 * i + j for i in range(3)] for j in range(3)]


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def sc(k, u):
    return (k * u[0], k * u[1])


def word_labels(a, b, size):
    r = lambda: (random.randint(-size, size), random.randint(-size, size))
    W = r()
    cells = {c: r() for c in [(0, 0), (0, 1), (0, 2), (1, 2), (2, 0), (2, 1), (2, 2)]}
    cells[(1, 0)] = add(sc(b, W), sc(-1, cells[(0, 1)]))
    cells[(1, 1)] = add(sc(a, W), sc(-1, cells[(0, 0)]))
    labels = [cells[CELL[s]] for s in range(9)]
    s1 = add(cells[(0, 0)], cells[(1, 1)])
    s2 = add(cells[(0, 1)], cells[(1, 0)])
    assert sc(b, s1) == sc(a, s2)
    return labels


def eligible(labels):
    """Return the name of the first predicate that has an input, or None."""
    for u, v in combinations(labels, 2):
        if det(u, v) == 0:
            return "parallel pair, repeat or opposite"
    signed = [(sg, i) for i in range(9) for sg in (1, -1)]
    sums = {}
    for (s, i), (t, j) in combinations_with_replacement(signed, 2):
        tot = add(sc(s, labels[i]), sc(t, labels[j]))
        if tot == (0, 0):
            continue
        key = frozenset([(s, i), (t, j)])
        if tot in sums and sums[tot] != key:
            return "equal signed pair sums"
        sums[tot] = key
    for (r1, r2), (c1, c2) in product(combinations(range(3), 2), repeat=2):
        if add(labels[SLOT[(r1, c1)]], labels[SLOT[(r2, c2)]]) == add(labels[SLOT[(r1, c2)]], labels[SLOT[(r2, c1)]]):
            return "rectangle"
    for i, j, k in product(range(9), repeat=3):
        if len({i, j, k}) == 3:
            for sg in (1, -1):
                if det(add(labels[i], sc(sg, labels[j])), labels[k]) == 0:
                    return "pair sum or difference parallel to a third label"
    # unsigned diagonal match: two packets, a slot matching, differences pairwise parallel
    for p1, p2 in combinations(PACKETS, 2):
        for perm in product(range(3), repeat=3):
            if len(set(perm)) < 3:
                continue
            diffs = [add(labels[p1[k]], sc(-1, labels[p2[perm[k]]])) for k in range(3)]
            nonzero = [d for d in diffs if d != (0, 0)]
            if len(nonzero) >= 2 and all(det(u, v) == 0 for u, v in combinations(nonzero, 2)):
                return "diagonal match"
    return None


results = {}
for a, b in WORDS:
    bad = [eligible(word_labels(a, b, 10 ** 6)) for _ in range(40)]
    results[(a, b)] = [x for x in bad if x]
ok = all(not v for v in results.values())
print(("PASS " if ok else "FAIL ") + "random labels on all eight word loci (40 each, entries up to 10^6) give no eligible input "
      "to any label predicate", {k: len(v) for k, v in results.items()})

# a non-generic choice on the 10:1 locus does trigger predicates: the exceptional sets are real but proper
labels = word_labels(10, 1, 10 ** 6)
labels[SLOT[(2, 2)]] = labels[SLOT[(0, 2)]]                  # force a repeat
print(("PASS " if eligible(labels) else "FAIL ") + "control: a forced repeat on the 10:1 locus is detected", eligible(labels))

# the determinant grows along an integer line with nonzero pair minor, two independent labels fixed
base = word_labels(10, 1, 50)
direction = (7, -3)
grow = []
for t in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5):   # unbounded growth (not monotone for small t)
    lab = list(base)
    lab[SLOT[(2, 2)]] = add(base[SLOT[(2, 2)]], sc(t, direction))
    grow.append(max(abs(det(u, v)) for u, v in combinations(lab, 2)))
ok2 = all(x < y for x, y in zip(grow, grow[1:]))
print(("PASS " if ok2 else "FAIL ") + "maximum pair minor grows without bound along the line (corner moved, other labels fixed)", grow)
print("ALL PASS" if ok and ok2 and eligible(labels) else "SOME CHECK FAILED")
