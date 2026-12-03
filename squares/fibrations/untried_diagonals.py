#!/usr/bin/env python3
"""Compare primitive diagonal unit tests on the (2,3,5) and (2,5,3) charts."""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import product
from math import isqrt

DIAGONALS = ((0,4,8),(2,4,6))
SIGNS = tuple(product((1,-1), repeat=2))


def roots(p):
    table = [[] for _ in range(p)]
    for x in range(p):
        table[x*x%p].append(x)
    return table


def reps(p, table, power, only_squares=False):
    powers = {pow(x,power,p) for x in range(1,p)}
    seen = set()
    for x in range(1,p):
        if x not in seen and (not only_squares or table[x]):
            seen.update(x*a%p for a in powers)
            yield x


def grid(m,d,s,p):
    return tuple((m+i*s+j*d)%p for i,j in product((-1,0,1), repeat=2))


def charts(p, table):
    for m in reps(p,table,4,True):
        for d in range(p):
            if not (table[(m-d)%p] and table[(m+d)%p]):
                continue
            for s in range(p):
                g = grid(m,d,s,p)
                if all(table[x] for x in g):
                    yield m,d,s,g
    if p%4 == 1:
        for x in reps(p,table,4):
            for d,s in [(x,s) for s in range(p)]+[(0,x)]:
                g = grid(0,d,s,p)
                if all(table[v] for v in g):
                    yield 0,d,s,g


def add(P,Q,d,p):
    if P is None or Q is None:
        return Q if P is None else P
    x,y = P
    u,v = Q
    if x == u:
        if (y+v)%p == 0:
            return None
        h = (3*x*x-d*d)*pow(2*y%p,-1,p)%p
    else:
        h = (v-y)*pow((u-x)%p,-1,p)%p
    z = (h*h-x-u)%p
    return z,(h*(x-z)-y)%p


@lru_cache(maxsize=16384)
def multiply(n,P,d,p):
    S = None
    while n:
        if n&1:
            S = add(S,P,d,p)
        P = add(P,P,d,p)
        n //= 2
    return S


def orient(P,sgn,p):
    return None if P is None else (P[0],sgn*P[1]%p)


def check_word(profile,word,r,d,s,p):
    signed = (word[0]*profile[0],profile[1],word[1]*profile[2])
    mids = [r[i]*r[i]%p for i in (1,4,7)]
    yy = [r[i]*r[i+1]*r[i+2]%p for i in (0,3,6)]
    if not s and yy[1]:
        phases = [c if y == yy[1] else -c for c,y in zip(signed,yy)]
        C = sum(phases)
        delta = phases[2]-phases[0]
        if (not C and delta%p) or (not d and C%p):
            return False
    if not d:
        return not all(yy) or sum(c*m*pow(y,-1,p) for c,m,y in zip(signed,mids,yy))%p == 0
    halves = []
    for i,n in zip((0,3,6),profile):
        l,e,b = r[i:i+3]
        u = (l+e)*(e+b)%p
        halves.append(multiply(n,(u,u*(l+b)%p),d,p))
    return add(add(orient(halves[0],word[0],p),halves[1],d,p),
               orient(halves[2],word[1],p),d,p) is None


def diag_unit(row,p,table):
    l,e,r = row
    for i in table[p-1]:
        if not table[((l+i*r)*pow((1+i)%p,-1,p))%p]:
            return False
    for rt in table[2%p]:
        inv = pow((1+rt)%p,-1,p)
        if any(not table[((a+rt*e)*inv)%p] for a in (l,r)):
            return False
    return True


def scan(profile,p):
    table = roots(p)
    before, after = set(),set()
    removed = [0]*4
    first_removed = {}
    for m,d,s,g in charts(p,table):
        no_diag = set()
        with_diag = set()
        if not d and not s and p > max(2*sum(profile), abs(profile[0]-profile[2]), profile[0]+profile[2]):
            continue
        for r in product(*(table[x] for x in g)):
            good = all(diag_unit(tuple(r[i] for i in diag),p,table) for diag in DIAGONALS)
            for k,word in enumerate(SIGNS):
                if k in with_diag or (not good and k in no_diag):
                    continue
                if check_word(profile,word,r,d,s,p):
                    no_diag.add(k)
                    if good:
                        with_diag.add(k)
            if len(with_diag)==4:
                break
        before |= no_diag
        after |= with_diag
        for k in no_diag - with_diag:
            removed[k] += 1
            first_removed.setdefault(k,(m,d,s))
    return before,after,removed,first_removed


