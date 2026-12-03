"""Finite tests using the global row contents and canonical halves."""
import argparse
from collections import Counter
import csv
from functools import lru_cache
import gzip
from itertools import product
from math import isqrt
from pathlib import Path
import sys

MENU = Path(__file__).parent.parent / "profiles" / "residual-74.csv.gz"
ZERO = None


def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))


def pure_power(a,p):
    if a < p:
        return False
    while a%p == 0:
        a //= p
    return a == 1


def restrictions(word,p):
    return tuple(1 if a == 1 else 2 if p%8 == 7 and pure_power(a,p) else 0
                 for a in word)


@lru_cache(maxsize=None)
def square_roots(p):
    roots = [[] for _ in range(p)]
    for x in range(p):
        roots[x*x%p].append(x)
    return roots


def admissible_roots(values,p,fixed):
    roots = square_roots(p)
    for l,m,r in product(*(roots[x] for x in values)):
        if fixed:
            good = all(roots[(u+k*m)*pow(1+k,-1,p)%p]
                       for k in roots[2%p] for u in (l,r))
            good = good and all(roots[(l+k*r)*pow(1+k,-1,p)%p]
                                for k in roots[-1])
            if not good:
                continue
        yield l,m,r


def add(P,Q,D,p):
    if P is ZERO:
        return Q
    if Q is ZERO:
        return P
    x,y = P
    u,v = Q
    if x == u and (y+v)%p == 0:
        return ZERO
    slope = ((3*x*x-D*D)*pow(2*y%p,-1,p) if x == u
             else (v-y)*pow((u-x)%p,-1,p))%p
    t = (slope*slope-x-u)%p
    return t,(slope*(x-t)-y)%p


@lru_cache(maxsize=200000)
def mul(n,P,D,p):
    if n < 0:
        n = -n
        P = ZERO if P is ZERO else (P[0],-P[1]%p)
    result = ZERO
    while n:
        if n&1:
            result = add(result,P,D,p)
        n //= 2
        if n:
            P = add(P,P,D,p)
    return result


@lru_cache(maxsize=None)
def charts(p):
    roots = square_roots(p)
    fourths = {pow(x,4,p) for x in range(1,p)}
    reps, unseen = [], set(range(1,p))
    while unseen:
        u = min(unseen)
        reps.append(u)
        unseen.difference_update(u*f%p for f in fourths)
    result = []
    for m in (0, *sorted(set(reps)&{i for i in range(1,p) if roots[i]})):
        steps = [u for u in range(p) if roots[(m-u)%p] and roots[(m+u)%p]]
        dvals = steps if m else [u for u in (0,*reps) if u in steps]
        for d in dvals:
            for s in (steps if m or d else list(set(reps)&set(steps))):
                if all(roots[(m+i*s+j*d)%p] for i,j in product((-1,1),repeat=2)):
                    result.append((m,d,s))
    return result



@lru_cache(maxsize=200000)
def row_options(x,D,p,kind):
    values = tuple((x+j*D)%p for j in (-1,0,1))
    if kind == 1 and not any(values):
        return ()
    # For cyclotomic support at its ramified prime the gcd may contain p.
    fixed = kind != 0 and any(values)
    options = set()
    for l,m,r in admissible_roots(values,p,fixed):
        ordinate = l*m*r%p
        if D:
            u = (l+m)*(m+r)%p
            H = u,u*(l+r)%p
            options.add((H,ordinate))
        else:
            options.add((None,ordinate))
    return tuple(options)


def phase_ok(a,b,c,S,y,p):
    # For three aligned unit ordinates with equal reduced abscissae, an
    # exact zero-sum phase forces p | c-a by the first formal digit.
    return S != 0 or y == 0 or a+b+c != 0 or (c-a)%p == 0


def chart_passes(word,t,p):
    m,D,S = t
    xs = [(m+i*S)%p for i in (-1,0,1)]
    options = [row_options(x,D,p,k) for x,k in zip(xs,restrictions(tuple(map(abs,word)),p))]
    if any(not opts for opts in options):
        return False
    if not D and not all(xs):
        # Singular reduction of a mark on the short cusp equation.
        return True
    phased = S == 0 and all(y for _,y in options[1])
    yref = options[1][0][1]
    lists = []
    for x,a,opts in zip(xs,word,options):
        states = set()
        for H,y in opts:
            W = mul(a,H,D,p) if D else (-a*x*pow(y,-1,p))%p
            phase = a if y == yref else -a
            states.add((W,phase))
        lists.append(states)
    for (U,a),(V,b) in product(lists[0],lists[1]):
        if D:
            W = add(U,V,D,p)
            target = ZERO if W is ZERO else (W[0],-W[1]%p)
        else:
            target = -(U+V)%p
        if any(W == target and (not phased or phase_ok(a,b,c,S,yref,p))
               for W,c in lists[2]):
            return True
    return False


