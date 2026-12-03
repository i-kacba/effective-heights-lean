"""One-variable Cayley certificates on cyclic torsion twists."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement
from math import gcd, lcm

from sympy import Matrix, Poly, QQ, ZZ, symbols
from real_log_screen import ADD


def characters(board):
    # Quotient the six additive characters by their balance relation.
    balance=(1,1,1,-1,-1,-1)
    result=[]
    for a,b in ADD:
        c=tuple(int(j==a)-int(j==3+b) for j in range(6))
        result.append(tuple(c[j]+c[-1]*balance[j] for j in range(5)))
    repeats=[(i,j) for i in range(9) for j in range(i) if board[i]==board[j]]
    if repeats:
        i,j=repeats[0]
        d=tuple(x-y for x,y in zip(result[i],result[j]))
        k=next(h for h,n in enumerate(d) if abs(n)==1)
        result=[tuple(x-c[k]*d[k]*y for x,y in zip(c,d)) for c in result]
    return dict(zip(board,result))


def pair_conflict(board,m):
    C=characters(board)
    readings={}
    for v,char in C.items():
        a,b,*tail=v
        t=tail[0] if tail else 0
        readings[a,b,t]=char
        readings[-a,-b,(-t)%m]=tuple(-x for x in char)
    pairs={}
    for u,v in combinations_with_replacement(sorted(readings),2):
        s=(u[0]+v[0],u[1]+v[1],(u[2]+v[2])%m)
        if s==(0,0,0):
            continue
        key=s,tuple(a+b for a,b in zip(readings[u],readings[v]))
        if key in pairs:
            return pairs[key],(u,v)
        pairs[key]=u,v
    return None


X=symbols("X")
K=QQ.frac_field(X)
x,=K.gens
z2=1-x**3


@lru_cache(maxsize=None)
def two_map(n,t):
    """X coordinate and Y multiplier on Y²=1-X³."""
    if n<0:
        a,b=two_map(-n,t)
        return a,-b
    if t:
        a,b=two_map(n,0)
        return (a+2)/(a-1),-3*b/(a-1)**2
    if n==1:
        return x,K.one
    a,b=two_map(n//2,0)
    c,e=(a,b) if n%2==0 else two_map(n-n//2,0)
    q=-3*a*a/(2*z2*b) if n%2==0 else (e-b)/(c-a)
    f=-z2*q*q-a-c
    return f,q*(a-f)-b


@lru_cache(maxsize=None)
def three_map(n,t):
    """w([n]U+[t]T), in variable Y, on the square twist."""
    if n<0:
        return 1/three_map(-n,(-t)%3)
    if t:
        w=three_map(n,0)
        return 1/(1-w) if t==1 else (w-1)/w
    return (ordinates(n)[1]+1)/(ordinates(n)[1]-1)


@lru_cache(maxsize=None)
def ordinates(n):
    if n==1:
        return K.one,x
    a,b=ordinates(n//2)
    c,e=(a,b) if n%2==0 else ordinates(n-n//2)
    dy=3*a*a*(x*x-1)/(2*b) if n%2==0 else (e-b)/(c-a)
    f=dy*dy/(x*x-1)-a-c
    return f,dy*(a-f)-b


def norm_one_product(spec,m):
    if m!=2:
        f=K.one
        for (n,t), k in spec:
            f*=three_map(n,t)**k
        return (f-1).numer
    def times(a,b):
        return a[0]*b[0]+z2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    lhs=rhs=(K.one,K.zero)
    for (n,t),k in spec:
        _,y=two_map(n,t)
        if k<0:
            y=-y
        for _ in range(abs(k)):
            lhs=times(lhs,(K.one,y))
            rhs=times(rhs,(-K.one,y))
    a,b=(l-r for l,r in zip(lhs,rhs))
    assert not a or not b
    return (a or b).numer


def evaluate(f,z):
    # FracElement evaluation directly at rational arguments preserves units.
    top=Poly(f.numer.as_expr(),X,domain=QQ).eval(z)
    bot=Poly(f.denom.as_expr(),X,domain=QQ).eval(z)
    return None if not bot else top/bot


@lru_cache(maxsize=None)
def certificate(spec,m):
    numerator=norm_one_product(spec,m)
    if not numerator:
        return None
    polynomial=Poly(numerator.as_expr(),X,domain=QQ).clear_denoms()[1].set_domain(ZZ)
    if m==1:
        from cypari2 import Pari
        gp=Pari()
        twists=[]
        for f,_ in polynomial.factor_list()[1]:
            if f.degree()==1:
                ratio=(f.nth(0)/f.nth(1))**2
            elif f.degree()==2 and f.nth(1)==0:
                ratio=-f.nth(0)/f.nth(2)
            else:
                continue
            if ratio in (0,1):
                continue  # U would be torsion
            k=(ratio-1)/ratio
            B=k*k/ratio
            twists.append(B)
            if gp.ellrank(gp.ellinit([0,gp(str(B))]))[1]>1:
                return None
        return polynomial.degree(),tuple(sorted(set(twists)))
    roots=list(polynomial.ground_roots())
    for z in roots:
        if m==3:
            if z in (0,-1,1):
                continue
            if all((w:=evaluate(three_map(n,t),z)) is not None and w>0 and w!=1
                   for (n,t),_ in spec):
                return None
        else:
            if z in (0,1):
                continue
            coords=[evaluate(two_map(n,t)[0],z) for (n,t),_ in spec]
            if any(a is None or a==0 for a in coords):
                continue
            if min(coords)>0 and z>1 or max(coords)<0 and z<1:
                return None
    return polynomial.degree(),tuple(roots)


def direction_certificate(board,m):
    C=characters(board)
    families=defaultdict(list)
    for v,char in C.items():
        a,b,*tail=v
        t=tail[0] if tail else 0
        k=gcd(a,b)
        n=k if a>0 or a==0 and b>0 else -k
        families[a//n,b//n].append(((n,t),char))
    for (u,v),rows in families.items():
        if len(rows)<2:
            continue
        for relation in Matrix([char for _,char in rows]).T.nullspace():
            denominator=lcm(*(q.q for q in relation))
            spec=tuple((nt,int(denominator*c)) for (nt,_),c in zip(rows,relation) if c)
            proof=certificate(spec,m)
            if proof is not None:
                return (u,v),spec,proof
    return None


def check_maps():
    # A missing X(P)^3 = Y(P)^2-1 factor in the scaled tangent would
    # change the ordinate of every even multiple.
    r,y=ordinates(2)
    assert r==(x*x-9)/(4*x*x)
    assert y==(x**4+18*x*x-27)/(8*x**3)
    a,b=two_map(2,0)
    assert a==x*(x**3+8)/(4*(x**3-1))
    assert b==(x**6-20*x**3-8)/(8*(x**3-1)**2)


if __name__=="__main__":
    check_maps()
    print("Both normalized tangent formulas verified.")
