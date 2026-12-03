"""Run the norm-seven unit-pivot checks with C++ for the pair-product search."""

import argparse
from functools import lru_cache
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from pivot_boxes import image_boxes
from reference_sieve import (PRIMES, REPEAT_COEFFICIENTS, SHIFT_COUNTS, SIX_PRIMES, SUM_COEFFICIENTS,
                             negate_shift, rotate, rotate_shift, samples, survives)


@lru_cache(maxsize=6)
def boxes(group,bound,reference=False):
    result=image_boxes(bound,reference,group)
    labels=sorted(set().union(*map(set,result)))
    keys={label:i for i,label in enumerate(labels)}
    return labels, [sorted(keys[label] for label in box) for box in result]


def screen(executable,tmp,group,tau,kind,bound):
    if kind in SUM_COEFFICIENTS:
        reference=(SUM_COEFFICIENTS[kind],(-1,0))
    elif kind in REPEAT_COEFFICIENTS and kind not in ('repeat+','repeat-'):
        reference=(REPEAT_COEFFICIENTS[kind],(0,0))
    elif group in ('mixed','six') and (kind=='rainbow' or kind.startswith('same')):
        sign=1 if kind=='rainbow' else -1
        reference=((sign,0),(sign,0))
    else:
        reference=False
    labels,boxes_and_ids=boxes(group,bound,reference)
    tests=[]
    primes=SIX_PRIMES if group=='six' else PRIMES
    for prime in primes:
        tests.extend(samples(prime,group,tau,kind,labels))
        if len(tests)>=6:
            break
    assert len(tests)>=6
    tests.sort(key=lambda t:sum(v<=0 for v in t[1]))
    path=tmp/'witnesses.txt'
    with path.open('w') as stream:
        print(len(boxes_and_ids),len(labels),len(tests),file=stream)
        for prime,values in tests:
            print(prime,*values,file=stream)
        for box in boxes_and_ids:
            print(len(box),*box,file=stream)
    with path.open() as stream:
        result=run([executable],stdin=stream,text=True,capture_output=True,check=True)
    survivors={tuple(labels[int(part)] for part in line.split()) for line in result.stdout.splitlines()}
    # Small remaining lists are checked at independent further primes.
    remaining_labels=sorted({label for triple in survivors for label in triple})
    positions={label:i for i,label in enumerate(remaining_labels)}
    candidate_indices={tuple(positions[label] for label in triple) for triple in survivors}
    for prime in (*primes,1609,1663,1873,1993,2017):
        for test in samples(prime,group,tau,kind,remaining_labels):
            candidate_indices={triple for triple in candidate_indices if survives(triple,test)}
    survivors={tuple(remaining_labels[i] for i in triple) for triple in candidate_indices}
    print(kind,group,tau,len(boxes_and_ids),'boxes;',len(labels),'labels;',len(survivors),'surviving triples',flush=True)
    return survivors


def canonical(first,second,shift,group):
    values=[]
    for _ in range(3):
        values.append((first,second,shift))
        first,second=rotate(first),rotate(second)
        shift=rotate_shift(shift,group)
    return min(values)


def check_sector(survivors,group,tau,kind):
    if kind=='rainbow' or kind.startswith('same'):
        zero=(0,0)
        expected=set()
        for sign in (-1,1):
            signed=(sign,0)
            shift=negate_shift(tau,group) if sign==-1 else tau
            third=signed if kind=='rainbow' else (-sign,0)
            slots=[(signed,zero,0),(zero,signed,0),(third,third,shift)]
            expected.add(tuple(sorted(canonical(a,b,t,group) for a,b,t in slots)))
        assert survivors == expected, (group,tau,kind,survivors)
    elif kind in SUM_COEFFICIENTS:
        expected=set()
        zero=(0,0)
        for sign in (-1,1):
            shift=negate_shift(tau,group) if sign==-1 else tau
            a,b=SUM_COEFFICIENTS[kind]
            slots=[((sign,0),zero,0),(zero,(sign,0),0),((a*sign,b*sign),(-sign,0),shift)]
            expected.add(tuple(sorted(canonical(a,b,t,group) for a,b,t in slots)))
        assert survivors == expected, (group,tau,kind,survivors-expected,expected-survivors)
    else:
        assert survivors and all(a==(0,0) or b==(0,0) for triple in survivors for a,b,_ in triple), (
            group,tau,kind,survivors
        )


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--group',choices=tuple(SHIFT_COUNTS))
    core=('rainbow','repeat+','repeat-','same0','same1','same2')
    parser.add_argument('--kind',choices=sorted(set((*core,*SUM_COEFFICIENTS,*REPEAT_COEFFICIENTS))))
    parser.add_argument('--bound',type=int,default=7)
    parser.add_argument('--tau',type=int,action='append',help='test only this offset label, repeatable')
    parser.add_argument('--orbit-tau',action='store_true',help='use scalar-orbit representatives of the torsion menu')
    args=parser.parse_args()
    root=Path(__file__).absolute().parent
    with TemporaryDirectory(prefix='.pivot-',dir=root) as work:
        tmp=Path(work)
        executable=tmp/'sieve'
        run(['g++','-std=c++17','-O3',str(root/'pivot_sieve.cpp'),'-o',str(executable)],check=True)
        for kind in (core if args.kind is None else (args.kind,)):
            for group in ('flex','two') if args.group is None else (args.group,):
                count=SHIFT_COUNTS[group]
                orbit_targets={'mixed':(0,1,4,5),'six':(0,1,4,5,12,13,17,21)}
                targets=orbit_targets.get(group,range(count)) if args.orbit_tau else range(count)
                if args.tau is not None:
                    targets=sorted({tau for tau in args.tau if 0<=tau<count})
                for tau in targets:
                    if kind in ('repeat-','same0') and tau==0:
                        continue
                    result=screen(executable,tmp,group,tau,kind,args.bound)
                    check_sector(result,group,tau,kind)
