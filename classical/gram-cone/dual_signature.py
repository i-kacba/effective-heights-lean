"""Exact dual short-vector test for a pair of projective reduction rows.

Without arguments check the published 227 controls. For another pair use
--stdin --ell PRIME --length N and supply a JSON array of two nine-entry rows.
"""
from argparse import ArgumentParser
from csv import reader
from fractions import Fraction
from itertools import combinations
from math import ceil, floor, isqrt, prod
from pathlib import Path
import json
from common_kernel import centered, prime, projected_row
from short_words import ELL, PRIMES, dot, lll


def echelon(a,b,ell):
    i,j = next((i,j) for i,j in combinations(range(9),2) if (a[i]*b[j]-a[j]*b[i])%ell)
    inv = pow(a[i]*b[j]-a[j]*b[i],-1,ell)
    row0 = [centered(inv*(b[j]*x-a[j]*y),ell) for x,y in zip(a,b)]
    row1 = [centered(inv*(a[i]*y-b[i]*x),ell) for x,y in zip(a,b)]
    return i,j,row0,row1


def gram_schmidt(basis):
    # Evaluate every inner product using exact rationals, after the optional
    # reduction has proposed a basis. Coefficients use the row convention.
    star,norm,mu = [],[],[]
    for b in basis:
        cs = [dot(b,v)/n for v,n in zip(star,norm)]
        v = [Fraction(x)-sum(c*s[k] for c,s in zip(cs,star)) for k,x in enumerate(b)]
        star.append(v)
        norm.append(dot(v,v))
        mu.append(cs)
    return norm,mu


def short_vector(a,b,ell,length):
    assert prime(ell) and ell>3 and length>0 and len(a)==len(b)==9
    i,j,r,s = echelon(a,b,ell)
    unit_rows = [[ell*int(k==v) for v in range(9)] for k in range(9) if k not in (i,j)]
    original = unit_rows+[r,s]
    try:
        basis = lll([row[:] for row in original])
    except ArithmeticError:
        basis = original
    for w in basis:
        assert all((x-w[i]*u-w[j]*v)%ell==0 for x,u,v in zip(w,r,s))
    norm,mu = gram_schmidt(basis)
    assert min(norm)>0 and prod(norm)==ell**14
    bound = Fraction(256*ell,27*length)**2
    if min(norm)>=bound:
        return None

    coeff = [0]*9
    def visit(k,used):
        if k<0:
            if not any(coeff):
                return None
            point = [sum(n*w[t] for n,w in zip(coeff,basis)) for t in range(9)]
            assert 0<dot(point,point)<bound
            return point
        shift = sum((mu[t][k]*coeff[t] for t in range(k+1,9)),Fraction(0))
        cap = (bound-used)/norm[k]
        width = isqrt(cap.numerator//cap.denominator)+1
        for n in range(ceil(-shift)-width,floor(-shift)+width+1):
            partial = used+norm[k]*(n+shift)**2
            if partial < bound:
                coeff[k] = n
                result = visit(k-1,partial)
                if result is not None:
                    return result
        return None
    return visit(8,Fraction(0))


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--stdin",action="store_true")
    parser.add_argument("--ell",type=int,default=ELL)
    parser.add_argument("--length",type=int,default=900)
    args=parser.parse_args()
    if args.stdin:
        rows=json.loads(input())
        print("short dual obstruction (null certifies the word bound):",
              json.dumps(short_vector(*rows,args.ell,args.length)))
    else:
        assert args.ell==ELL
        path=Path(__file__).resolve().parents[2]/"barrier/programme-a/archive.csv"
        with path.open() as stream:
            boards=[tuple(map(int,row[1:])) for row in reader(stream)]
        passed=0
        for grid in boards:
            rows=[projected_row(grid,p,ELL) for p in PRIMES]
            passed += short_vector(*rows,ELL,args.length) is None
        if args.length==900:
            assert passed==len(boards)==227
        print("dual criterion",passed,"of",len(boards),"at length",args.length)

