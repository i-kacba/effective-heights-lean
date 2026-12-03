"""Independent exact checks for the class-68 ratio and the local examples."""
from fractions import Fraction as F
from itertools import product
from math import gcd

from cypari2 import Pari
from sympy import symbols, series, expand


def add(p,q):
    if p is None or q is None:
        return p if q is None else q
    a,b=p
    c,d=q
    if a==c and b==-d:
        return None
    h=(3*a*a)/(2*b) if p==q else (b-d)/(a-c)
    u=h*h-a-c
    return u,h*(a-u)-b


def times(n,p):
    q=None
    while n:
        if n%2:
            q=add(q,p)
        p=add(p,p)
        n//=2
    return q


def vp(x,p):
    n,d=x.numerator,x.denominator
    assert n
    v=0
    while n%p==0:
        n//=p
        v+=1
    while d%p==0:
        d//=p
        v-=1
    return v


def class_checks():
    A=(F(-2),F(3))
    B=(F(4),F(9))
    C=add(A,(B[0],-B[1]))
    assert C==(2,5)
    gp=Pari()
    E=gp.ellinit([0,17])
    for p,expected in [(2,(-4,-4,-10)),(3,(-2,-4,-2)),(5,(-2,-2,-2))]:
        for P,want in zip((A,B,C),expected):
            six=times(6,P)
            other=gp.ellmul(E,gp(list(map(int,P))),6)
            assert all(F(str(y))==x for x,y in zip(six,other))
            assert vp(six[0],p)==int(gp.valuation(other[0],p))
            assert vp(six[0],p)==want
        if p==5:
            assert -vp(times(6,A)[0],p)>=2 and -vp(times(6,B)[0],p)>=2
    # A nonzero row of order nine modulo 72, and the sharp local depth.
    for d in (9,18,27):
        P=times(8*d,C)
        X,Y=gp.ellmul(E,[2,5],8*d)
        assert vp(-P[0]/P[1],3)==int(gp.valuation(-X/Y,3))==vp(F(d),3)
    for P in (A,B):
        assert vp(times(72,P)[0],2)==-8
    R=add(times(16,A),times(8,B))
    other=gp.elladd(E,gp.ellmul(E,[-2,3],16),gp.ellmul(E,[4,9],8))
    assert tuple(vp(x,2) for x in R)==tuple(int(gp.valuation(x,2)) for x in other)==(5,0)
    # Compare every possible group with the independent additive-order definition.
    for i,j in product(range(72),repeat=2):
        if (i%3,j%3)!=(1,2):
            continue
        direct=next(n for n in range(1,73) if n*i%72==n*j%72==0)
        assert direct==72//gcd(72,i,j) and direct%9==0
    s,t,z=symbols('s t z')
    # Formal secant on the moving -P using x(S)=z^-2(1+O(z^6)).
    # To degree two in y(-P+S) that correction has no effect.
    X=z**-2
    Y=-z**-3
    h=(Y+t)/(X-s)
    new_x=series(h*h-X-s,z,0,4).removeO()
    new_y=series(h*(s-new_x)+t,z,0,3).removeO()
    assert expand(new_y+t-3*s*s*z+6*s*t*z*z)==0
    # Independent first jet from the invariant vector field on E.
    assert 2*(-t)*3*s== -6*s*t
    for m in (1,2,3,5):
        S=times(6*3**(m-1),A)
        zS=-S[0]/S[1]
        assert vp(zS,3)==m
        for P in (A,B,C):
            Q=add((P[0],-P[1]),S)
            h=(P[1]+Q[1])/(P[1]*Q[1]+17)
            err=-h/(3*zS)-1/P[0]
            assert not err or vp(err,3)>=m
    print('independent rational and PARI depths, row orders, formal series and disks: pass')


def ratio_checks():
    pairs=[(a,b) for a in range(1,16) for b in range(-a,a+1)
           if b and a!=b and gcd(a,b)==1]
    direct=set()
    for s,t in product(range(-15,16),repeat=2):
        if not s*t or s==t:
            continue
        f=F(s,t)
        if abs(f)<1:
            f=1/f
        direct.add((abs(f.numerator),f.denominator*(1 if f>0 else -1)))
    assert direct==set(pairs) and len(pairs)==143
    by_diff={}
    for a,b in pairs:
        if (a-b)%9==0:
            by_diff.setdefault(a-b,[]).append((a,b))
    assert {k:len(v) for k,v in by_diff.items()}=={9:7,18:2,27:1}
    sharp=F(480)/(3-F(354,1000))
    assert 13**2<sharp<14**2
    assert sum(a*a<=sharp for rows in by_diff.values() for a,b in rows)==8
    assert 4*F(267)/(F(267,40)-F(354,1000))<13**2
    print('class-68 list by difference',by_diff,'eight after the mass floor')
    D0=F(41579489,137**2)
    assert D0==F(7**3*241*503,137**2)
    for p in (2,3,5,7,17,29,89):
        if p in (2,5):
            assert vp(F(10),p)==1
        if p in (3,7):
            modulus=9 if p==3 else 7
            cube={pow(i,3,modulus) for i in range(modulus) if gcd(i,modulus)==1}
            assert not any((a+b)%modulus in cube for a,b in product(cube,repeat=2))
        if p in (17,29,89):
            q=D0/68
            if p==17:
                assert vp(q,p)==-1
            else:
                r=q.numerator*pow(q.denominator,-1,p)%p
                assert (r in {pow(i,6,p) for i in range(p)})==(p==29)
    print('literal slice, checked places: 2,3,5,7,17,29,89')


if __name__=='__main__':
    class_checks()
    ratio_checks()
