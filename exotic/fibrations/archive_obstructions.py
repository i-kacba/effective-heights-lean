"""Exact incidences with the specified cube classes and a primitive-integer distance."""
import csv
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from residual_search import iroot

CLASSES = (1,2,3,4,5,10,11,14)


def cube_class(n,d):
    q = Fraction(n,d)
    return iroot(q.numerator)**3 == q.numerator and iroot(q.denominator)**3 == q.denominator


def closest(n,d):
    k = iroot(n//d)
    return min(Fraction(abs(n-d*x**3),n) for x in (k,k+1))


def run():
    counts = Counter()
    best = None
    with Path(__file__).with_name("near_grids.csv").open() as stream:
        for idx,record in enumerate(csv.DictReader(stream),1):
            a,b,c,d,e,mult,arch = map(int,record.values())
            vals = [i+j-a for i in (a,d,e) for j in (a,b,c)]
            flags = set()
            for r,s in combinations(range(3),2):
                for i,j in combinations(range(3),2):
                    a0,b0,c0,e0 = (vals[3*k+l] for k,l in ((r,i),(r,j),(s,i),(s,j)))
                    diag,anti = a0*e0,b0*c0
                    gap = abs(diag-anti)
                    assert gap == abs((b0-a0)*(c0-a0))
                    for twist in CLASSES:
                        err = closest(gap,twist)
                        hit = (err,idx,r,s,i,j,twist,gap)
                        best = hit if best is None else min(best,hit)
                        if cube_class(gap,twist):
                            flags.add(("determinant",twist))
                        if cube_class(diag+anti,twist):
                            flags.add(("permanent",twist))
            for i,j in combinations(range(9),2):
                for k in set(range(9))-{i,j}:
                    for twist in CLASSES:
                        if cube_class(vals[i]+vals[j],twist*vals[k]):
                            flags.add(("three entries",twist))
            for name in {name for name,twist in flags}:
                counts[name,"primitive"] += arch
                counts[name,"sample"] += mult
            for key in flags:
                counts[key] += arch
    print("counts",sorted(counts.items(), key=str))
    print("minimum relative gap-class residual, data row (1-based), row/column pair, d, absolute gap product",best)


if __name__ == "__main__":
    run()
