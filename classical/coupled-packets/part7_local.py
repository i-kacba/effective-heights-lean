"""Direct finite-point replay of the determinant-eight and tagged-five cuts."""
from argparse import ArgumentParser
from ast import literal_eval
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from pathlib import Path
import sys

from torsion_residues import group

PACKETS = tuple(tuple(3*i+j for j in range(3)) for i in range(3))
PACKETS += tuple(zip(*PACKETS))


def dot(u, v):
    return u[0]*v[0]+u[1]*v[1]


def det(u, v):
    return u[0]*v[1]-u[1]*v[0]


def valuate(n, p):
    assert n
    order = 0
    while n % p == 0:
        n //= p
        order += 1
    return order


def readout(marks, line, B):
    (y, a), (z, b), (w, c) = [(1, 0) if marks[i] is None else (marks[i][1], 1)
                              for i in line]
    return y*z*c+y*w*b+z*w*a+B*a*b*c


def differential(board, marks, line):
    x = y = 0
    for i in line:
        if marks[i] is None:
            continue
        (b, r), (c, s) = [(1, 0) if marks[j] is None else (marks[j][1], 1)
                          for j in line if j != i]
        k = 3*marks[i][0]**2*(b*s+c*r)
        x += k*board[i][0]
        y += k*board[i][1]
    return x, y


def slope_failure(board, finite, flex, marks, p):
    equations = []
    for line, nonzero in zip(PACKETS, finite):
        if not nonzero:
            equations.append((line, 3))
        elif flex and len(nonzero) == 3:
            minority, = [i for i in nonzero if sum(marks[i] == marks[j] for j in nonzero) == 1]
            equations.append(((minority,), 1))
        else:
            equations.append((nonzero, 3 if flex else 1))
    for slope in [(1, 0), *((a, 1) for a in range(p))]:
        if all(not sum(dot(board[i], slope)**k for i in line) % p for line, k in equations):
            return False
    return True


def flex_failure(board, finite, marks, ramified, p):
    need = defaultdict(list)
    for line in finite:
        if len(line) != 3 or any(marks[i][0] for i in line):
            continue
        if ramified:
            return "fractional-depth"
        i, = [i for i in line if sum(marks[i] == marks[j] for j in line) == 1]
        x, y = board[i][:2]
        n = gcd(x, y)
        w = x//n, y//n
        if w < (0, 0):
            n = -n
            w = -w[0], -w[1]
        c, d = (det(w, board[j]) for j in line if j != i)
        if n*c*d % p:
            need[w].append((n, 2*marks[i][1]*(c*d)**3))
    for w, equations in need.items():
        if not any(all(((n*u)**3-b) % p == 0 for n, b in equations)
                   for u in range(1, p)):
            return "common-flex-coefficient"
        for line in finite:
            if len(line) != 2 or any(marks[i][0] for i in line):
                continue
            a, b = [sum(board[i][j] for i in line) for j in (0, 1)]
            if (a or b) and not det(w, (a, b)) and gcd(a, b) % p**2:
                return "cross-packet-flex-depth"
    return None


def all_flex_failure(board, marks, p):
    """Successive comparisons after cube-rooting the finite flex equations."""
    i = next(i for i in PACKETS[0]
             if sum(marks[i] == marks[j] for j in PACKETS[0]) == 1)
    x, y = board[i][:2]
    d = gcd(x, y)
    D = x//d, y//d
    axis = 0 if D[0] % p else 1
    h, k, z = [], [], []
    for line in PACKETS:
        j, = [j for j in line if sum(marks[j] == marks[l] for l in line) == 1]
        n = Fraction(board[j][axis], D[axis])
        a, b = [l for l in line if l != j]
        c, e = det(D, board[a]), det(D, board[b])
        if marks[j] != marks[i] or det(D, board[j]) or not (n.numerator*c*e % p):
            return None
        h.append(c*e/n)
        k.append(Fraction(board[a][axis], D[axis]*c)+Fraction(board[b][axis], D[axis]*e))
        z.append(Fraction(c**3+e**3))
    for name, row in (("flex-leading-product", h), ("flex-weighted-sum", k),
                      ("flex-cube-sum", z)):
        if len(set(row)) == 1:
            continue
        if len({a.numerator*pow(a.denominator, -1, p) % p for a in row}) > 1:
            return name
        return None
    return None


