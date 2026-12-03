"""Compute incidence orbits and test every orientation of the archived grids."""
from collections import Counter
import csv
from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path


def root3(n):
    lo, hi = 0, 1
    while hi**3 < n:
        hi *= 2
    while lo < hi:
        mid = (lo + hi)//2
        if mid**3 < n:
            lo = mid + 1
        else:
            hi = mid
    return lo if lo**3 == n else None


def relabelings():
    for rs,cs in product(permutations(range(3)),repeat=2):
        yield tuple(3*i+j for i in rs for j in cs)
        yield tuple(3*j+i for i in rs for j in cs)


def edge_closure(edges):
    blocks = list(range(6))
    for edge in edges:
        i,j = divmod(edge,3)
        new,old = blocks[i],blocks[3+j]
        blocks = [new if x==old else x for x in blocks]
    closed = sum(blocks[i] == blocks[3+j] for i,j in product(range(3),repeat=2))
    return 6-len(set(blocks)), closed


def nonlinear(a,b,c,d,empty_companion=False):
    s = Fraction(d,64)
    u,v = b/(a+s),c/(a+7*s)
    if not empty_companion:
        u,v = 2*u,8*v
    num, den = root3(v.numerator), root3(v.denominator)
    return num is not None and den is not None and (Fraction(num,den)-1)**6 == u


def run():
    perms = list(relabelings())
    unseen = set(combinations(range(9),4))
    while unseen:
        mask = min(unseen)
        orbit = {tuple(sorted(p[i] for i in mask)) for p in perms}
        print(mask, "orbit size",len(orbit),"rank and closure size",edge_closure(mask))
        unseen -= orbit
    counts = Counter()
    with Path(__file__).with_name("near_grids.csv").open() as stream:
        for record in csv.DictReader(stream):
            a,b,c,d,e,mult,arch = map(int,record.values())
            vals = tuple(i+j-a for i in (a,d,e) for j in (a,b,c))
            assert min(vals)>0 and len(set(vals))==9
            assert sum(root3(v) is not None for v in vals)==8
            tests = set()
            for p in perms:
                x,y,z = [vals[p[i]] for i in range(3)]
                if x*55**3*206**3 + y*24**3*206**3 == 2*z*24**3*55**3:
                    tests.add("row threefold")
                if nonlinear(x,y,vals[p[3]],vals[p[8]]):
                    tests.add("nonlinear threefold")
                if nonlinear(x,y,vals[p[3]],vals[p[8]],empty_companion=True):
                    tests.add("empty companion")
            for name in sorted(tests | {"all"}):
                counts[name,"primitive"] += arch
                counts[name,"sample"] += mult
    for name in ("all","row threefold","nonlinear threefold","empty companion"):
        print(name,"primitive",counts[name,"primitive"],"sample",counts[name,"sample"])


if __name__ == "__main__":
    run()

