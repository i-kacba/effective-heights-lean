"""Enumerate primitive three-term S-unit identities on the t=1/3 value line."""
from itertools import combinations, combinations_with_replacement
from math import gcd
from halphen_period import kernel


def line_identities():
    roots = (-999,0,46657,47385,None)
    for degree in (1,2,3):
        products = {}
        for indices in combinations_with_replacement(range(5),degree):
            c = [1]
            for i in indices:
                terms = [1,0] if roots[i] is None else [-roots[i],1]
                c = [x*terms[0]+y*terms[1] for x,y in zip(c+[0],[0]+c)]
            products[indices] = c
        count = 0
        for keys in combinations(products,3):
            sets = list(map(set,keys))
            if any(s & t for s,t in combinations(sets,2)):
                continue
            relations = kernel(list(zip(*(products[k] for k in keys))))
            if not relations:
                continue
            rel, = relations
            denom = abs(rel[0].denominator*rel[1].denominator*rel[2].denominator)
            coeff = [int(x*denom) for x in rel]
            coeff = [x//gcd(*coeff) for x in coeff]
            print("degree",degree,"factors",keys,"coefficients",coeff)
            count += 1
        print("degree",degree,"identities",count)
        assert count == (10 if degree==1 else 0)


if __name__ == "__main__":
    line_identities()
