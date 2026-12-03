"""Finite input counts and Pluecker comparisons for PART4."""

import argparse
from collections import Counter
from itertools import combinations, product
from math import gcd, isqrt


def determinant(first, second):
    a,b=first
    c,d=second
    return a*d-b*c


def cm_row_count(bound):
    m=isqrt(4*bound//3)+1
    scalars=sum(a*a-a*b+b*b<=bound for a,b in product(range(-m,m+1),repeat=2))
    return scalars,scalars*scalars-1


def unoriented_rows(cap):
    return [(a,b) for a,b in product(range(cap+1),range(-cap,cap+1)) if a>0 or a==0<b]


def primitive_ray(row):
    a,b=row
    common=gcd(a,b)
    return a//common,b//common


def no_pivot_counts(cap):
    rows=unoriented_rows(cap)
    support_counts=Counter()
    for size in range(3,len(rows)+1):
        for support in combinations(rows,size):
            if len({primitive_ray(row) for row in support})<3:
                continue
            determinants={abs(determinant(a,b)) for a,b in combinations(support,2)}
            if 1 in determinants or gcd(*determinants)!=1:
                continue
            support_counts[size]+=1
    return support_counts


def example():
    rows=((1,0),(0,-1),(-1,-1),(-3,-4),(4,-3),(-6,-1),(-1,-6),(-7,2),(2,7))
    minors=[abs(determinant(a,b)) for a,b in combinations(rows,2)]
    assert len({primitive_ray(row) for row in rows})==9
    assert gcd(*minors)==1 and 14<max(minors)<=112
    assert sum(value*value for value in minors)<254043
    assert max(a*a+b*b for a,b in rows)<97
    assert all((a+b>0)==(i//3==i%3) for i,(a,b) in enumerate(rows))
    print('gap witness:',max(minors),sum(value*value for value in minors),'maximum and sum of squares')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pivot-counts',action='store_true')
    args=parser.parse_args()
    for bound in (7,9,12,121):
        print('norm',bound,'scalars and nonzero CM rows:',cm_row_count(bound))
    if args.pivot_counts:
        from pivot_boxes import pivots
        for bound in (7,9,12):
            print('norm',bound,'unconstrained unit-pivot orbits:',len(pivots(bound,False)[1]))
    print('integer cap-two saturated no-unit-pivot supports:',dict(sorted(no_pivot_counts(2).items())))
    example()
