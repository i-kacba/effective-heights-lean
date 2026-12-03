"""One-variable exclusion on repeated-mark packets, over the rationals."""
from ast import literal_eval
from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm
import sys

from sympy import Poly, QQ, ZZ, symbols
from part4_boundary import PACKETS, wedge

X=symbols("X")
K=QQ.frac_field(X)
x,=K.gens
B=K.one/4-x**3
R=(x,K.one/2)
J=(x*x,x**3-K.one/2)


def negative(P):
    return None if P is None else (P[0],-P[1])


def add(P,Q):
    if P is None:
        return Q
    if Q is None:
        return P
    a,b=P
    c,d=Q
    if a==c:
        if b+d==0:
            return None
        slope=3*a**2/(2*b)
    else:
        slope=(d-b)/(c-a)
    X=slope*slope-a-c
    return X,slope*(a-X)-b


def multiple(P,n):
    if n<0:
        return multiple(negative(P),-n)
    result=None
    while n:
        if n&1:
            result=add(result,P)
        n//=2
        if n:
            P=add(P,P)
    return result


def ordinate_multiple(y,n):
    """y([n]P) using only y(P) and B; keep x([n]P)/x(P) along the way."""
    if n < 0:
        a,b=ordinate_multiple(y,-n)
        return a,-b
    if n==1:
        return K.one,y
    a,b=ordinate_multiple(y,n//2)
    if n%2==0:
        c,d=a,b
        slope=3*a*a*(y*y-B)/(2*b)
    else:
        c,d=ordinate_multiple(y,n-n//2)
        slope=(d-b)/(c-a)
    X=slope*slope/(y*y-B)-a-c
    return X,slope*(a-X)-b


@lru_cache(maxsize=None)
def exact_point(a,b):
    return add(multiple(R,a),multiple(J,b))


def denominator_leaves(poly):
    primitive=Poly(poly.as_expr(),X,domain=QQ).clear_denoms()[1].set_domain(ZZ)
    factors=primitive.factor_list()[1]
    roots=[-f.nth(0)/f.nth(1) for f,e in factors if f.degree()==1]
    return primitive.degree(),tuple(sorted(f.degree() for f,e in factors for _ in range(e))),tuple(sorted(roots))


def excluded_root(t):
    if t<=0 or 4*t**3==1:
        return True
    one=QQ(1)
    t=QQ.from_sympy(t)
    r=(t,one/2)
    j=(t*t,t**3-one/2)
    return multiple(add(j,negative(r)),6) is None


def repeated_pair(board):
    for line in PACKETS:
        values=[board[i] for i in line]
        if len(set(values))==2:
            r=next(v for v in values if values.count(v)==2)
            j=next(v for v in values if v!=r)
            return r,j
    return None


def direction_word(v,r,j,D):
    return Fraction(wedge(v,j),D),Fraction(wedge(r,v),D)


@lru_cache(maxsize=None)
def one_unknown(a,b,c,d):
    P,Q=exact_point(*a),exact_point(*b)
    S=exact_point(*c)
    if P is None or Q is None or S is None or P[1]+Q[1]==0:
        return None
    y=-(P[1]*Q[1]+B)/(P[1]+Q[1])
    try:
        f=ordinate_multiple(y,d)[1]-S[1]
    except ZeroDivisionError:
        return None
    if not f:
        return None
    degree,factors,roots=denominator_leaves(f.numer)
    if all(excluded_root(t) for t in roots):
        return degree,factors,roots
    return None


def certificate(board):
    pair=repeated_pair(board)
    if pair is None:
        return None
    r,j=pair
    D=wedge(r,j)
    if not D:
        gr,gj=gcd(*r),gcd(*j)
        if sum(a*b for a,b in zip(r,j))<0:
            gj=-gj
        g=gcd(gr,gj)
        f=ordinate_multiple(R[1],gj//g)[1]-ordinate_multiple(J[1],gr//g)[1]
        if f:
            degree,factors,roots=denominator_leaves(f.numer)
            if all(excluded_root(t) for t in roots):
                return ("cyclic",gj//g,gr//g),degree,factors,roots
        return None
    coords=[direction_word(u,r,j,D) for u in board]
    common=None
    traces=[]
    for L in PACKETS:
        if not all(q.denominator==1 for i in L for q in coords[i]):
            continue
        points=[exact_point(*map(int,coords[i])) for i in L]
        if any(P is None for P in points):
            continue
        a,b,c=(P[1] for P in points)
        f=a*b+a*c+b*c+B
        if not f:
            continue
        common=f.numer if common is None else common.gcd(f.numer)
        traces.append(L)
    if common is not None:
        degree,factors,roots=denominator_leaves(common)
        if all(excluded_root(t) for t in roots):
            return ("known packet traces",tuple(traces)),degree,factors,roots
    for line in PACKETS:
        known=[i for i in line if all(a.denominator==1 for a in coords[i])]
        if len(known)!=2:
            continue
        i=next(i for i in line if i not in known)
        div=lcm(*(q.denominator for q in coords[i]))
        a,b=(tuple(map(int,coords[j])) for j in known)
        c=tuple(int(div*q) for q in coords[i])
        outcome=one_unknown(a,b,c,div)
        if outcome is not None:
            return (a,b,c,div),*outcome
    return None


def repeated_delta6():
    b=((1,0),(0,6),(-1,-4),(-1,-2),(-1,1),(-1,-2),(0,-4),(1,1),(-1,-5))
    assert repeated_pair(b)==((-1,-2),(-1,1))
    # Middle packet gives y(-P), with P=R+V. Then 3(-P)=-2R-J.
    result=one_unknown((-2,2),(0,1),(-2,-1),3)
    assert result==(195,(1,1,3,62,128),(QQ(1,2),QQ(1))),result
    print("Delta=6 repeated record:", result)


def last_delta6():
    board=((1,0),(0,6),(-1,2),(-1,-2),(-1,1),(-1,3),(0,-4),(1,3),(-1,3))
    r,j=repeated_pair(board)
    D=wedge(r,j)
    assert abs(D)==1
    c=[tuple(map(int,direction_word(u,r,j,D))) for u in board]

    def trace_at(line):
        a,b,c0=(exact_point(*c[i])[1] for i in line)
        return (a*b+a*c0+b*c0+B).numer
    first=denominator_leaves(trace_at(PACKETS[0]))
    third=denominator_leaves(trace_at(PACKETS[2]))
    assert first==(190,(62,128),())
    assert third[2]==(0,)
    whole=certificate(board)
    assert whole[1:]==(0,(),())
    print("Last Delta=6 record, first and third rows and trace gcd:",first,third,whole[1:])


if __name__=="__main__":
    if "--check" in sys.argv:
        repeated_delta6()
        last_delta6()
    else:
        for line in sys.stdin:
            if line.startswith("("):
                board=literal_eval(line.split(") ",1)[0]+")" if ") " in line else line)
                print(board,certificate(board),flush=True)
