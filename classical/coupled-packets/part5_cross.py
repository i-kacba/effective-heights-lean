"""Cross-direction ordinate certificates from exact Cayley characters."""
from ast import literal_eval
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement
from math import gcd
import sys

from sympy import Matrix, Poly, QQ, ZZ
from sympy.matrices.normalforms import smith_normal_decomp

from part5_cayley import K, X, characters, three_map, two_map, z2


def expression_solver(chars):
    """Integer column-image membership and coordinates via Smith transformations."""
    A=Matrix(chars).T
    D,S,T=smith_normal_decomp(A,domain=ZZ)
    r=sum(bool(D[i,i]) for i in range(min(D.shape)))
    assert S*A*T==D
    def solve(v):
        w=S*Matrix(v)
        if any(w[i] for i in range(r,D.rows)):
            return None
        c=[0]*D.cols
        for i in range(r):
            c[i],remaining=divmod(int(w[i]),int(D[i,i]))
            if remaining:
                return None
        out=T*Matrix(c)
        assert A*out==Matrix(v)
        return tuple(map(int,out))
    return solve


def pair_add(a,b):
    return a[0]+b[0],a[1]+b[1]


def pair_multiply(a,b):
    return a[0]*b[0]+z2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def pair_divide(a,b):
    d=b[0]**2-z2*b[1]**2
    return pair_multiply(a,(b[0]/d,-b[1]/d))


def pair_power(a,n):
    if n<0:
        a=pair_divide((K.one,K.zero),a)
        n=-n
    res=K.one,K.zero
    while n:
        if n&1:
            res=pair_multiply(res,a)
        n//=2
        if n:
            a=pair_multiply(a,a)
    return res


@lru_cache(maxsize=None)
def ordinate(spec,m):
    """Normalized ordinate, or its rational multiplier of Y when m=2."""
    if m==2:
        product=K.one,K.zero
        for (n,t),e in spec:
            a=two_map(n,t)[1]
            w=pair_divide((K.one,a),(-K.one,a))
            product=pair_multiply(product,pair_power(w,e))
        b,c=pair_divide(pair_add(product,(K.one,K.zero)),
                        pair_add(product,(-K.one,K.zero)))
        assert not b
        return c
    product=K.one
    for (n,t),e in spec:
        product*=three_map(n,t)**e
    return (product+1)/(product-1)


def condition(a,b,c,m):
    s=a+b+c
    t=a*b+a*c+b*c
    u=a*b*c
    if m==2:
        return 27*(z2*u+s)**2-t*(z2*t+9)**2
    return 27*(u+s)**2-t*(t+9)**2


@lru_cache(maxsize=None)
def witness(specs,m):
    try:
        readings=tuple(ordinate(s,m) for s in specs)
    except ZeroDivisionError:
        return None
    numerator=condition(*readings,m).numer
    if not numerator:
        return None
    poly=Poly(numerator.as_expr(),X,domain=QQ).clear_denoms()[1]
    factors=poly.factor_list()[1]
    degenerates={0,1} if m==2 else {-1,0,1}
    for f,_ in factors:
        if f.degree()==1 and -f.nth(0)/f.nth(1) not in degenerates:
            return None
        if m==1 and f.degree()==2 and f.nth(1)==0:
            return None
    return poly.degree(),tuple(sorted(f.degree() for f,e in factors for _ in range(e)))


def normalized_spec(terms,exponents,m):
    result=defaultdict(int)
    for (n,t),v in zip(terms,exponents):
        if n<0:
            n,t,v=-n,(-t)%m,-v
        result[n,t]+=v
    return tuple(sorted((k,v) for k,v in result.items() if v))


def triples(board,m):
    chars=characters(board)
    signed={}
    directions=defaultdict(list)
    for v,char in chars.items():
        a,b,*tail=v
        t=tail[0] if tail else 0
        g=gcd(a,b)
        n=g if a>0 or a==0 and b>0 else -g
        directions[a//n,b//n].append(((n,t),char))
        signed[a,b,t]=char
        signed[-a,-b,(-t)%m]=tuple(-x for x in char)
    for (u,v),rows in directions.items():
        def coefficient(a,b):
            return a//u if u else b//v
        solve=expression_solver([c for _,c in rows])
        known={}
        for (a,b,t),c in signed.items():
            n=coefficient(a,b)
            if (a,b)==(n*u,n*v):
                known[a,b,t]=normalized_spec([(n,t)],[1],m)
                continue
            e=solve(c)
            if e is not None:
                known[a,b,t]=normalized_spec([k for k,_ in rows],e,m)
        for A,B in combinations_with_replacement(sorted(known),2):
            # Two multiples on the same direction already obey the chord equation.
            if A[:2]==(coefficient(*A[:2])*u,coefficient(*A[:2])*v) and \
               B[:2]==(coefficient(*B[:2])*u,coefficient(*B[:2])*v):
                continue
            C=(-A[0]-B[0],-A[1]-B[1],(-A[2]-B[2])%m)
            if C[:2]==(0,0):
                continue
            n=coefficient(*C[:2])
            if C in known:
                s=known[C]
            elif C[:2]==(n*u,n*v):
                s=normalized_spec([(n,C[2])],[1],m)
            else:
                continue
            yield (u,v),(A,B,C),tuple(sorted((known[A],known[B],s)))


def certificate(board,m):
    tested=set()
    for direction,points,spec in triples(board,m):
        if spec in tested:
            continue
        tested.add(spec)
        answer=witness(spec,m)
        if answer:
            return direction,points,spec,answer
    return None


def cross_delta6():
    b=((1,0),(0,6),(-1,-3),(-1,-4),(1,5),(1,1),(0,-1),(-1,-2),(0,-5))
    # A+2V, 3V, -A-5V.
    spec=tuple(sorted(((((1,0),-1),((5,0),-1)),
                       (((3,0),1),),
                       (((1,0),1),((5,0),1),((6,0),1)))))
    assert any(direction==(0,1) and s==spec for direction,_,s in triples(b,1))
    result=witness(spec,1)
    assert result==(264,(78,186)),result
    print("Delta=6 nine-distinct record:", result)


if __name__=="__main__":
    if "--check" in sys.argv:
        cross_delta6()
    else:
        m=int(sys.argv[1])
        for line in sys.stdin:
            if line.startswith("("):
                board=literal_eval(line.split(") ",1)[0]+")" if ") " in line else line)
                print(board,certificate(board,m),flush=True)
