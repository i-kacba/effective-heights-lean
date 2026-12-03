"""Local evaluations of six boundary quaternion algebras for the three flagship indices."""
from math import prod
from part4_extend import StrictPlace
from part6_local import direct


CASES={
    3401:((359,64439),(257,45007)),
    6161:((103,737047),(31,761,1609)),
    8399:((141086401,),(337,209327)),
}


def samples(q,p,reverse,cap=10000):
    place=StrictPlace(p)
    sign=(-1)**(q//2)
    masks={}
    for t in range(2,min(p,cap+2)):
        den=(1+t*t)%p
        if not den:
            continue
        d=4*t*(1-t*t)*pow(den,-2,p)%p
        if d in (0,1,p-1):
            continue
        funcs=(t*t+2*t-1,t*t-2*t-1,t*t+1) if reverse else (t,t-1,t+1)
        mask=sum((pow(f%p,(p-1)//2,p)!=1)<<i for i,f in enumerate(funcs))
        if mask in masks:
            continue
        x=pow(d,-1,p)
        A,B=place.generic(q,(d,x,[pow((x-i)%p,-1,p) for i in (-1,0,1)]))
        if all(place.pair(z,B,sign) for z in A):
            direct(p,1,q,d)
            masks[mask]=t
            if len(masks)==8:
                break
    # At t=infinity the three monic quadratics with d near 0 all have square class 1.
    if reverse and place.pair(1,q,sign):
        direct(p,1,q,0)
        masks[0]='infinity'
    return masks


def verify():
    from itertools import product as choices
    from cypari2 import Pari
    pari=Pari()
    for q,(direct_primes,reverse_primes) in CASES.items():
        for rev,primes in enumerate((direct_primes,reverse_primes)):
            D=(2-q*q) if rev else (2*q*q-1)
            assert prod(primes)==abs(D) and all(pari.isprime(p) for p in primes)
            sets=[samples(q,p,rev) for p in primes]
            picks=next((v for v in choices(*[sorted(s) for s in sets])
                        if all(sum((m>>j)&1 for m in v)%2==0 for j in range(3))),None)
            print(q,'reverse' if rev else 'direct','masks',[(p,sorted(s)) for p,s in zip(primes,sets)],
                  'matched',picks,flush=True)
            assert picks is not None, (q,D)
            for p,s,mask in zip(primes,sets,picks):
                t=s[mask]
                if t=='infinity':
                    from fractions import Fraction
                    t=Fraction(1,p)
                vals=(t*t+2*t-1,t*t-2*t-1,t*t+1) if rev else (t,t-1,t+1)
                assert mask==sum((int(pari.hilbert(D,pari(str(v)),p))==-1)<<j
                                for j,v in enumerate(vals))
            print('representatives',[(p,s[m]) for p,s,m in zip(primes,sets,picks)])


if __name__=='__main__':
    verify()
