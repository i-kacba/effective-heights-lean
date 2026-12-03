"""Exact tritangent certificate and local tests for the five surviving covers."""
from math import gcd


def multiply(a,b,p):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] = (c[i+j]+x*y)%p
    return c


def certify_rank():
    # Coefficients in ascending degree; F-q^3=(1-c^3)g^2 modulo p.
    witnesses = [(23,[7,19,11],[9,13,14,22]),
                 (23,[9,2,6],[5,0,2,1]),
                 (23,[9,13,12],[10,3,22,22]),
                 (43,[14,30,11],[19,32,34,1])]
    f = [0,3,3,1,0,0,1]
    basis = {}
    for p,q,g in witnesses:
        a,b,c = q
        cube = multiply(multiply(q,q,p),q,p)
        assert [(u-v)%p for u,v in zip(f,cube)] == [(1-c**3)*z%p for z in multiply(g,g,p)]
        ts = [0,1,pow(3,-1,p),-pow(3,-1,p)]
        hs = [0,2,10*pow(9,-1,p),-8*pow(9,-1,p)]
        ratios = [(h-(a+b*t+c*t*t))*pow(1-c,-1,p)%p for t,h in zip(ts,hs)]
        assert all(ratios)
        row = [int(pow(z,(p-1)//2,p)!=1) for z in ratios]
        print("prime, q, quadratic-character row",p,q,row)
        for i in sorted(basis):
            if row[i]:
                row = [x^y for x,y in zip(row,basis[i])]
        assert any(row)
        basis[row.index(1)] = row
    assert len(basis) == 4


def cover_test(a,b):
    # Primitive (x,y) on P^1 mod 3^6; homogeneity degree 12 preserves cube class.
    m = 729
    cubes = {x**3%m for x in range(m)}
    for x,y in [(i,1) for i in range(m)]+[(1,i) for i in range(0,m,3)]:
        u,w = a*x**3,b*y**3
        v = w-u
        if gcd(gcd(u,w),3)==1 and a*b*(u**4-u**3*v+u*u*v*v+3*v**4)%m in cubes:
            return True
    return False


if __name__ == "__main__":
    certify_rank()
    good = [(a,b) for a in (1,9) for b in (1,2,4,9,18,36)
            if gcd(a,b)==1 and cover_test(a,b)]
    print("soluble modulo 729",good)
    assert good == [(1,1),(1,2),(1,4),(1,36),(9,1)]
