"""Referee replay for Programme B, Part VIII, section 4 (lattice-only class-68 tests on the 37 labels).

Pure Python 3 (standard library); shares no code with the author's part8_delta7.py. Reads the published
ledger classical/coupled-packets/part6_delta7.txt. Run from the repository root:
    nice -n 19 python3 -B reviews/programme-b/part8_check.py
"""
import math
from collections import Counter
from fractions import Fraction
from itertools import combinations, product

ROWS = [20, 21, 25, 31, 32, 173, 174, 242, 243, 244, 271, 274, 294, 336, 371,
        *range(385, 404), 442, 446, 447]
ok_all = True


def check(name, cond, detail=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


def parse(line):
    # the line starts with a Python tuple of nine pairs
    head = line.split("))", 1)[0] + "))"
    nums = [int(t) for t in head.replace("(", " ").replace(")", " ").replace(",", " ").split()]
    return [tuple(nums[2 * i:2 * i + 2]) for i in range(9)]


lines = open("classical/coupled-packets/part6_delta7.txt").read().splitlines()
boards = {n: parse(lines[n - 1]) for n in ROWS}
check("37 distinct labels read from the ledger", len(boards) == 37 and len(set(map(tuple, boards.values()))) == 37)


def additive(b):
    # packet slot (i, j) -> additive cell ((i+j) mod 3, (i-j) mod 3)
    return {((i + j) % 3, (i - j) % 3): b[3 * i + j] for i in range(3) for j in range(3)}


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def index_of_span(vectors):
    """Index in Z^2 of the subgroup spanned by the vectors (0 if not of full rank)."""
    return math.gcd(*(abs(det(u, v)) for u, v in combinations(vectors, 2)))


def exponent_of_quotient(vectors):
    """Exponent of Z^2 / span: the larger invariant factor = index / gcd of all entries."""
    n = index_of_span(vectors)
    g = math.gcd(*(abs(x) for v in vectors for x in v))
    return n // g if n else 0


freq = Counter()
lattice_fail = 0
for n, b in boards.items():
    g = additive(b)
    idx, expo = [], []
    for transpose in (False, True):
        diffs = []
        for r in range(3):
            cells = [g[(c, r)] if transpose else g[(r, c)] for c in range(3)]
            diffs += [tuple(x - y for x, y in zip(u, v)) for u, v in combinations(cells, 2)]
        idx.append(index_of_span(diffs))
        expo.append(exponent_of_quotient(diffs))
    freq[tuple(idx)] += 1
    # class 68 needs a row residue of 3-primary order 9 in the image of Z^2/D_R on one axis
    lattice_fail += all(e % 9 != 0 for e in expo)
check("within-axis index pairs (rows, columns): (1,6):5, (6,1):10, (1,4):14, (4,1):5, (1,1):3",
      freq == Counter({(1, 6): 5, (6, 1): 10, (1, 4): 14, (4, 1): 5, (1, 1): 3}), str(dict(freq)))
check("on both axes Z^2/D has exponent prime to 3 or 3 only, so no class-68 (or 181, 199) row residue of order 9: all 37 fail",
      lattice_fail == 37)

# ratio screen: an additive rectangle whose diagonal label sums are proportional, b S1 = a S2, with a != b mod 9
passing = []
for n, b in boards.items():
    g = additive(b)
    bad = False
    for (r1, r2), (c1, c2) in product(combinations(range(3), 2), repeat=2):
        s1 = tuple(x + y for x, y in zip(g[(r1, c1)], g[(r2, c2)]))
        s2 = tuple(x + y for x, y in zip(g[(r1, c2)], g[(r2, c1)]))
        if det(s1, s2) != 0 or s2 == (0, 0):
            continue
        k = 0 if s2[0] else 1
        q = Fraction(s1[k], s2[k])                    # S1 = q S2, so b S1 = a S2 with a/b = q
        a, bb = q.numerator, q.denominator
        if (a - bb) % 9:
            bad = True
    if not bad:
        passing.append(n)
check("ratio screen (1): 32 of 37 have a proportional rectangle with a != b mod 9; passing 173, 174, 271, 274, 371",
      sorted(passing) == [173, 174, 271, 274, 371], str(sorted(passing)))

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