def direct(profile,p,only=None):
    """Literal affine triples, quadratic-algebra squares and repeated addition."""
    vals = [[z for z in range(p) if z*z%p==j] for j in range(p)]
    gaussian = {((x*x-y*y)%p,2*x*y%p) for x,y in product(range(p),repeat=2)}
    real = {((x*x+2*y*y)%p,2*x*y%p) for x,y in product(range(p),repeat=2)}
    masks = set(),set()

    def intersect(A,B,d):
        if A is None:
            return B
        x,y = A
        z,v = B
        if x == z and (y+v)%p == 0:
            return None
        numerator, denominator = (3*x*x-d*d,2*y) if A==B else (y-v,x-z)
        slope = numerator*pow(denominator,p-2,p)%p
        intercept = (y-slope*x)%p
        third = (slope*slope-(x+z))%p
        return third,(-slope*third-intercept)%p

    for m,d,s in (product(range(p),repeat=3) if only is None else [only]):
        if not (m or d or s):
            continue
        g = [(m-d-s)%p,(m-s)%p,(m+d-s)%p,
             (m-d)%p,m,(m+d)%p,(m-d+s)%p,(m+s)%p,(m+d+s)%p]
        if not all(vals[z] for z in g):
            continue
        for r in product(*(vals[z] for z in g)):
            for k,(u,v) in enumerate(SIGNS):
                if k in masks[1]:
                    continue
                coeff = (u*profile[0],profile[1],v*profile[2])
                ordinates = [(r[j]*r[j+1]*r[j+2])%p for j in (0,3,6)]
                if s == 0 and ordinates[1]:
                    ds = [a if y == ordinates[1] else -a for a,y in zip(coeff,ordinates)]
                    if (sum(ds)==0 and (ds[2]-ds[0])%p) or (d==0 and sum(ds)%p):
                        continue
                if d == 0:
                    if all(ordinates) and sum(a*g[i]*pow(y,p-2,p)
                                              for i,a,y in zip((1,4,7),coeff,ordinates))%p:
                        continue
                else:
                    R = None
                    for j,n in zip((0,3,6),coeff):
                        x = (r[j]+r[j+1])*(r[j+1]+r[j+2])%p
                        y = (r[j]+r[j+2])*x*(1 if n>0 else -1)%p
                        for _ in range(abs(n)):
                            R = intersect(R,(x,y),d)
                    if R is not None:
                        continue
                masks[0].add(k)
                passes = True
                for l,b,h in ((r[0],r[4],r[8]),(r[2],r[4],r[6])):
                    if p%4==1 and (((l+h)*((p+1)//2))%p,((h-l)*((p+1)//2))%p) not in gaussian:
                        passes = False
                    if p%8 in (1,7) and any(((2*b-x)%p,(x-b)%p) not in real for x in (l,h)):
                        passes = False
                if passes:
                    masks[1].add(k)
    return masks


def overlap_witnesses():
    for p,m,d,s,scale in ((7321,571,1,572,1),(521041,23842,1,23841,49)):
        m,d,s = (scale*x%p for x in (m,d,s))
        def square(z):
            return z%p==0 or pow(z%p,(p-1)//2,p)==1
        def root(z):
            return next(t for t in range((p+1)//2) if t*t%p==z%p)
        i = root(-1)
        rt = root(2)
        e = root(m)
        assert all(square(value) for value in grid(m,d,s,p))
        for delta in (s+d,s-d):
            l,r = (root(m+delta),root(m-delta))
            for v in (i,-i):
                assert square((l+v*r)*pow((1+v)%p,-1,p))
            for v in (rt,-rt):
                for a in (l,r):
                    assert square((a+v*e)*pow((1+v)%p,-1,p))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--max-prime",type=int,default=97)
    args = parser.parse_args()
    overlap_witnesses()
    print("Both earlier overlapping-denominator charts pass the diagonal tests.",flush=True)
    for profile in ((2,3,5),(2,5,3)):
        before_all, after_all = set(range(4)),set(range(4))
        total_removed = [0]*4
        tested = 0
        for p in range(5,args.max_prime+1,2):
            if any(p%d==0 for d in range(2,isqrt(p)+1)) or p%8==3:
                continue
            before,after,removed,examples = scan(profile,p)
            if p in (5,7,13):
                assert (before,after) == direct(profile,p)
            if p==17:
                assert direct(profile,p,(1,3,0)) == (set(range(4)),set())
            before_all &= before
            after_all &= after
            tested += 1
            total_removed = [x+y for x,y in zip(total_removed,removed)]
            print(profile,p,sorted(before),sorted(after),removed,examples,flush=True)
        print(profile,"total",tested,sorted(before_all),sorted(after_all),
              total_removed,flush=True)


if __name__=="__main__":
    main()
