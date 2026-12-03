"""Exact all-lifts sieve for short references with nonunit integer pivots."""

import argparse
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt
from random import Random

from reference_sieve import (SHIFT_COUNTS, all_same_base, candidates, chord_value, finite_data,
                             multiply, negate_shift, rotate_shift, survives)
from sector_bounds import determinant
from unimodular_packets import add, cayley


PIVOT=((1,2),(2,1))
ROWS=tuple(row for row in product(range(-2,3),repeat=2) if row!=(0,0))
PRIMES=tuple(p for p in range(601,6000,6) if all(p%d for d in range(2,1+isqrt(p))))
KINDS={'rainbow':(1,-1),'same':(-1,-1),'repeat+':(1,0),'repeat-':(-1,0),
       'repeat2+':(2,0),'repeat2-':(-2,0)}


def point(row,bases,prime):
    a,b=row
    u,v=bases
    return add(multiply(u,a,prime),multiply(v,b,prime),prime)


def reference(pivot,kind):
    m,n=KINDS[kind]
    return (*pivot,tuple(m*a+n*b for a,b in zip(*pivot)))


def permitted_rows(ref):
    return [row for row in ROWS if all(abs(determinant(row,p))!=1 for p in ref)]


def add_shift(first,second,group):
    if group=='flex':
        return (first+second)%3
    ai,aj=divmod(first,4)
    bi,bj=divmod(second,4)
    an,af=divmod(ai,3)
    bn,bf=divmod(bi,3)
    return 4*(3*((an+bn)%3)+(af+bf)%3)+(aj^bj)


def multiply_shift(s,n,group):
    if group=='flex':
        return s*n%3
    i,j=divmod(s,4)
    nonflex,flex=divmod(i,3)
    return 4*(3*(nonflex*n%3)+(flex*n%3))+(j if n%2 else 0)


def offset_targets(pivot,group,all_cosets):
    size=SHIFT_COUNTS[group]
    if not all_cosets:
        orbits={'mixed':(0,1,4,5),'six':(0,1,4,5,12,13,17,21)}
        return [(0,0,t) for t in orbits.get(group,(0,1))]
    pairs=list(product(range(size),repeat=2))
    image={tuple(add_shift(multiply_shift(u,a,group),multiply_shift(v,b,group),group)
                 for a,b in pivot) for u,v in pairs}
    classes={pair:min((add_shift(pair[0],i,group),add_shift(pair[1],j,group)) for i,j in image)
             for pair in pairs}
    targets=set()
    for pair,t in product(set(classes.values()),range(size)):
        representatives=[]
        for flip in (False,True):
            u,v,s=(tuple(negate_shift(k,group) for k in (*pair,t)) if flip else (*pair,t))
            for _ in range(3):
                representatives.append((*classes[u,v],s))
                u,v,s=(rotate_shift(k,group) for k in (u,v,s))
        targets.add(min(representatives))
    return sorted(targets)


def pivot_orbits(kind):
    def canonical(pivot):
        return min(tuple((row[swap]*i,row[1-swap]*j) for row in pivot)
                   for swap,i,j in product((False,True),(-1,1),(-1,1)))
    result=set()
    for pair in product(ROWS,repeat=2):
        if abs(determinant(*pair))<2 or reference(pair,kind)[2] not in ROWS:
            continue
        rows=permitted_rows(reference(pair,kind))
        if gcd(*(determinant(a,b) for a,b in combinations(rows,2)))==1:
            result.add(canonical(pair))
    return sorted(result)


@lru_cache(maxsize=60)
def division(prime,degree):
    data=finite_data(prime,'flex')
    points,_,flex=data
    return [p for p in [*flex,*points] if multiply(p,degree,prime) is None]


@lru_cache(maxsize=20)
def prime_data(prime,group):
    return finite_data(prime,group)


@lru_cache(maxsize=1024)
def split_kernel(prime,pivot,group):
    if prime_data(prime,group) is None:
        return None
    degree=abs(determinant(*pivot))
    # A prime is usable only if the entire finite étale kernel splits.
    kernel=[pair for pair in product(division(prime,degree),repeat=2)
            if all(point(row,pair,prime) is None for row in pivot)]
    return kernel if len(kernel)==degree**2 else None