def good_failure(board, marks, finite, u, v, add, p):
    opposed = True
    for line, pair in zip(PACKETS, finite):
        if not pair:
            continue
        if len(pair) != 2 or add(*(marks[i] for i in pair)) is not None:
            opposed = False
            continue
        if not marks[pair[0]][0]:
            continue
        k, = [i for i in line if i not in pair]
        R = board[k][:2]
        S = tuple(sum(board[i][j] for i in pair) for j in range(2))
        if any(R) and any(S) and not det(R, S):
            if valuate(gcd(*S), p)-valuate(gcd(*R), p) <= 1:
                return "translated-depth"
    J = [differential(board, marks, line) for line in PACKETS]
    if opposed and any(det(a, b) % p for a, b in combinations(J, 2)):
        return "isolated-torsion-centre"
    if u == v:
        projection = [sorted((sum(board[i][:2]), board[i][2]) for i in line) for line in PACKETS]
        for i, j in combinations(range(6), 2):
            if projection[i] == projection[j] and (J[i][1]-J[j][1]) % p:
                return "diagonal"
    return flex_failure(board, finite, marks, False, p)


def footprint_tests(board, order, p, weighted_flex=False):
    ns = next(b for b in range(2, p) if pow(b, (p-1)//2, p) == p-1)
    for B, mode in ((1, "square"), (ns, "nonsquare"), (1, "origin"),
                    (1, "two"), (1, "flex")):
        if order == 2 and mode in ("origin", "flex"):
            continue
        if order == 3 and mode in ("nonsquare", "origin", "two"):
            continue
        pts, add, mul = group(p, B)
        exponent = len(pts)
        two = next(Z for Z in pts if Z is not None and Z[1] == 0)
        T = None if order == 1 else two if order == 2 else (0, 1)
        if mode == "origin":
            pts = (None,)
        elif mode == "two":
            pts = (None, two)
        elif mode == "flex":
            pts = (None, (0, 1), (0, p-1))
        along_u = {u: [mul(a % exponent, u) for a, _, _ in board] for u in pts}
        along_v = {v: [add(mul(b % exponent, v), mul(t, T)) for _, b, t in board]
                   for v in pts}
        for u, v in product(pts, repeat=2):
            marks = list(map(add, along_u[u], along_v[v]))
            if any(readout(marks, line, B) % p for line in PACKETS):
                continue
            finite = [tuple(i for i in line if marks[i] is not None) for line in PACKETS]
            label = None
            if all(w is None or w[1] == 0 for w in marks):
                if slope_failure(board, finite, False, marks, p):
                    label = "origin-or-two-slope"
            elif B == 1 and all(w is None or w[0] == 0 for w in marks):
                label = flex_failure(board, finite, marks, mode == "flex", p)
                if label is None and slope_failure(board, finite, True, marks, p):
                    label = "flex-slope"
                if label is None and weighted_flex and mode == "square" and all(marks):
                    label = all_flex_failure(board, marks, p)
            elif mode in ("square", "nonsquare"):
                label = good_failure(board, marks, finite, u, v, add, p)
            yield (mode, u, v), label


def reference_inputs():
    here = Path(__file__).resolve().parent
    for order, name in ((1, "delta8"), (2, "delta5_C2")):
        for line in (here/f"part6_{name}_q5.txt").read_text().splitlines():
            if " SURVIVOR " in line:
                number, raw = line.split(" SURVIVOR ", 1)
                yield order, int(number), literal_eval(raw)


def main():
    parser = ArgumentParser()
    parser.add_argument("--prime", type=int, default=11)
    parser.add_argument("--open", action="store_true")
    parser.add_argument("--weighted-flex", action="store_true")
    parser.add_argument("--torsion", type=int, choices=(1, 2, 3), default=1)
    args = parser.parse_args()
    p = args.prime
    assert p >= 5 and p % 3 == 2 and all(p % j for j in range(2, int(p**.5)+1))
    if args.open:
        inputs = ((args.torsion, i, literal_eval(line))
                  for i, line in enumerate(sys.stdin, 1) if line.startswith("("))
    else:
        inputs = list(reference_inputs())
        assert Counter(m for m, _, _ in inputs) == {1: 10, 2: 56}
    for m, i, raw in inputs:
        board = [(*v, 0) if m == 1 else v for v in raw]
        if args.open:
            if any(cause is None for _, cause in footprint_tests(board, m, p, args.weighted_flex)):
                print(raw, "SURVIVOR")
        else:
            tests = list(footprint_tests(board, m, p, args.weighted_flex))
            open_disks = [w for w, cause in tests if cause is None]
            assert not open_disks, (m, i, open_disks)
            print(m, i, len(tests), dict(Counter(cause for _, cause in tests)))


if __name__ == "__main__":
    main()
