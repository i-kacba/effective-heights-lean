"""Singleton prime constraints on a given labelled lattice."""
from ast import literal_eval
from collections import Counter
from math import isqrt
import sys

from part4_boundary import PACKETS, wedge
from real_log_screen import ADD


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    # omega² = -1-omega
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u-y*v


def scale(n,a):
    return n*a[0],n*a[1]


def cube(a):
    return mul(mul(a,a),a)


def norm(a):
    x,y=a
    return x*x-x*y+y*y


def singleton_polynomials(board):
    """The norm certificate for each corner and possible preferred phase."""
    for corner in ADD:
        r,c=corner
        poles={i for i,(a,b) in enumerate(ADD) if (a,b)==corner or (a!=r and b!=c)}
        high=next(L for L in PACKETS if set(L)<=poles)
        crossing=next(L for L in PACKETS if len(set(L)&poles)==1)
        u,v=(i for i in crossing if i not in poles)
        for phase in ((1,0),(0,1),(-1,-1)):
            W=tuple(add((a,0),scale(b,phase)) for a,b in zip(board[u][:2],board[v][:2]))
            if W==((0,0),(0,0)):
                yield corner,phase,"zero preferred sum",0
                continue
            def determinant(q):
                return add(scale(q[1],W[0]),scale(-q[0],W[1]))
            ds=tuple(determinant(board[i]) for i in high)
            if (0,0) in ds:
                i=high[ds.index((0,0))]
                Q=next(q for q in board if wedge(q,board[i]))
                yield corner,phase,"proportional",norm(determinant(Q))
            else:
                x,y,z=map(cube,ds)
                yield corner,phase,"cubic",norm(add(add(x,y),z))


def prime_valuation(n,p):
    assert n
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v


def maxima(board,primes):
    certificates=list(singleton_polynomials(board))
    if not primes:
        # A retained singleton needs a square divisor of a nonzero norm.
        primes=set()
        for _,_,_,n in certificates:
            for p in range(5,isqrt(n)+1):
                if n%(p*p)==0 and all(p%d for d in range(2,isqrt(p)+1)):
                    primes.add(p)
    bounds=Counter()
    for corner,phase,_,n in certificates:
        if not n:
            continue
        for p in primes:
            if p%3==2 and phase!=(1,0):
                continue
            v=prime_valuation(n,p)
            # At an inert prime both Eisenstein coordinates contribute to the norm.
            allowance=v//(4 if p%3==2 else 2)
            bounds[corner,p]=max(bounds[corner,p],allowance)
    return dict(bounds)


def fermat_check():
    from cypari2 import Pari
    gp=Pari()
    for b in (-432,16,1,-27):
        assert gp.ellrank(gp.ellinit([0,b]))[1]==0
    for p in (7,13):
        assert 1+sum((y*y-x**3+432)%p==0 for x in range(p) for y in range(p))==9
    print("Both Fermat rank bounds, two split torsion bounds and the two auxiliary torsion twist ranks verified.")


if __name__=="__main__":
    if "--fermat" in sys.argv:
        fermat_check()
    else:
        primes=tuple(map(int,sys.argv[1:]))
        for line in sys.stdin:
            if line.startswith("("):
                board=literal_eval(line.split(") ",1)[0]+")" if ") " in line else line)
                caps={k:v for k,v in maxima(board,primes).items() if v}
                print(board,"positive singleton allowances",caps)
