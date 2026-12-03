"""Independent finite-field point counts and filtered-table check from defining equations."""

import csv
import gzip
from itertools import product
from math import gcd
from pathlib import Path

from flint import fq_default_ctx
import sympy as sp

SQUARES = Path(__file__).resolve().parents[1]
T = sp.symbols("T")


def profiles():
    with gzip.open(SQUARES / "effective/single-axis-74.csv.gz", "rt") as inp:
        rows = {tuple(int(r[k]) for k in ("left","middle","right")): not r["first_prime"]
                for r in csv.DictReader(inp)}
    direct = {(a,b,c) for a,b,c in product(range(6),repeat=3)
              if a <= c and gcd(gcd(a,b),c) == 1}
    assert {row for row in rows if max(row)<=5} == direct
    first = sorted(row for row in direct if rows[row] and max(row)==5)
    assert first == [(0,5,1),(1,4,5),(2,3,5),(2,5,3)]
    fail, balanced = set(), set()
    for c, allowed in rows.items():
        if not allowed:
            continue
        orientations = [(c[0], e*c[1], h*c[2]) for e,h in product((-1,1), repeat=2)]
        if not any(sum(r)%3 == 0 and (sum(r)!=0 or (r[2]-r[0])%9 == 0) for r in orientations):
            fail.add(c)
        # Independent characterization: if a balanced orientation is forced
        # at 3, reversing one term gives each of the other half-sums.
        if sum(c) == 2*max(c) and all(k%3 for k in c):
            alt = [-k if k == max(c) else k for k in c]
            if (alt[0]-alt[2])%9:
                balanced.add(c)
    assert fail == balanced and len(fail) == 177
    print("first profiles", first, "refined exclusions", len(fail))


