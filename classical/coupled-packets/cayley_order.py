"""Strict exact inequalities for real Cayley readings in a signed array."""
from ast import literal_eval
from collections import Counter
from math import gcd, lcm
import sys

from sympy import Matrix

from real_log_screen import LINES, cases
from uniform_cayley import matrix, opposite


def strict_feasible(rows):
    """Fourier–Motzkin over the rationals, with the constant in the final column."""
    while rows:
        normalized = set()
        for row in rows:
            if not any(row[:-1]):
                if row[-1] <= 0:
                    return False
            else:
                divisor = gcd(*row)
                normalized.add(tuple(a//divisor for a in row))
        if not normalized:
            return True
        axis = min(range(len(row)-1), key=lambda j:
                   sum(r[j] > 0 for r in normalized) * sum(r[j] < 0 for r in normalized))
        pos = [r for r in normalized if r[axis] > 0]
        neg = [r for r in normalized if r[axis] < 0]
        new_rows = [r[:axis]+r[axis+1:] for r in normalized if r[axis] == 0]
        for p in pos:
            for n in neg:
                new_rows.append(tuple(p[axis]*n[j]-n[axis]*p[j]
                                      for j in range(len(p)) if j != axis))
        rows = new_rows
    return True


def feasible(board):
    labels,M = matrix(board)
    representatives = [max(v,opposite(v)) for v in board]
    indices = [labels.index(v) for v in representatives]
    signs = [1 if v == rep else -1 for v,rep in zip(board,representatives)]
    affine = {}
    seen = set()
    for S,sgn,diffs,sums in cases(board):
        key = sgn, S, tuple(diffs)
        if key in seen:
            continue
        seen.add(key)
        rhs = tuple(-int(sgn < 0 and not S.intersection(l)) for l in LINES)
        if rhs not in affine:
            try:
                solution,parameters = M.gauss_jordan_solve(Matrix(rhs))
            except ValueError:
                affine[rhs] = None
            else:
                offset = solution.subs(dict.fromkeys(parameters,0))
                coef = solution.jacobian(parameters) if parameters else Matrix.zeros(len(labels),0)
                affine[rhs] = [tuple(s*coef[i,j] for j in range(len(parameters)))+(s*offset[i],)
                               for i,s in zip(indices,signs)]
        readings = affine[rhs]
        if readings is None:
            continue
        rows = []
        for i,r in enumerate(readings):
            sign = 1 if i in S else -1
            rows.append(tuple(sign*x for x in r))
            if sgn < 0:
                rows.append(tuple(-2*sign*x for x in r[:-1])+(1-2*sign*r[-1],))
        rows.extend(tuple(b-a for a,b in zip(readings[i],readings[j])) for i,j in diffs)
        rows.extend(tuple(a+b for a,b in zip(readings[i],readings[j])) for i,j in sums)
        integrals = []
        for row in rows:
            denominator = lcm(*(x.denominator for x in row))
            integrals.append(tuple(int(x*denominator) for x in row))
        if strict_feasible(integrals):
            return True
    return False


if __name__ == "__main__":
    counts = Counter()
    for line in sys.stdin:
        if line.startswith("("):
            board = literal_eval(line)
            ok = feasible(board)
            counts[ok] += 1
            if ok:
                print(board)
        elif line.startswith("delta "):
            print(line.strip(), "Cayley-order-rejected", counts[False],
                  "Cayley-order-survive", counts[True], flush=True)
            counts.clear()
    if counts:
        raise ValueError("input ended before a complete delta block")
