"""Exact period two for a rational K_{3,3} value plane. Stock Python."""
from fractions import Fraction
from itertools import combinations
from check_plane import determinant, monomials, powers, smooth_cubic


def kernel(matrix):
    rows = [list(map(Fraction,row)) for row in matrix]
    pivots = []
    for j in range(len(rows[0])):
        k = len(pivots)
        i = next((i for i in range(k,len(rows)) if rows[i][j]),None)
        if i is None:
            continue
        rows[k], rows[i] = rows[i], rows[k]
        lead = rows[k][j]
        rows[k] = [x/lead for x in rows[k]]
        for i in range(len(rows)):
            if i!=k and rows[i][j]:
                lead = rows[i][j]
                rows[i] = [x-lead*y for x,y in zip(rows[i],rows[k])]
        pivots.append(j)
    basis = []
    for j in sorted(set(range(len(rows[0])))-set(pivots)):
        v = [Fraction(0)]*len(rows[0])
        v[j] = Fraction(1)
        for i,k in enumerate(pivots):
            v[k] = -rows[i][j]
        basis.append(v)
    return basis


def gradient_row(pt,k):
    row = []
    for exp in powers(6):
        coeff = exp[k]
        if coeff:
            for j in range(3):
                coeff *= pt[j]**(exp[j]-(j==k))
        row.append(coeff)
    return row


if __name__ == "__main__":
    pts = [(1,0,0),(0,0,1),(2,-5,1),
           (0,1,0),(-1,1,1),(1,-4,1),
           (-4,-1,5),(-5,-1,6),(-3,-6,6)]
    assert all(determinant(*v) for v in combinations(pts,3))
    assert all(tuple(x+y-z for x,y,z in zip(pts[i*3],pts[j],pts[0])) == pts[3*i+j]
               for i in range(3) for j in range(3))
    values = [x+2*y+11*z for x,y,z in pts]
    assert len(set(values))==9 and min(values)>0
    cubic, = kernel([monomials(pt,3) for pt in pts])
    coeff = [int(x.numerator*pow(x.denominator,-1,13))%13 for x in cubic]
    assert smooth_cubic(coeff,13)
    sextics = kernel([gradient_row(pt,k) for pt in pts for k in range(3)])
    assert len(sextics)==2
    print("positive values",values,"cubic and double-sextic nullities",1,len(sextics))
