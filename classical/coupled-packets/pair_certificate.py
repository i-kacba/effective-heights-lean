"""Exact rank certificates for selected paired-packet specializations.

Two rational shapes are aligned and scaled to one discriminant, then lifted
by the positive real branches of three cube roots. At a good inert prime the
cube roots reduce uniquely. A prime with valuation coprime to six in the
discriminant ratio certifies the sextic step is irreducible.
"""
from fractions import Fraction
from math import gcd, isqrt
from cypari2 import Pari
from sympy import factorint, primerange

pari=Pari()

def d(shape):
    a,b,c = shape
    return (a**3-b**3-c**3)**2-4*b**3*c**3

def conic(u,v):
    return u*(u+v),v*(u+v),u*u+u*v+v*v

def sample_pair(name):
    if name=="mixed-conic":
        a=conic(1,2)
        b=conic(101,200)
    elif name=="doubling-line":
        a=(3,1,2)
        b=(301,101,200)
    else:
        raise ValueError(name)
    return a, b[1:]+b[:1]

def dis_ratio(a,b):
    return Fraction(d(a),d(b))

def witness(ratio):
    fac_a,fac_b=factorint(abs(ratio.numerator)),factorint(ratio.denominator)
    out = [(p, fac_a.get(p,0)-fac_b.get(p,0)) for p in set(fac_a)|set(fac_b)
           if p>1 and gcd(fac_a.get(p,0)-fac_b.get(p,0),6)==1]
    if not out:
        raise ValueError("no one-prime irreducibility certificate")
    return min(out)

def mod_rat(q,p):
    return q.numerator*pow(q.denominator,-1,p)%p

def make_roots(a,b,p,delta):
    if any(Fraction(x).denominator%p==0 for x in a+b):
        return None
    b=[delta*mod_rat(Fraction(y),p)%p for y in b]
    a=[mod_rat(Fraction(x),p) for x in a]
    cubes=[(x**3+y**3)%p for x,y in zip(a,b)]
    half=sum(cubes)*pow(2,-1,p)
    rad=[(half-v)%p for v in cubes]
    if not all(rad):
        return None
    t=[pow(x,pow(3,-1,p-1),p) for x in rad]
    return [[t[1]*t[2]%p,t[0]*t[2]%p,t[0]*t[1]%p],
            [x*y%p for x,y in zip(a,t)],
            [x*y%p for x,y in zip(b,t)]]

def marks(G,p):
    out=[]
    for i in range(3):
        others=[j for j in range(3) if j!=i]
        a=[G[others[0]][j]*G[others[1]][j]%p for j in range(3)]
        if i==0:
            D=d(a)%p
        else:
            assert d(a)%p==D
        out.extend([(4*a[(j+1)%3]*a[(j+2)%3]%p,4*(2*a[j]**3-sum(x**3 for x in a))%p)
                    for j in range(3)])
    return D,out

def rank(rows,l):
    A=[list(v) for v in rows]
    r=0
    for j in range(len(A[0]) if A else 0):
        pivot=next((k for k in range(r,len(A)) if A[k][j]%l),None)
        if pivot is None:
            continue
        A[r],A[pivot]=A[pivot],A[r]
        inv=pow(A[r][j],-1,l)
        A[r]=[v*inv%l for v in A[r]]
        for k in range(r+1,len(A)):
            s=A[k][j]
            A[k]=[(x-s*y)%l for x,y in zip(A[k],A[r])]
        r+=1
    return r

def cert(a,b,cubic=False,display=True):
    ratio=dis_ratio(a,b)
    if cubic:
        cube_ratio=Fraction(isqrt(ratio.numerator),isqrt(ratio.denominator))
        assert cube_ratio**2==ratio
        sample_data=cube_ratio
    else:
        sample_data=witness(ratio)
        if display:
            print("sextic valuation witness",sample_data)
    l=7
    rows=[]
    primes=[]
    torsion_prime=None
    for p in primerange(5,15000):
        if p%3!=2 or ratio.numerator*ratio.denominator%p==0:
            continue
        exponent=pow(3,-1,p-1)
        if cubic:
            options=[pow(mod_rat(cube_ratio,p),exponent,p)]
        else:
            v=mod_rat(ratio,p)
            if pow(v,(p-1)//2,p)!=1:
                continue
            cube_root=pow(v,exponent,p)
            delta=int(pari(f"sqrt(Mod({cube_root},{p}))").lift())
            options=[delta,(-delta)%p]
        for s in options:
            G=make_roots(a,b,p,s)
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
            multiples=[E.ellmul(g,k) for k in range(l)]
            row=[multiples.index(Q) for Q in projected]
            if rank(rows+[row],l)>len(rows):
                rows.append(row)
                primes.append(p)
                if display:
                    print(p,s,row)
        if len(rows)>=7 and torsion_prime is not None:
            break
    assert len(rows)==7 and torsion_prime is not None
    if display:
        print("rank 7, torsion control prime",torsion_prime)
    return (sample_data,primes,torsion_prime)

def scale_interval(a,b):
    lo,hi=Fraction(0),Fraction(10)
    r=dis_ratio(a,b)
    assert r>0
    while r>=hi**6:
        hi*=2
    for _ in range(110):
        mid=(lo+hi)/2
        if mid**6<r:
            lo=mid
        else:
            hi=mid
    return lo,hi

def positive_distinct(a,b,display=True):
    dlo,dhi=scale_interval(a,b)
    row0=[]
    row1=[]
    row2=[]
    alo,ahi=[],[]
    # radicands affine in delta^3. Work with endpoint evaluations.
    for i in range(3):
        f=lambda t: (sum(x**3 for x in a)-2*a[i]**3 +
                     t**3*(sum(x**3 for x in b)-2*b[i]**3))/2
        lo,hi=sorted([f(dlo), f(dhi)])
        assert lo>0
        alo.append(lo)
        ahi.append(hi)
    for i in range(3):
        j,k=[o for o in range(3) if o!=i]
        row0.append((alo[j]*alo[k],ahi[j]*ahi[k]))
        row1.append((a[i]**3*alo[i],a[i]**3*ahi[i]))
        row2.append(((dlo*b[i])**3*alo[i],(dhi*b[i])**3*ahi[i]))
    box=sorted(row0+row1+row2)
    assert all(lo2>hi1 for (_,hi1),(lo2,_) in zip(box,box[1:]))
    if display:
        print("positive distinct, min/max cube intervals",
              [(float(low),float(high)) for low,high in box])

if __name__=="__main__":
    rank_bounds=pari.ellinit([0,-48]).ellrank()
    assert list(rank_bounds)[:2]==[1,1]
    print("rank of all-equal packet twist:",rank_bounds)
    for seed in ("mixed-conic","doubling-line"):
        a,b=sample_pair(seed)
        print(seed,a,b)
        positive_distinct(a,b)
        cert(a,b)
