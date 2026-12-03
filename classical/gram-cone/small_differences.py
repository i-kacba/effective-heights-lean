"""Exact diameter sieve for three distinct rational points on a Mordell curve."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod

from coupled_depths import LN2_HIGH, LN2_LOW, SCALE, ceiling
from common_kernel import add, prime


@cache
def exponents(n):
    n = abs(n)
    entries = {}
    for p in range(2,isqrt(n)+1):
        while n % p == 0:
            entries[p] = entries.get(p,0)+1
            n //= p
    if n > 1:
        entries[n] = 1
    return entries


def small_height(a,b):
    """Successive rigorous lower cutoffs by bit length; return interval in ticks."""
    for j in range(5):
        bits = max(abs(a),abs(b)).bit_length()
        scale = 4**j
        # A coarser certified test before computing Fraction endpoints.
        if (bits-1)*693 > 3000*scale+4062:
            return None
        if j == 4:
            lo = ((bits-1)*LN2_LOW/6-F(677,1000))*SCALE/scale
            hi = (bits*LN2_HIGH/6+F(367,1000))*SCALE/scale
            return lo.numerator//lo.denominator,ceiling(hi)
        a,b = a*(a-8*b)**3,64*b*(a+b)**3
        common = gcd(a,b)
        a,b = a//common,b//common


def model(a,b):
    n = a+b
    valuations = defaultdict(int)
    for base,mult in [(a,2),(b,1),(n,3)]:
        for p,k in exponents(base).items():
            valuations[p] += k*mult
    scale = prod(p**(k//6) for p,k in valuations.items())
    return a*a*b*n**3//scale**6,(F(a*n,scale**2),F(a*n*n,scale**3))


def minus(P,Q):
    x,y = P
    u,v = Q
    if x == u and y == v:
        return None
    slope = (y+v)/(x-u) if x != u else 3*x*x/(2*y)
    X = slope*slope-x-u
    return X,slope*(x-X)-y


def local_types(B, types, p, distinct_lifts=True):
    """Good nonsquare B, inert cubic prime. Test triple of ordered row offsets."""
    assert prime(p) and p%3 == 2 and pow(B%p,(p-1)//2,p) == p-1
    order = p+1
    def multiply(z,w):
        x,y = z
        a,b = w
        return (x*a+B*y*b)%p,(x*b+y*a)%p
    logs = {}
    for y in range(p):
        inv = pow((y*y-B)%p,-1,p)
        generator = ((y*y+B)*inv%p, 2*y*inv%p)
        logs = {}
        z = (1,0)
        while z not in logs:
            logs[z] = len(logs)
            z = multiply(z,generator)
        if len(logs) == order:
            break
    assert len(logs) == order
    chart = {None:0}
    for y in range(p):
        x = pow((y*y-B)%p,pow(3,-1,p-1),p)
        inv = pow((y*y-B)%p,-1,p)
        chart[x,y] = logs[((y*y+B)*inv%p,2*y*inv%p)]
    assert len(set(chart.values())) == order
    def red(P):
        return None if P[0].denominator%p == 0 else tuple(
            t.numerator*pow(t.denominator,-1,p)%p for t in P)
    buckets = defaultdict(lambda:defaultdict(set))
    for code,(U,V) in enumerate(types):
        u,v = red(U),red(V)
        # Needed for injectivity in each residue disc.
        if u is None or v is None or u == v:
            return None
        for P,x in chart.items():
            y,z = chart[add(P,u,p)],chart[add(P,v,p)]
            buckets[(y-x)%order,(z-x)%order][x].add(code)
    possible = set()
    for (dy,dz),bases in buckets.items():
        for x,tags in bases.items():
            for y,other in bases.items():
                z = (-dy-dz-x-y)%order
                if x <= y <= z and z in bases:
                    for a in tags:
                        for b in other:
                            for c in bases[z]:
                                if not distinct_lifts or len({(x,a),(y,b),(z,c)}) == 3:
                                    possible.add(tuple(sorted((a,b,c))))
    return possible


def main():
    models = defaultdict(dict)
    for b in range(1,512):
        for a in range(-511,512):
            if a in (0,-b) or gcd(a,b) != 1:
                continue
            interval = small_height(a,b)
            if interval is None or interval[0] >= SCALE//2:
                continue
            B,(x,y) = model(a,b)
            assert y*y == x**3+B
            # t=8,-4 have torsion on every rational model where they occur.
            if a in (8*b,-4*b):
                interval = (0,0)
            for sign in (-1,1):
                models[B][x,sign*y] = interval
    survivors = {}
    types = []
    for B,pts in models.items():
        if B > 0 and isqrt(B)**2 == B:
            for sign in (-1,1):
                pts[F(0),F(sign*isqrt(B))] = (0,0)
        # A sixth-power-free cube has cube root supported on exponents 0 or 1.
        if all(e%3 == 0 for e in exponents(B).values()):
            root = prod(p**(e//3) for p,e in exponents(B).items())
            pts[F(root if B < 0 else -root),F(0)] = (0,0)
        possible = []
        for P,Q in combinations(pts,2):
            R = minus(P,Q)
            if R in pts:
                lo,hi = (max(pts[X][k] for X in (P,Q,R)) for k in (0,1))
                if hi > 0:
                    possible.append((lo,hi))
                    if B == 297:
                        types.extend(((P,Q),(Q,P)))
        if possible:
            survivors[B] = min(lo for lo,_ in possible),min(hi for _,hi in possible)
    print('Twists before triple test:',len(models))
    print('Possible six-power-free B for a triple of diameter < 1/2:',sorted(survivors))
    print('Least diameter interval in 1/10000 units:',min(x for x,_ in survivors.values()),
          min(y for _,y in survivors.values()))
    print('Curves reaching the minimum interval:',
          [B for B,(x,y) in survivors.items() if x <= min(b for _,b in survivors.values())])
    print('Per-curve lower/upper bounds in ticks:', sorted(survivors.items()))
    assert set(survivors) == {-343,8,9,36,80,100,108,297,784,1225}
    allowed = relaxed = None
    assert len(types) == 12
    print('B=297 ordered offset pairs:',len(types))
    for p in (5,23):
        local = local_types(297,types,p)
        assert local is not None
        liberal = local_types(297,types,p,distinct_lifts=False)
        relaxed = liberal if relaxed is None else relaxed&liberal
        before = None if allowed is None else len(allowed)
        allowed = local if allowed is None else allowed&local
        assert len(allowed) == (24 if p == 5 else 0)
        if before != len(allowed):
            print('prime',p,'surviving row type triples',len(allowed))
        if not allowed:
            break
    assert not allowed
    assert len(relaxed) == 12
    print('Without the residue-disc injectivity test:',len(relaxed))


if __name__ == '__main__':
    main()
