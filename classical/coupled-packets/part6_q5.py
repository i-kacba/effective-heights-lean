"""Verify the earlier open determinant-seven leaves over Q_5."""
from ast import literal_eval
from argparse import ArgumentParser
from itertools import product
from math import gcd
import sys

from part4_boundary import PACKETS, cubic_lift, dot, ordinate, slopes, trace, wedge
from torsion_residues import E1_TORSION, group, packet_derivative

P = 5


def formal_failure(board):
    return all(any(sum(dot(board[i], s)**3 for i in line) % P for line in PACKETS)
               for s in slopes(P))


def exact_cubic_failure(board, centres):
    if any(trace([ordinate(centres[i]) for i in line], 1) for line in PACKETS):
        return False
    jac = [packet_derivative(board, centres, line) for line in PACKETS]
    return all(any(dot(j, s) % P for j in jac) for s in slopes(P)) or cubic_lift(board, centres, P)


def deeper_flex_failure(board, centres, ramified):
    families = {}
    for line in PACKETS:
        if any(centres[i] is None for i in line):
            continue
        if any(centres[i][0] != 0 for i in line):
            continue
        m = next(i for i in line if sum(centres[i] == centres[j] for j in line) == 1)
        if ramified:
            return ("fractional-flex", line)
        a, b = [i for i in line if i != m]
        x, y = board[m][:2]
        n = gcd(x, y)
        if x < 0 or (x == 0 and y < 0):
            n = -n
        direction = x//n, y//n
        a, b = wedge(direction, board[a]), wedge(direction, board[b])
        if n*a*b % P:
            c = 2*centres[m][1]*(a*b)**3
            families.setdefault(direction, []).append((line, n, c))
    for direction, equations in families.items():
        if not any(all(((n*u)**3-c) % P == 0 for _, n, c in equations)
                   for u in range(1, P)):
            return ("flex-coefficients", direction, tuple((line, n, c % P) for line, n, c in equations))
    return None


def translated_failure(board, marks):
    for line in PACKETS:
        poles = [i for i in line if marks[i] is None]
        if len(poles) != 1:
            continue
        i, = poles
        j, k = [z for z in line if z != i]
        if not marks[j][0] or marks[k] != (marks[j][0], -marks[j][1] % P):
            continue
        r = board[i][:2]
        s = tuple(a+b for a, b in zip(board[j][:2], board[k][:2]))
        if not any(s) or wedge(r, s):
            continue
        a, b = gcd(*r), gcd(*s)
        d = gcd(a, b)
        if (a//d)*(b//d) % P:
            return ("translated-depth", line, r, s)
    return None


def certificate(board, order=1):
    if order == 1 and not formal_failure(board):
        return None
    torsion = {None: None, **{(x % P, y % P): (x, y) for x, y in E1_TORSION[1:]}}
    found = {}
    for B, mode in ((1, "good-square"), (2, "good-nonsquare"),
                    (1, "bad-two"), (1, "bad-flex")):
        if order == 2 and mode == "bad-flex":
            continue
        if order == 3 and mode in ("good-nonsquare", "bad-two"):
            continue
        points, add, mul = group(P, B)
        if order == 2:
            T = next(v for v in points if v is not None and v[1] == 0)
        elif order == 3:
            T = (0, 1)
        else:
            T = None
        if mode == "bad-two":
            points = [v for v in points if v is None or v[1] == 0]
        elif mode == "bad-flex":
            points = [v for v in points if v is None or v[0] == 0]
        for u, v in product(points, repeat=2):
            if order == 1 and u is None and v is None:
                continue
            marks = [add(add(mul(a, u), mul(b, v)), mul(tag[0], T) if tag else None)
                     for a, b, *tag in board]
            if any(trace([ordinate(marks[i]) for i in line], B) % P for line in PACKETS):
                continue
            if B == 1:
                centres = [torsion[w] for w in marks]
                if exact_cubic_failure(board, centres):
                    result = ("first-or-cubic",)
                else:
                    result = deeper_flex_failure(board, centres, mode == "bad-flex")
            elif all(w is None or w[1] == 0 for w in marks):
                centres = [None if w is None else (-1, 0) for w in marks]
                result = ("first-or-cubic",) if exact_cubic_failure(board, centres) else None
            else:
                result = translated_failure(board, marks)
            if not result:
                return None
            found.setdefault(mode, []).append((u, v, result))
    return found


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--open", action="store_true")
    parser.add_argument("--torsion", type=int, default=1, choices=(1, 2, 3))
    args = parser.parse_args()
    for n, line in enumerate(sys.stdin, 1):
        if not any(line.rstrip().endswith(s) for s in ("SURVIVOR None", "small-two-cubic:5")):
            continue
        board = literal_eval(line.split(") ", 1)[0] + ")")
        proof = certificate(board, args.torsion)
        if not args.open:
            assert proof is not None, (n, board)
            print(n, proof)
        elif proof is not None:
            print(n, "Q5", proof)
        else:
            print(n, "SURVIVOR", board)