def frobenius(coeffs, p, genus):
    counts = []
    for k in range(1, genus+1):
        field = fq_default_ctx(p, k, "a")
        q = p**k
        count = 0
        for digits in product(range(p), repeat=k):
            t = field(list(digits))
            y = field(0)
            for coef in coeffs:
                y = y*t+int(coef)
            count += 1 if y == 0 else 2 if y.is_square() else 0
        lead = field(int(coeffs[0]))
        count += 2 if lead.is_square() else 0
        counts.append(q+1-count)
    # Newton identities for det(1 - Frobenius*u), then reciprocity.
    c = [1]
    for k in range(1, genus+1):
        num = -sum(c[k-i]*counts[i-1] for i in range(1,k+1))
        assert not num%k
        c.append(num//k)
    return c + [p**j*c[genus-j] for j in range(1,genus+1)]


def five():
    # Direct tangent/chord calculation of [5] as 2(2P)+P on E_d,
    # cancelling y by y^2=x^3-d^2*x (P has x=1).
    t = T
    f = 1-t
    x2 = sp.cancel((3-t)**2/(4*f)-2)
    y2 = sp.cancel((3-t)*(1-x2)/(2*f)-1)  # y(2P)/y(P)
    slope = sp.cancel((3*x2*x2-t)/(2*y2*f))
    x4 = sp.cancel(f*slope*slope-2*x2)
    y4 = sp.cancel(slope*(x2-x4)-y2)
    x5 = sp.cancel(f*((y4-1)/(x4-1))**2-x4-1)
    A = (5*t*t-2*t+1)*(t**4-12*t**3-26*t*t+52*t+1)
    B = (t*t-2*t+5)*(t**4+52*t**3-26*t*t-12*t+1)
    assert sp.cancel(x5-(A/B)**2)==0
    h = sp.Poly(2*B**2-A**2,t)
    assert frobenius(h.all_coeffs(), 5, 5) == [1,2,5,0,5,-10,25,0,625,1250,3125]
    for a, expected in ((3,[1,3,13,21,49]),(4,[1,-1,13,-7,49])):
        g = sp.Poly((A+a*B)*pow(a+1,-1,7),t)
        assert frobenius(g.all_coeffs(),7,2)==expected
    # Compute supports without rational irreducible factorization: the five
    # generating square classes have disjoint finite simple zero sets.
    d = T
    ratio = sp.cancel(x5.subs(T,d*d))
    char = []
    for j in (-1,0,1):
        h = sp.cancel((2-ratio+j*d)/(1+j*d)).as_numer_denom()
        numerator, denominator = (sp.Poly(p,d) for p in h)
        odd = sp.Poly(1,d)
        for pol in (numerator,denominator):
            for fac,e in pol.sqf_list()[1]:
                if e%2:
                    odd *= fac
        assert odd.degree()==24
        char.append(odd.monic())
    polys = char+[sp.Poly(d-1,d),sp.Poly(d+1,d)]
    assert all(f.gcd(g).degree()==0 for i,f in enumerate(polys) for g in polys[:i])
    assert sum(f.degree() for f in polys)+1 == 75
    print("051 direct multiplication, five square classes, both Frobenius checks passed")



def group_crosscheck():
    # Enumerate signs directly in E(F_{p^2}); every F_p abscissa lifts there.
    import sys
    sys.path.insert(0,str(SQUARES/"effective"))
    from curves import components
    character_rows = {c:set() for c in ((1,4,5),(2,3,5),(2,5,3))}
    for p in (11,23,29):
        K = fq_default_ctx(p,2,"w")
        def add(P,Q):
            if P is None or Q is None:
                return Q if P is None else P
            x,y = P
            z,w = Q
            if x == z and y == -w:
                return None
            m = (3*x*x-1)/(2*y) if x==z else (w-y)/(z-x)
            u = m*m-x-z
            return u, m*(x-u)-y
        roots = {}
        for a in range(p):
            x = K(a)
            y = (x**3-x).sqrt()
            values = [None]
            for j in range(5):
                values.append(add(values[-1], (x,y)))
            roots[a] = values
        for c in ((1,4,5),(2,3,5),(2,5,3)):
            f, = [f for f,k in components(c) if f.total_degree()>1]
            for d,s in product(range(1,p),repeat=2):
                P = [roots[((1+i*s)*pow(d,-1,p))%p][n] for i,n in zip((-1,0,1),c)]
                def sign(pt,k):
                    return (pt[0], k*pt[1]) if pt else None
                hits = any(add(add(P[0],sign(P[1],a)),sign(P[2],b)) is None
                           for a,b in product((-1,1),repeat=2))
                assert hits == (int(f(d,s))%p == 0)
            masks = set()
            classes = [(i,j) for i,j in product((-1,0,1),repeat=2) if (i,j)!=(0,0)]
            for d,s in product(range(1,p),repeat=2):
                cells = [1+i*s+j*d for i,j in classes]
                if int(f(d,s))%p or any(v%p==0 for v in cells):
                    continue
                if all(int(f.derivative(k)(d,s))%p==0 for k in (0,1)):
                    continue
                cells += [d*(1-s)*((1-s)**2-d*d)]
                masks.add(tuple(pow(v%p,(p-1)//2,p)!=1 for v in cells))
            if masks:
                first = next(iter(masks))
                for mask in masks:
                    character_rows[c].add(tuple(a!=b for a,b in zip(first,mask)))
    for c,rows in character_rows.items():
        # Count the annihilator by checking each square-class word directly.
        for n,want in ((8,16),(9,16)):
            count = sum(all(sum(a*b for a,b in zip(mask,word))%2==0 for mask in rows)
                        for word in product((0,1),repeat=n))
            assert count == want
    print("three full plane equations agree with signed group arithmetic at 11, 23, 29")


def residual_discs():
    import sys
    sys.path.insert(0,str(SQUARES/"effective"))
    from curves import components
    p=43
    sq={x*x%p for x in range(p)}
    # Independently glue the outside square progression to its reflections
    # row by row. Left and right entries determine the first progression.
    boards=set()
    for first,last in product(sq,repeat=2):
        mid=(first+last)*22%p
        d=(last-mid)%p
        if mid in sq and { (2-last)%p,(2-mid)%p,(2-first)%p,(1-d)%p,(1+d)%p }<=sq:
            boards.add((d,(mid-1)%p))
    for profile,want in (((2,3,5),{(0,3)}),((2,5,3),{(20,20),(23,20)})):
        f, = [g for g,k in components(profile) if g.total_degree()>1]
        a={(d,s) for d,s in product(range(p),repeat=2)
           if all(pow((1+i*s+j*d)%p,21,p)!=42 for i,j in product((-1,0,1),repeat=2))
           and int(f(d,s))%p==0}
        b={(d,s) for d,s in boards if int(f(d,s))%p==0}
        assert a==b==want
        assert all(any(int(f.derivative(k)(d,s))%p for k in (0,1)) for d,s in a)
        print(profile,"smooth square discs mod 43",sorted(a))


if __name__ == "__main__":
    profiles()
    five()
    group_crosscheck()
    residual_discs()

