#!/usr/bin/env python3
"""Use the actual rounding box and axis-weighted heights in the boundary test."""

import argparse
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import isqrt

from boundary_sections import cross, rows, witness
from orbit_sieve_targets import LOG2_UPPER, target


def direction_error(a, scale=100):
    """Round an upper bound on the squared orthogonal error up to 1/scale."""
    lo = [max(0,2*w-1) for w in a]
    hi = [2*w+1 for w in a]
    dot_bounds = []
    precision = 10**8
    for states in product((0,1,2), repeat=3):
        fixed = {i:(lo[i] if state==0 else hi[i])
                 for i,state in enumerate(states) if state!=2}
        free = [i for i in range(3) if i not in fixed]
        rest = 64-sum(w*w for w in fixed.values())
        if not sum(lo[i]**2 for i in free) <= rest <= sum(hi[i]**2 for i in free):
            continue
        square = sum(a[i]**2 for i in free)
        linear = sum(a[i]*w for i,w in fixed.items())
        if square == 0:
            dot_bounds.append(Q(linear))
        elif all(lo[i]**2*square <= rest*a[i]**2 <= hi[i]**2*square for i in free):
            dot_bounds.append(linear+Q(isqrt(rest*square*precision**2),precision))
    minimum = min(dot_bounds)
    error = min(Q(3,4),sum(w*w for w in a)-minimum**2/64)
    return -(-error.numerator*scale//error.denominator)


def search(a,b,weight_a,weight_b,scale=100):
    A = [scale*w*w-weight_a for w in a]
    B = [scale*w*w-weight_b for w in b]
    budget = sum(A+B)
    x0,y0 = scale*cross(b),scale*cross(a)
    Sa = [sum(sorted(A,reverse=True)[:k]) for k in range(4)]
    Sb = [sum(sorted(B,reverse=True)[:k]) for k in range(4)]
    # f_A(x)=x+sum_i (A_i-x)^+ is the maximum of four affine functions.
    # Take the largest admissible y, budget-f_A(x), and project all
    # remaining inequalities onto x. The largest feasible x minimizes p.
    walls = [(1-k,budget-Sa[k]-y0) for k in range(4)]
    walls.append((1,budget-Sb[1]))
    walls.extend((1+(l-1)*(1-k), l*budget-Sb[l]-(l-1)*Sa[k])
                 for l in (2,3) for k in range(4))
    low,high = x0,budget-y0
    for slope,bound in walls:
        if slope > 0:
            high = min(high,bound//slope)
        elif slope < 0:
            low = max(low,-(-bound//slope))
        elif bound < 0:
            return None
    if low > high:
        return None
    x=high
    left = [max(0,w-x) for w in A]
    p = sum(left)
    y = budget-x-p
    right = [max(0,w-y) for w in B]
    assert y >= y0 and sum(right) <= p
    left[0] += p-sum(left)
    right[0] += p-sum(right)
    cells=[[0]*3 for _ in range(3)]
    for i,j in product(range(3),repeat=2):
        cells[i][j] = min(left[i],right[j])
        left[i] -= cells[i][j]
        right[j] -= cells[i][j]
    assert not any(left+right)
    negative = sum(max(0,-v) for v in A+B)
    constant = Q(2*p,scale)+Q(5*negative,3*scale)+Q(13*(cross(a)+cross(b)),3)
    return constant,x,y,cells


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all",action="store_true",help="also optimize the original 393 orbits")
    args = parser.parse_args()
    menu = rows()
    errors = {a:direction_error(a) for a in menu}
    print(json.dumps({"error_upper_over_100":{"".join(map(str,a)):v for a,v in errors.items()}}))
    counts = Counter()
    for a,b in combinations_with_replacement(menu,2):
        baseline = witness(a,b)
        if baseline and not args.all:
            continue
        degree_on_J0_over_8 = sum(v*v for v in a+b)-cross(a)-cross(b)-6
        options = []
        for extra in range(1,151):
            ca,cb = errors[a]+extra,errors[b]+extra
            W = search(a,b,ca,cb)
            if W is None:
                # Increasing both weights only makes the boundary test harder.
                break
            C,x,y,cells = W
            height_factor = 1+50*C/extra
            options.append((height_factor,ca,cb,x,y,cells))
        status = "weighted certificate" if options else "no weighted certificate"
        counts[status] += 1
        result = {"a":a,"b":b,"status":status,"original_intersection_on_J0_over_8":
                  degree_on_J0_over_8}
        if options:
            H,ca,cb,x,y,cells = min(options)
            result.update(weight_numerators=(ca,cb),z=x,t=y,cells=cells,
                          denominator=100,height_bound_over_log2=str(H),
                          sieve_B=target(H))
        if baseline:
            factor = Q(2*baseline[0]+3,3)
            if sum(v != 0 for v in a+b) == 2:
                factor = Q(47,46)
                if a == b == (0,4,0):
                    factor = Q(23,40)/LOG2_UPPER
            better = min(H,factor) if options else factor
            result.update(original_sieve_B=target(factor),best_sieve_B=target(better))
        print(json.dumps(result))
    print(json.dumps(counts))


if __name__ == "__main__":
    main()
