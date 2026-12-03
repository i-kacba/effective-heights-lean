"""Necessary real-log test for all rational order-two shifts of the Part 3 lattice."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from pathlib import Path
import sys

from mixed_sections import WEIGHTS, ec_add

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "coupled-packets"))
from real_log_screen import ADD, AXIS_TEMPLATES, LINES, det, feasible_with_offsets


def cases(offsets):
    same = []
    opposite = []
    shifted_same = []
    shifted_opposite = []
    for i, j in combinations(range(9), 2):
        vi, vj = WEIGHTS[i], WEIGHTS[j]
        if vi == vj:
            (same if offsets[i] == offsets[j] else shifted_same).append((i, j))
        if vi == (-vj[0], -vj[1]):
            (opposite if offsets[i] == offsets[j] else shifted_opposite).append((i, j))
    if len(same) > 1 or len(opposite) > 2:
        return
    if any(not any(i in line and j in line for line in LINES) for i, j in same):
        return
    if any(any(i in line and j in line for line in LINES) for i, j in opposite):
        return
    axes = [(axis, ADD[i][axis]) for i, j in opposite
            for axis in (0, 1) if ADD[i][axis] == ADD[j][axis]]
    if len({axis for axis, _ in axes}) != len(axes):
        return
    sign_options = {-1, 1}
    needs = {}
    for packet in LINES:
        a, b, c = [WEIGHTS[i] for i in packet]
        word = (det(b, c), det(c, a), det(a, b))
        d = gcd(*word)
        assert d
        word = tuple(x//d for x in word)
        if sum(x*offsets[i] for i, x in zip(packet, word)) % 2:
            continue
        canonical = min(sorted(word), sorted(-x for x in word))
        if canonical == [-1, -1, 1]:
            sign_options &= {-1}
            special = next(i for i, x in enumerate(word)
                           if all(word[j]*x < 0 for j in range(3) if j != i))
        elif canonical == [-2, 1, 1]:
            sign_options &= {1}
            special = next(i for i, x in enumerate(word) if abs(x) == 2)
        else:
            continue
        for j, i in enumerate(packet):
            if needs.setdefault(i, j == special) != (j == special):
                return

    for first, S, diffs, sums in AXIS_TEMPLATES:
        if any(first[axis] != k for axis, k in axes):
            continue
        if any((i in S) != value for i, value in needs.items()):
            continue
        if any(i in S or j in S for i, j in same):
            continue
        if any((i in S) == (j in S) for i, j in opposite+shifted_same):
            continue
        if any((i in S) != (j in S) for i, j in shifted_opposite):
            continue
        for sign in sign_options:
            if sign == -1 or len(S) == 3:
                yield S, sign, diffs, sums


def small_image(p, images):
    """All reductions are O or the nonzero point of order two."""
    for a, b in (*((j, 1) for j in range(p)), (1, 0)):
        lead = [(a*x+b*y) % p for x, y in WEIGHTS]
        for packet in LINES:
            nonzero = [i for i in packet if images[i]]
            if not nonzero:
                error = sum(lead[i]**3 for i in packet)
            elif len(nonzero) == 2:
                error = sum(lead[i] for i in nonzero)
            else:
                break
            if error % p:
                break
        else:
            return True
    return False


def cyclic_group(p, b):
    for x, y in product(range(p), repeat=2):
        if (y*y-x**3-b) % p:
            continue
        generator = (x, y)
        group = [None]
        point = generator
        while point is not None:
            group.append(point)
            point = ec_add(point, generator, p)
        if len(group) == p+1:
            return group
    raise ValueError("no generator")


def local_pass(p, offsets):
    """Good and bad inert reduction for a twist with rational 2-torsion."""
    for u, v in product(range(2), repeat=2):
        images = [(u*a+v*b+k) % 2 for (a,b), k in zip(WEIGHTS, offsets)]
        if small_image(p, images):
            return True
    n = p+1
    ns = next(k for k in range(1, p) if not any((j*j-k) % p == 0 for j in range(p)))
    for b in (1, ns):
        group = cyclic_group(p, b)
        for u, v in product(range(n), repeat=2):
            if u % (n//2) == 0 and v % (n//2) == 0:
                continue
            images = [group[(u*a+v*c+k*(n//2)) % n]
                      for (a,c), k in zip(WEIGHTS, offsets)]
            yz = [(1, 0) if P is None else (P[1],1) for P in images]
            for i, j, k in LINES:
                a, z = yz[i]
                c, s = yz[j]
                d, t = yz[k]
                if (a*c*t+a*d*s+c*d*z+b*z*s*t) % p:
                    break
            else:
                return True
    return False


def main():
    counts = Counter()
    for labels in product(range(2), repeat=7):
        offsets = (*labels[:5], 0, *labels[5:], 0)
        shifts = tuple(Fraction(t, 2) for t in offsets)
        viable = feasible_with_offsets(WEIGHTS, shifts, cases(offsets))
        counts[viable] += 1
        if viable:
            failure = next((p for p in (5,11,17,23,29,41,47,53,59,71,83)
                            if not local_pass(p, offsets)), None)
            print(offsets, "inert obstruction", failure, flush=True)
    print("order-two rational shifts rejected by real test / left:", counts[False], counts[True])


if __name__ == "__main__":
    main()