def samples(pivot,group,kind,phase,tau,shifts,labels):
    ref=reference(pivot,kind)
    for prime in PRIMES:
        kernel=split_kernel(prime,pivot,group)
        if kernel is None:
            continue
        points,omega,torsion=prime_data(prime,group)
        rng=Random(prime+71*sum(shifts))
        for _ in range(80*prime):
            u,v=rng.choice(points),rng.choice(points)
            first,second,third=(add(point(row,(u,v),prime),torsion[q],prime)
                               for row,q in zip(ref,shifts))
            reads=[cayley(p,prime) for p in (first,second,third)]
            if None in reads or reads[0]*reads[1]*reads[2]%prime!=1:
                continue
            m,n=KINDS[kind]
            if (third[0]+m*first[0])%prime==(third[0]+n*second[0])%prime==0:
                continue
            if kind=='same':
                intercept=chord_value(first,second,prime)
                base=all_same_base(third,torsion[tau],group,tau,prime)
                if intercept is None or not base:
                    continue
                if (intercept+4-pow(omega,phase,prime)*base*(intercept-4))%prime:
                    continue
            reductions=[]
            for k,l in kernel:
                bases=add(u,k,prime),add(v,l,prime)
                to_point={row:point(row,bases,prime) for row,_ in labels}
                readings=[]
                for row,s in labels:
                    p=add(to_point[row],torsion[s],prime)
                    if p is None:
                        readings.append(1)
                    elif p[0]==0:
                        readings.append(0 if p[1]==prime-4 else -1)
                    else:
                        readings.append(cayley(p,prime))
                reductions.append((prime,readings))
            yield reductions
            break


def screen(pivot,group,kind,phase,target):
    ref=reference(pivot,kind)
    u,v,tau=target
    m,n=KINDS[kind]
    shifts=(u,v,add_shift(add_shift(tau,multiply_shift(u,m,group),group),multiply_shift(v,n,group),group))
    rows=permitted_rows(ref)
    labels=list(product(rows,range(SHIFT_COUNTS[group])))
    witnesses=samples(pivot,group,kind,phase,tau,shifts,labels)
    first=next(witnesses,None)
    if first is None:
        print(pivot,group,kind,phase,target,'no split smooth witnesses',flush=True)
        return False
    survivors={triple for lift in first for triple in candidates([lift])}
    pure_indices={i for i,(row,_) in enumerate(labels) if any(determinant(row,p)==0 for p in pivot)}
    def only_pure_slopes():
        return kind.startswith('repeat') and all(i in pure_indices for triple in survivors for i in triple)
    # Every actual component retains the two reference identities. Stop as
    # soon as no extra triple survives the necessary tests in this box.
    count=1
    for lifts in witnesses:
        survivors={triple for triple in survivors if any(survives(triple,lift) for lift in lifts)}
        count+=1
        if len(survivors)==2 or only_pure_slopes() or count==12:
            break
    expected=set()
    for sign in (-1,1):
        actual_shifts=shifts if sign==1 else tuple(negate_shift(s,group) for s in shifts)
        packet=[((sign*a,sign*b),s) for (a,b),s in zip(ref,actual_shifts)]
        expected.add(tuple(sorted(packet)))
    observed={tuple(labels[i] for i in triple) for triple in survivors}
    assert expected<=observed, (pivot,group,kind,phase,target,expected-observed)
    verdict='literal' if observed==expected else 'two slopes' if only_pure_slopes() else 'inconclusive'
    print(pivot,group,kind,phase,target,len(rows),'rows;',count,'all-lift witnesses;',len(survivors),
          'triples;',verdict,flush=True)
    return verdict!='inconclusive'


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--group',choices=tuple(SHIFT_COUNTS),default='mixed')
    parser.add_argument('--kind',choices=tuple(KINDS),default='rainbow')
    parser.add_argument('--all-integer-pivots',action='store_true')
    parser.add_argument('--all-offset-cosets',action='store_true')
    parser.add_argument('--det',type=int)
    args=parser.parse_args()
    pivots=pivot_orbits(args.kind) if args.all_integer_pivots else [PIVOT]
    failures=[]
    tested=0
    for pivot in pivots:
        if args.det is not None and abs(determinant(*pivot))!=args.det:
            continue
        for target in offset_targets(pivot,args.group,args.all_offset_cosets):
            if args.kind=='repeat-' and target[2]==0:
                continue
            phases=range(3) if args.kind=='same' else (0,)
            for phase in phases:
                if args.kind=='same' and phase==0 and target[2]==0:
                    continue
                tested+=1
                if not screen(pivot,args.group,args.kind,phase,target):
                    failures.append((pivot,phase,target))
    print('tested:',tested)
    print('inconclusive pivot and shift pairs:',failures)