def discriminant_columns(word):
    """Fixed quadratic character of column contents at one ramified prime."""
    a,b,c = word
    discriminant = 2*(a*a+c*c)-b*b
    if not discriminant:
        return None,()
    core = discriminant
    square_part = 1
    for p in range(2,isqrt(abs(discriminant))+1):
        while core%(p*p) == 0:
            core //= p*p
            square_part *= p
    q = abs(core)
    if not prime(q) or not (core > 0 and q%8 in (1,5) or core < 0 and q%8 == 7):
        return None,()
    exceptions = [square_part]
    for u,v in product((-1,1),repeat=2):
        C = u*a+b+v*c
        exceptions.append(abs(C if C else v*c-u*a))
    for p in range(5,max(exceptions)+1):
        if p == q or p%8 == 3 or not prime(p):
            continue
        if any(t%p == 0 for t in exceptions) and pow(core%p,(p-1)//2,p) != 1:
            return None,()
    return q, (0,1,2) if core > 0 else (1,)


def column_chart_passes(word,t,p,columns):
    m,D,S = t
    xs = [(m+i*S)%p for i in (-1,0,1)]
    values = [tuple((x+j*D)%p for j in (-1,0,1)) for x in xs]
    req = restrictions(tuple(map(abs,word)),p)
    if any(k == 1 and not any(v) for k,v in zip(req,values)):
        return False
    possibilities = [list(admissible_roots(v,p,k != 0 and any(v)))
                     for k,v in zip(req,values)]
    for rv in product(*possibilities):
        if any(any(r) and r not in allowed_column(v,p)
               for j in columns
               for r,v in [(tuple(row[j] for row in rv), tuple(row[j] for row in values))]):
            continue
        yy = [l*b*r%p for l,b,r in rv]
        if not D and not all(xs):
            return True
        if D:
            H = [((l+b)*(b+r)%p,(l+b)*(b+r)*(l+r)%p) for l,b,r in rv]
            A,B,C = (mul(a,P,D,p) for a,P in zip(word,H))
        else:
            A,B,C = (-a*x*pow(y,-1,p)%p for a,x,y in zip(word,xs,yy))
        if S == 0 and yy[1]:
            aligned = [a*(1 if y == yy[1] else -1) for a,y in zip(word,yy)]
            if not phase_ok(*aligned,S,yy[1],p):
                continue
        if D:
            if add(add(A,B,D,p),C,D,p) is None:
                return True
        elif (A+B+C)%p == 0:
            return True
    return False


@lru_cache(maxsize=16384)
def allowed_column(values,p):
    return frozenset(admissible_roots(values,p,True))


def profiles(path):
    with gzip.open(path,"rt") as source:
        for record in csv.DictReader(source):
            word = tuple(int(record[key]) for key in ("left","middle","right"))
            if all(word):
                yield word


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--norm",type=int,default=74)
    parser.add_argument("--prime",type=int,default=127)
    args = parser.parse_args()
    words = [w for w in profiles(MENU) if max(w)<=args.norm]
    primes = [p for p in range(5,args.prime+1) if p%8 != 3 and prime(p)]
    writer = csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow(["left","middle","right","first_prime","tested_primes","column_prime","column_test","signs"])
    counts=Counter()
    for w in words:
        column_prime, columns = discriminant_columns(w)
        if column_prime not in primes:
            column_prime = None
        scheduled = [p for p in primes if p == column_prime or any(restrictions(w,p))]
        first = None
        a,b,c = w
        phases = [(u*a,b,v*c) for u,v in product((1,-1),repeat=2)]
        for p in scheduled:
            if p == column_prime:
                phases = [k for k in phases if any(column_chart_passes(k,t,p,columns) for t in charts(p))]
            else:
                phases = [k for k in phases if any(chart_passes(k,t,p) for t in charts(p))]
            if not phases:
                first = p
                break
        counts[first if first else "survives" if scheduled else "no_test"] += 1
        writer.writerow([*w,first or "",len(scheduled),column_prime or "",
                         "" if column_prime is None else "all" if len(columns)==3 else "centre",
                         " ".join(("+" if a>0 else "-")+("+" if c>0 else "-") for a,_,c in phases)])
    print(len(words),dict(counts),file=sys.stderr)


if __name__ == "__main__":
    main()
