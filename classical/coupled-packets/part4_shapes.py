"""Describe the residual boards and their singular rational torsion lifts."""
from ast import literal_eval
from collections import Counter
from itertools import combinations, product
from math import gcd, isqrt
import sys

from part4_boundary import (
    chord_twist, cubic_trace, dot, ordinate, trace, transverse_packets, wedge,
)
from real_log_screen import get_basis
from torsion_residues import E1_TORSION, PACKETS, packet_derivative


def divisors(n):
    n = abs(n)
    return {d for i in range(1, isqrt(n)+1) if n % i == 0 for d in (i, n//i)}


def rational_cubic_direction(board, marks, J):
    pivot = next((v for v in J if v != (0, 0)), None)
    if pivot is not None:
        i = J.index(pivot)
        k = 0 if pivot[0] else 1
        s = (-pivot[1], pivot[0])
        values = [cubic_trace(board, marks, l, s) for l in PACKETS]
        return s if all(value*pivot[k] == values[i]*v[k] for value, v in zip(values, J)) else None
    for l in PACKETS:
        a = cubic_trace(board, marks, l, (1, 0))
        d = cubic_trace(board, marks, l, (0, 1))
        plus = cubic_trace(board, marks, l, (1, 1)) - a - d
        minus = cubic_trace(board, marks, l, (-1, 1)) + a - d
        polynomial = [d, (plus-minus)//2, (plus+minus)//2, a]
        if any(polynomial):
            break
    else:
        return (1, 0)
    candidates = []
    if not a:
        candidates.append((1, 0))
    if not d:
        candidates.append((0, 1))
    first = next(c for c in polynomial if c)
    last = next(c for c in reversed(polynomial) if c)
    candidates.extend((sign*n, m) for n,m,sign in product(divisors(first),divisors(last),(-1,1)))
    return next((s for s in candidates if all(cubic_trace(board, marks, l, s) == 0
                                              for l in PACKETS)), None)


def singular_six(board):
    """Good square-twist reductions surviving every inert prime in this sieve."""
    if chord_twist(board):
        return None
    tests = transverse_packets(board)
    for u in product(range(6), repeat=2):
        if 6//gcd(6,*u) != 6:
            continue
        if any(dot(w,u)%6 == 0 and dot(board[i],u)%6 for w,i in tests):
            continue
        marks = [E1_TORSION[dot(v,u)%6] for v in board]
        if any(trace([ordinate(marks[i]) for i in l],1) for l in PACKETS):
            continue
        J = [packet_derivative(board,marks,l) for l in PACKETS]
        if not any(wedge(a,b) for a,b in combinations(J,2)):
            slope = rational_cubic_direction(board, marks, J)
            if slope is not None:
                return u, J, slope
    return None


def identity_cycles(board):
    # Every projected packet must contain a zero. Find the kernel among
    # primitive directions of its actual marks, and test all six packets.
    directions = set()
    for a,b in board:
        g = gcd(a,b)
        direction = a//g,b//g
        directions.add(max(direction,(-direction[0],-direction[1])))
    result = []
    for w in sorted(directions):
        axis = [wedge(w,v) for v in board]
        if all(0 in tuple(axis[i] for i in l) and sum(axis[i] for i in l)==0
               for l in PACKETS):
            result.append(tuple(axis))
    return result


if __name__ == "__main__":
    counts = Counter()
    for line in sys.stdin:
        if not line.startswith("("):
            continue
        raw, data = line.split(") ",1)
        if not data.startswith("open "):
            continue
        board = get_basis(literal_eval(raw+")"))
        witness = singular_six(board)
        modes = tuple(literal_eval(data[5:])[5][0])
        cycles = identity_cycles(board)
        counts[len(set(board)), bool(witness), modes] += 1
        print(tuple(board), "rational torsion", witness, "cycles", cycles,
              "p=5 modes", modes, "chord", chord_twist(board))
    print(sorted(counts.items()))
