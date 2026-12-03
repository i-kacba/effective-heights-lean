"""A cross of the mixed conic and the negative-D identity cubic.

The fixed normalized shared mark comes from a rational mixed-conic shape.
The other shape is over Q(t), t^3=2187/937. The free cube value j is
chosen rational. Field embeddings at inert primes use unique cube roots.
"""
from fractions import Fraction
from itertools import combinations
from sympy import primerange
from pair_certificate import marks, rank, pari

T3=Fraction(2187,937)
J=Fraction(1,2)

def L(a,b,c):
    return a**3-b**3-c**3

def qmod(q,p):
    return q.numerator*pow(q.denominator,-1,p)%p

def cube_mod(x,p):
    return pow(x%p,pow(3,-1,p-1),p)

def cross_mod(p,j=J):
    if (T3.denominator*j.denominator)%p==0:
        return None
    t=cube_mod(qmod(T3,p),p)
    a,b,c=(t**3+2)%p,(3*t)%p,(t**3-1)%p
    l=L(a,b,c)%p
    if not b*c*l%p:
        return None
    scale=L(7,3,6)*b*c*pow(18*l,-1,p)%p
    a0=7*pow(3,-1,p)%p
    d0,m,n=(scale*val*pow(3,-1,p)%p for val in (a,b,c))
    if m*n%p!=2%p:
        return None
    j=qmod(j,p)
    A,M,N=a0**3%p,m**3%p,n**3%p
    den=(A-(M-1)*j)%p
    if den==0:
        return None
    ell3=j*(j+1-N)*pow(den,-1,p)%p
    h=(j+(M-1)*ell3)%p
    z=(ell3+N-j)%p
    ell,v,w,u=[cube_mod(q,p) for q in (ell3,j,h,z)]
    if not (ell*v*w*u)%p:
        return None
    return [[u,w,d0*ell*pow(w,-1,p)%p],
            [v,1,m*ell%p],
            [a0*ell*pow(v,-1,p)%p,ell,n]]

def cert(j=J):
    l=7
    rows=[]
    torsion_prime=None
    for p in primerange(5,15000):
        if p%3!=2:
            continue
        G=cross_mod(p,j)
        if G is None:
            continue
        D,P=marks(G,p)
        if not D:
            continue
        if (p+1)%l:
            torsion_prime=torsion_prime or p
            continue
        E=pari.ellinit([0,pari.Mod(16*D,p)])
        projected=[E.ellmul(list(Q),(p+1)//l) for Q in P]
        g=next((Q for Q in projected if len(Q)>1),None)
        if g is None:
            continue
        multiples=[E.ellmul(g,i) for i in range(l)]
        row=[multiples.index(Q) for Q in projected]
        if rank(rows+[row],l)>len(rows):
            rows.append(row)
            print(p,row)
        if len(rows)>=7 and torsion_prime is not None:
            break
    assert len(rows)==7 and torsion_prime is not None
    print("rank 7, torsion control prime",torsion_prime)

def interval(q):
    q=Fraction(q)
    return (q,q)

def add(A,B):
    return (A[0]+B[0],A[1]+B[1])

def neg(A):
    return (-A[1],-A[0])

def sub(A,B):
    return add(A,neg(B))

def mul(A,B):
    vals=[a*b for a in A for b in B]
    return (min(vals),max(vals))

def ivdiv(A,B):
    if B[0]<=0<=B[1]:
        raise ZeroDivisionError
    return mul(A,(1/B[1],1/B[0]))

def power(A,n):
    if n==0:
        return interval(1)
    if n%2==1 or A[0]>=0:
        return (A[0]**n,A[1]**n)
    raise ValueError("power on a signed interval")

def root(A,n):
    def one(a):
        if a<0:
            raise ValueError("negative radicand")
        low,high=Fraction(0),max(1,a)
        for _ in range(120):
            mid=(low+high)/2
            if mid**n<a:
                low=mid
            else:
                high=mid
        return low,high
    return (one(A[0])[0],one(A[1])[1])

def cross_interval(J):
    t=root(interval(T3),3)
    a,b,c=add(interval(T3),interval(2)),mul(interval(3),t),sub(interval(T3),interval(1))
    ll=sub(sub(power(a,3),power(b,3)),power(c,3))
    scale=ivdiv(mul(interval(Fraction(L(7,3,6),18)),mul(b,c)),ll)
    a0=interval(Fraction(7,3))
    d0,m,n=[mul(interval(Fraction(1,3)),mul(scale,val)) for val in (a,b,c)]
    A,M,N=[power(val,3) for val in (a0,m,n)]
    j=J
    den=sub(A,mul(sub(M,interval(1)),j))
    ell3=ivdiv(mul(j,sub(add(j,interval(1)),N)),den)
    h=add(j,mul(sub(M,interval(1)),ell3))
    z=sub(add(ell3,N),j)
    cubes=[[z,h,ivdiv(mul(power(d0,3),ell3),h)],
           [j,interval(1),mul(M,ell3)],
           [ivdiv(mul(A,ell3),j),ell3,N]]
    return cubes

def physical(cubes):
    box=sorted(point for row in cubes for point in row)
    return box[0][0]>0 and all(lo2>hi1 for (_,hi1),(lo2,_) in zip(box,box[1:]))

if __name__=="__main__":
    cubes=cross_interval(interval(J))
    assert physical(cubes)
    print("positive distinct j =",J)
    cert(J)
