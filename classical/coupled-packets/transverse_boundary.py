"""Verify the reduction footprints of the two remaining Delta=6 orbits."""
from ast import literal_eval
from itertools import combinations, permutations, product
from math import gcd
import sys


P = 11
PACKETS = tuple(tuple(3 * i + j for j in range(3)) for i in range(3)) + \
          tuple(tuple(3 * j + i for j in range(3)) for i in range(3))


def orbit_key(board):
    a = [[u*y-v*x for x, y in board] for u, v in board]
    divisor = gcd(*(n for row in a for n in row))
    pairs = list(combinations(range(9), 2))
    keys = []
    for r, c, transpose in product(permutations(range(3)), permutations(range(3)), (0, 1)):
        perm = [(3*c[j]+r[i] if transpose else 3*r[i]+c[j])
                for i, j in product(range(3), repeat=2)]
        for sign in (-1, 1):
            keys.append(tuple(sign*a[perm[i]][perm[j]]//divisor for i, j in pairs))
    return min(keys)


def add(U, V):
    if U is None:
        return V
    if V is None:
        return U
    x, y = U
    z, t = V
    if x == z and (y+t) % P == 0:
        return None
    numerator, denominator = (3*x*x, 2*y) if x == z else (t-y,z-x)
    m = numerator * pow(denominator % P,-1,P) % P
    r = (m*m-x-z) % P
    return r, (m*(x-r)-y) % P


def mul(n, U):
    if n < 0:
        U = None if U is None else (U[0], -U[1] % P)
        n = -n
    out = None
    for _ in range(n):
        out = add(out,U)
    return out


def valid(mark, b, line):
    yz = [(1,0) if mark[i] is None else (mark[i][1],1) for i in line]
    (y,a),(z,c),(w,d) = yz
    return (y*z*d + y*w*c + z*w*a + b*a*c*d) % P == 0


def good_footprints(board, b):
    points = [None] + [(x,y) for x,y in product(range(P), repeat=2)
                       if (y*y-x**3-b) % P == 0]
    count = 0
    for X,W in product(points,repeat=2):
        if mul(2,X) is None and mul(2,W) is None:
            continue
        if b == 1 and mul(3,X) is None and mul(3,W) is None:
            continue
        marks = [add(mul(a,X),mul(c,W)) for a,c in board]
        if all(valid(marks,b,l) for l in PACKETS):
            assert W is None and X is not None, (b,X,W)
            count += 1
    return count


def slope_values(board):
    for x,y in [(a,1) for a in range(P)]+[(1,0)]:
        yield (x,y), [(a*x+b*y)%P for a,b in board]


def small_footprints(board, m):
    footprints = []
    for X,W in product(range(m), repeat=2):
        if not (X or W):
            continue
        residues = [(a*X+b*W)%m for a,b in board]
        for slope, leads in slope_values(board):
            ok = True
            for line in PACKETS:
                nonzero = [i for i in line if residues[i]]
                if not nonzero:
                    ok &= sum(leads[i]**3 for i in line)%P == 0
                elif len(nonzero)==2 and sum(residues[i] for i in nonzero)==m:
                    ok &= sum(leads[i] for i in nonzero)%P == 0
                elif m==3 and len(nonzero)==3 and len({residues[i] for i in line})==2:
                    one = next(i for i in line if sum(residues[i]==residues[j] for j in line)==1)
                    ok &= leads[one] == 0
                else:
                    ok = False
            if ok:
                assert X and not W
                footprints.append((X,W,slope))
    return footprints


if __name__=="__main__":
    keys = set()
    for e in (1,-1):
        board = ((1,0),(0,2*e),(-1,-1),(0,-6),(-1,4),(1,-1),(-1,3),(1,-5),(0,4))
        keys.add(orbit_key(board))
        formal = [s for s,v in slope_values(board)
                  if all(sum(v[i]**3 for i in line)%P==0 for line in PACKETS)]
        assert formal == [(1,0)]
        print(e, "good", [good_footprints(board,b) for b in (1,2)],
              "small", [small_footprints(board,m) for m in (2,3)], "formal", formal)
    assert len(keys)==2
    passed = [literal_eval(line) for line in sys.stdin if line.startswith("(")]
    assert len(passed)==2 and keys == {orbit_key(board) for board in passed}
