"""Necessary circulation test for a span-two physical curve with real slopes."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import product

from sector_bounds import determinant


def reaches(start,target,outgoing):
    todo=[start]
    seen={start}
    while todo:
        node=todo.pop()
        if node==target:
            return True
        for neighbour in outgoing[node]:
            if neighbour not in seen:
                seen.add(neighbour)
                todo.append(neighbour)
    return False


def circulation(matrix,ratio):
    edges=[]
    for i,(a,b) in enumerate(matrix):
        sign=a+b*ratio
        if sign:
            row,col=i//3,3+i%3
            edges.append((row,col) if sign>0 else (col,row))
    outgoing=[[] for _ in range(6)]
    for source,target in edges:
        outgoing[source].append(target)
    return all(reaches(target,source,outgoing) for source,target in edges)


def passes_circulation(matrix):
    assert len(matrix)==9 and all(row!=(0,0) for row in matrix)
    cuts=sorted({Fraction(-a,b) for a,b in matrix if b})
    assert cuts
    probes=[cuts[0]-1,*((left+right)/2 for left,right in zip(cuts,cuts[1:])),cuts[-1]+1]
    # A sign pattern with zeros can be tested by deleting those edges. For
    # the exact directions at x(v)=0 exchange the input columns separately.
    if any(circulation(matrix,ratio) for ratio in [*cuts,*probes]):
        return True
    return circulation([(b,a) for a,b in matrix],Fraction(0))


def signed_latin():
    slopes=((1,2),(2,1),(2,0))
    minors={abs(determinant(a,b)) for a,b in product(slopes,repeat=2)}
    assert minors=={0,2,3,4}
    unsigned=[slopes[(i+j)%3] for i,j in product(range(3),repeat=2)]
    counts=Counter()
    for signs in product((1,-1),repeat=9):
        matrix=[(a*sgn,b*sgn) for (a,b),sgn in zip(unsigned,signs)]
        counts[passes_circulation(matrix)]+=1
    witness=[(1,2),(2,1),(2,0),(2,1),(2,0),(-1,-2),(2,0),(1,2),(-2,-1)]
    assert not passes_circulation(witness)
    print('signed no-unit Latin boards:',dict(counts),'(True means the necessary test passed)')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('entries',type=int,nargs='*',help='18 entries in packet order')
    args=parser.parse_args()
    if args.entries:
        if len(args.entries)!=18:
            parser.error('expected 18 entries')
        print(passes_circulation(list(zip(args.entries[::2],args.entries[1::2]))))
    else:
        signed_latin()
