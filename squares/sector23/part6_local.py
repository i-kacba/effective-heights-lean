"""Strict witnesses and prime-power obstructions for adjacent two-support profiles."""
from functools import lru_cache
from part4_extend import StrictPlace, prime_list
from part3_discs import entries


PAIRS=((49,241),(289,319),(271,359),(361,241),
       (361,311),(359,439),(359,449),(31,479))


def homog(n,x,t,m):
    """t^((n²-1)/2) psi_n(x/t), valid at all primitive (x:t) for odd n."""
    x,t=x%m,t%m
    y4=16*(x**3-x*t*t)**2%m
    base=(0,1,1,(3*x**4-6*x*x*t*t-t**4)%m,
          2*(x**6-5*x**4*t*t-5*x*x*t**4+t**6)%m)
    @lru_cache(None)
    def rec(n):
        if n<5:
            return base[n]
        k=n//2
        if n%2==0:
            return rec(k)*(rec(k+2)*rec(k-1)**2-rec(k-2)*rec(k+1)**2)%m
        left=rec(k+2)*rec(k)**3
        right=rec(k-1)*rec(k+1)**3
        return ((y4*left-right) if k%2==0 else (left-y4*right))%m
    return rec(n)


def forms(n,s,t,m):
    r=(n*n-1)//4
    den=homog(n,t,s,m)
    nums=[]
    for h in (-1,0,1):
        k=3*h*h-1
        z=t-h*s
        nums.append(homog(n,h*z+k*s,z,m)*pow((-1)**(n//2)*pow(k,r,m),-1,m)%m)
    return nums,den


def ratios(af,bf,p):
    A,B=af
    C,E=bf
    return [(v*B%p,u*E%p) for u,v in zip(A,C)]


def residue(place,a,b,strict):
    p=place.p
    sign=(-1)**(b//2)
    def square(t):
        return (not strict and t%p==0) or pow(t%p,(p-1)//2,p)==1
    def good(u,v,sign):
        return square(2*v*v-u*u) and all(square((u+t*v)*sign*(1+t)) for t in place.roots)
    if good(a,b,sign):
        return 0
    if (place.roots or p%4==1) and good(b,a,(-1)**(a//2)):
        return 1 if place.roots else None
    for d in range(2,(p+1)//2):
        if not square(1+d) or not square(1-d):
            continue
        x=pow(d,-1,p)
        chart=d,x,[pow((x-h)%p,-1,p) for h in (-1,0,1)]
        if all(good(u,v,sign) for u,v in ratios(place.generic(a,chart),place.generic(b,chart),p)):
            return d
    return 'empty'


def direct(p,a,b,chart):
    from part4_extend import sqrt_two
    sign=(-1)**(b//2)
    if chart is None:
        assert p%4==1
    else:
        assert all(pow((1+j*chart)%p,(p-1)//2,p) in (0,1) for j in (-1,1))
    for u,v in ratios(entries(a,chart,p),entries(b,chart,p),p):
        assert pow((2*v*v-u*u)%p,(p-1)//2,p)==1
        for t in sqrt_two(p):
            assert pow(((u+t*v)*sign*(1+t))%p,(p-1)//2,p)==1


def power_discs(a,b,p,k,charts=None):
    """Enumerate the two primitive charts of P1(Z/p^k), retaining old discs if given."""
    m=p**k
    sq={t*t%m for t in range(m)}
    roots=[t for t in range(m) if t*t%m==2%m]
    sign=(-1)**(b//2)
    for s,t in [(s,1) for s in range(m)]+[(1,t) for t in range(0,m,p)]:
        d0=s%p if t==1 else None
        if charts is not None and d0 not in charts:
            continue
        if t==1:
            if (1-s)%m not in sq or (1+s)%m not in sq:
                continue
        elif p%4!=1 or any((t*(t+j))%m not in sq for j in (-1,1)):
            continue
        pairs=ratios(forms(a,s,t,m),forms(b,s,t,m),m)
        if all((2*v*v-u*u)%m in sq and all((u+r*v)*sign*(1+r)%m in sq for r in roots)
               for u,v in pairs):
            yield s,t


def survey(limit, pairs=PAIRS):
    unresolved={pair:[] for pair in pairs}
    for p in prime_list(limit):
        place=StrictPlace(p)
        for a,b in pairs:
            d=residue(place,a,b,True)
            if d=='empty':
                unresolved[a,b].append(p)
            else:
                direct(p,a,b,d)
    for pair,ps in unresolved.items():
        print(pair,'without a nonvanishing witness through',limit,ps,flush=True)
    return unresolved


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--limit',type=int,default=20000)
    ap.add_argument('--flagships',action='store_true',
                    help='check the two additional non-Pell candidates 6161 and 8399')
    args=ap.parse_args()
    pairs=((1,6161),(1,8399)) if args.flagships else PAIRS
    result=survey(args.limit,pairs)
    for pair,missing in result.items():
        if pair in ((289,319),(359,449)):
            assert args.limit<7 or 7 in missing
        elif pair in PAIRS:
            assert all(p>50000 for p in missing),(pair,missing)
