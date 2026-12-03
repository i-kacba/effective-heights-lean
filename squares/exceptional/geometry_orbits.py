#!/usr/bin/env python3
"""Exact branch data, section multiples and symmetry counts for six marks."""
from collections import Counter
from itertools import combinations, product
from math import gcd


def canonical(row):
    divisor = gcd(*row)
    row = tuple(x // divisor for x in row)
    return min(row, tuple(-x for x in row))


def cross(a, b):
    return tuple(a[(i+1)%3]*b[(i+2)%3] - a[(i+2)%3]*b[(i+1)%3] for i in range(3))


def branch_data():
    lines = {canonical((1,i,j)): (1 << a) | (1 << (3+b))
             for a,i in enumerate((-1,0,1)) for b,j in enumerate((-1,0,1))}
    lines[canonical((0,1,0))] = 0b111000
    lines[canonical((0,0,1))] = 0b000111
    points = {}
    for a,b in combinations(lines,2):
        p = canonical(cross(a,b))
        points.setdefault(p,set()).update((a,b))
    return lines, points


def surface_invariants():
    lines, points = branch_data()
    through = Counter(map(len, points.values()))
    centers = {canonical((-i,1,0)) for i in (-1,0,1)}
    centers |= {canonical((-j,0,1)) for j in (-1,0,1)}
    assert len(centers) == 6 and all(len(points[p]) == 4 for p in centers)
    χ = 0
    contributions = Counter()
    for character in range(64):
        branch = {line for line,mask in lines.items() if (character & mask).bit_count()%2}
        assert len(branch)%2 == 0
        degree = len(branch)//2
        shifts = [len(branch & through_p)//2 for through_p in points.values()]
        intersection = degree*(degree-3)-sum(b*(b-1) for b in shifts)
        assert intersection%2 == 0
        chi = 1+intersection//2
        χ += chi
        contributions[chi] += 1
    print('intersection multiplicities:', sorted(through.items()))
    print('character chi values:', sorted(contributions.items()), 'sum:', χ)
    return χ


def main():
    χ = surface_invariants()
    rows = [a for a in product(range(-4,5),repeat=3) if 10 <= sum(c*c for c in a) <= 23]
    flips = {min(a,tuple(-c for c in a)) for a in rows}
    reversals = {min(a,a[::-1],tuple(-c for c in a[::-1])) for a in flips}
    abs_rows = {min(tuple(map(abs,a)),tuple(map(abs,a[::-1]))) for a in rows}
    assert len(flips)==169
    for name in ('flips','reversals','abs_rows'):
        entries = len(locals()[name])
        print(name, entries, 'ordered pairs', entries*entries,
              'unordered pairs', entries*(entries+1)//2)
    rounded = [a for a in rows if sum(max(0, 2*abs(w)-1)**2 for w in a) < 64
               < sum((2*abs(w)+1)**2 for w in a)]
    abs_rounded = {min(tuple(map(abs,a)),tuple(map(abs,a[::-1]))) for a in rounded}
    print('geometrically reachable', len(rounded), 'absolute reversal classes', len(abs_rounded),
          'matrix orbits', len(abs_rounded)*(len(abs_rounded)+1)//2)
    small = []
    for u,v in product(range(10,24),repeat=2):
        d2 = 32*u*v-160*(u+v)+480
        dl = 32*u*v-80*(u+v)
        kd = 64*(u+v-6)
        kl = 64*(u+v)
        lm = 80*(u+v)
        small.append((9*d2-3*kd, 3*dl-kl, 3*(lm-480)))
    print('small menu minima (twice RR correction, -Serre intersection):',
          *(min(row[k] for row in small) for k in (0,1)))
    print('small menu support M-degree upper:', max(item[2] for item in small))
    assert χ+min(row[0] for row in small)//2>0 and min(row[1] for row in small)>0
    trace_upper = 2*19**2
    square_lower = 32*13**4
    d2 = square_lower-160*7*trace_upper+480*7**2
    dl = square_lower-80*7*trace_upper
    kd = 64*(trace_upper-42)
    kl = 64*trace_upper
    print('general menu RR lower, anti-effective margin, support M-degree upper:',
          χ+(9*d2-3*kd)//2, 3*dl-kl, 3*(80*trace_upper-7*480))
    assert χ+(9*d2-3*kd)//2>0 and 3*dl-kl>0


if __name__ == '__main__':
    main()

