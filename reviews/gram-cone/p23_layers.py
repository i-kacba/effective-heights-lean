"""Referee check of PART2 §4: chain length, crossing edge pairs and the scalar constants.

Independent of the author's gap_count.py: instead of enumerating admissible masks,
enumerate every depth profile on the nine cells with values 0..4 that obeys the
finite-place rule of SPEC §2 (on every transversal the minimum is attained at least
twice), and read off levels, cuts, crossing transversals and low edges directly.

Run from the repository root:  nice -n 19 python3 -B reviews/gram-cone/p23_layers.py
"""
from itertools import combinations, permutations, product
from math import log, sqrt, exp

TRANSVERSALS = [tuple(3 * i + s[i] for i in range(3)) for s in permutations(range(3))]


def admissible(e):
    for t in TRANSVERSALS:
        d = sorted(e[c] for c in t)
        if d[0] != d[1]:
            return False
    return True


def layers():
    max_levels = 0
    worst_ratio = 0.0
    pairs = set()
    cuts_seen = set()
    min_crossing = 9
    for e in product(range(5), repeat=9):
        if not admissible(e):
            continue
        levels = sorted(set(e))
        max_levels = max(max_levels, len(levels))
        if len(levels) > 1:
            gaps = [b - a for a, b in zip(levels, levels[1:])]
            worst_ratio = max(worst_ratio, (levels[-1] - levels[0]) / max(gaps))
        for c in levels[:-1]:
            high = frozenset(i for i in range(9) if e[i] > c)
            if high in cuts_seen:
                continue
            cuts_seen.add(high)
            crossing = [t for t in TRANSVERSALS if sum(i in high for i in t) == 1]
            min_crossing = min(min_crossing, len(crossing))
            edges = [tuple(sorted(i for i in t if i not in high)) for t in crossing]
            for u, v in combinations(edges, 2):
                pairs.add(frozenset((u, v)))
    return max_levels, worst_ratio, len(cuts_seen), min_crossing, len(pairs)


def F_star(h):
    small = sum(log(p) / (p - 1) for p in (2, 3, 5, 7))
    return (2673 * log(1 + 62.5 * h) + 6 * log(3) + 6 * small
            + 16 * (log(12 * (1 + 188 * h)) + 2) + 6)


def larger_root(k, A0):
    # larger root of u = k*log(4u/A0), by bisection on [k, 1000]
    f = lambda u: u - k * log(4 * u / A0)
    lo, hi = k * 2.0, 1000.0
    assert f(lo) < 0 < f(hi)
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return lo


if __name__ == "__main__":
    lv, ratio, ncuts, mincross, npairs = layers()
    print("max distinct levels", lv, "(so at most", lv - 1, "gaps); max spread/largest gap", ratio)
    print("distinct nontrivial cuts", ncuts, "; min crossing transversals per cut", mincross)
    print("unordered pairs of low edges on a common cut", npairs)
    assert (lv, ncuts, mincross, npairs) == (4, 48, 2, 99) and ratio <= 3

    print("F*(40000) =", F_star(40000))
    h = 40000.0
    for _ in range(200):
        h = F_star(h)
    print("fixed point of F* (B = 0):", h)
    delta = log(2 + sqrt(8)) / 6
    logH = (F_star(40000) - 6) + 2 * delta + 5.0256 + log(8) / 6
    print("log H_T <", logH, "; 2 log Z <", 8 * logH + (2 / 3) * log(12))
    big = 9776779
    print("F*(9776779) =", F_star(big), "; (big - F*(big))/2 =", (big - F_star(big)) / 2)

    A0 = sqrt(3) / 2 * 0.074
    for k in (1, 2):
        u = larger_root(k, A0)
        print("k =", k, "root u =", u, "-> 8u + (2/3)log 12 =", 8 * u + (2 / 3) * log(12))
    print("elementary point h=2S=logH=4:", exp(4), "< 16/A0 =", 16 / A0, "; 2 log Z bound", 32 + (2 / 3) * log(12))
    print("S = 0 estimate:", 8 * (5.0256 + log(8) / 6) + (2 / 3) * log(12),
          "; with the 2*delta term:", 8 * (2 * delta + 5.0256 + log(8) / 6) + (2 / 3) * log(12))
    print("equal-budget cutoff for 27.6:", (27.6 - (2 / 3) * log(12)) / 8,
          "; for 2 log(10^6) =", 2 * log(1e6), ":", (2 * log(1e6) - (2 / 3) * log(12)) / 8)
