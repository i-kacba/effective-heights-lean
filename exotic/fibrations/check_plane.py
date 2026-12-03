"""Verify the plane certificate by exact projective computations over prime fields."""
from itertools import combinations, product
from math import gcd


def powers(d):
    return [(i, j, d-i-j) for i in range(d+1) for j in range(d+1-i)]


def row_reduce(matrix, p):
    rows = [[x % p for x in row] for row in matrix]
    pivots = []
    for j in range(len(rows[0])):
        k = len(pivots)
        index = next((i for i in range(k, len(rows)) if rows[i][j]), None)
        if index is None:
            continue
        rows[k], rows[index] = rows[index], rows[k]
        multiplier = pow(rows[k][j], -1, p)
        rows[k] = [x*multiplier % p for x in rows[k]]
        for i in range(len(rows)):
            if i != k and rows[i][j]:
                a = rows[i][j]
                rows[i] = [(x-a*y) % p for x,y in zip(rows[i], rows[k])]
        pivots.append(j)
    return rows, pivots


def monomials(point, d):
    x,y,z = point
    return [x**i * y**j * z**k for i,j,k in powers(d)]


def smooth_cubic(coeffs, p):
    deg4 = powers(4)
    rows = []
    for coord, q in product(range(3), powers(2)):
        row = [0]*15
        for a,e in zip(coeffs, powers(3)):
            if not e[coord]:
                continue
            term = [x+y for x,y in zip(e,q)]
            term[coord] -= 1
            row[deg4.index(tuple(term))] += a*e[coord]
        rows.append(row)
    return len(row_reduce(rows, p)[1]) == 15


def determinant(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))


def certificate(rows, cols):
    points = [tuple(x+y for x,y in zip(a,b)) for a,b in product(rows,cols)]
    assert len({x for x,_,_ in points}) == 9 and all(x>0 for x,_,_ in points)
    assert all(determinant(*triple) for triple in combinations(points,3))
    orders = []
    for p in (5,7,11,13,17,19,23,29,31,37,41,43,47,53):
        r,pivots = row_reduce([monomials(z,3) for z in points], p)
        if len(pivots) < 9:
            continue
        free, = set(range(10))-set(pivots)
        coeffs = [0]*10
        coeffs[free] = 1
        for i,j in enumerate(pivots):
            coeffs[j] = -r[i][free] % p
        if not smooth_cubic(coeffs,p):
            continue
        pts = [(1,i,j) for i,j in product(range(p),repeat=2)]
        pts.extend((0,1,i) for i in range(p))
        pts.append((0,0,1))
        order = sum(sum(a*b for a,b in zip(coeffs,monomials(z,3))) % p == 0 for z in pts)
        orders.append(order)
        print("good prime",p,"order",order,"coefficients",coeffs)
        if gcd(*orders) == 1:
            return
    raise AssertionError(("torsion not certified",orders))


if __name__ == "__main__":
    certificate([(5,1,2),(17,-3,4),(40,2,-1)], [(1,0,0),(3,4,1),(8,-2,5)])

