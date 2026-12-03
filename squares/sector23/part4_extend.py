"""Find strict, nonsingular residue witnesses at every prime in a finite interval."""
from math import isqrt
from part4_sieve import Place


def sqrt_two(p):
    if p%8 in (3,5):
        return []
    if p%8==7:
        r=pow(2,(p+1)//4,p)
    else:
        n=p-1
        e=0
        while n%2==0:
            e+=1; n//=2
        z=3
        while pow(z,(p-1)//2,p)==1:
            z+=1
        c=pow(z,n,p)
        r=pow(2,(n+1)//2,p)
        t=pow(2,n,p)
        while t!=1:
            h,i=t,0
            while h!=1:
                h=h*h%p; i+=1
            g=pow(c,1<<(e-i-1),p)
            r=r*g%p; c=g*g%p; t=t*c%p; e=i
    assert r*r%p==2
    return (r,-r)


class StrictPlace:
    generic = Place.generic
    def __init__(self,p):
        self.p=p
        self.roots=sqrt_two(p)

    def square(self,n):
        return pow(n%self.p,(self.p-1)//2,self.p)==1

    def pair(self,u,v,sign):
        return self.square(2*v*v-u*u) and all(self.square((u+t*v)*sign*(1+t)) for t in self.roots)

    def witness(self,q):
        p=self.p
        sign=(-1)**(q//2)
        if self.pair(1,q,sign):
            return 0
        if (self.roots or p%4==1) and self.pair(q,1,1):
            return 1 if self.roots else "infinity"
        for d in range(2,(p+1)//2):
            if not self.square(1+d) or not self.square(1-d):
                continue
            x=pow(d,-1,p)
            chart=(d,x,[pow((x-h)%p,-1,p) for h in (-1,0,1)])
            nums,den=self.generic(q,chart)
            if all(self.pair(u,den,sign) for u in nums):
                return d
        return None


def prime_list(n):
    flags=bytearray([1])*(n+1)
    for p in range(2,isqrt(n)+1):
        if flags[p]:
            flags[p*p::p]=bytes(1+(n-p*p)//p)
    return [p for p in range(3,n+1,2) if flags[p]]


def verify(limit=1000000):
    from collections import Counter
    from part3_discs import entries, residue_charts
    from part4_sieve import sieve
    q=3401
    live, first=sieve(q,5000)
    assert live==[5,29,169,985,q]
    for n,p in first.items():
        # Direct enumeration with three translated division polynomials,
        # both orientations of d and the infinity chart, at each excluding prime.
        assert not residue_charts((0,n,1),p,entries)[1], (n,p)
    assert q*q*2-1 == 359*64439
    ps=prime_list(limit)
    divisors=prime_list(isqrt(limit))
    assert ps==[p for p in range(3,limit+1,2) if all(p%l for l in divisors if l*l<=p)]
    counts=Counter()
    for p in ps:
        place=StrictPlace(p)
        d=place.witness(q)
        assert d is not None, p
        d=None if d=="infinity" else d
        if d is None:
            assert p%4==1
        else:
            assert all(pow((1+i*d)%p,(p-1)//2,p) in (0,1) for i in (-1,1))
        nums,B=entries(q,d,p)
        for A in nums:
            assert pow((2*B*B-A*A)%p,(p-1)//2,p)==1
            for r in place.roots:
                assert pow((A+r*B)*pow(1+r,-1,p)%p,(p-1)//2,p)==1
        counts["infinity" if d is None else d if d in (0,1) else "other"]+=1
        if p in (359,64439):
            print("Odd-order boundary prime",p,"surviving d",d)
    print("q=3401, independently checked nonzero unit and raw witnesses", counts,
          "odd primes",len(ps),"through",limit,flush=True)


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit",type=int,default=1000000)
    verify(parser.parse_args().limit)
