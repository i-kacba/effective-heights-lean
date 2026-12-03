"""Run the norm-seven unit-pivot checks with C++ for the pair-product search."""

import argparse
from functools import lru_cache
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from pivot_boxes import image_boxes
from reference_sieve import PRIMES, REPEAT_COEFFICIENTS, SUM_COEFFICIENTS, samples, survives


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
    else:
        reference=False
    labels,boxes_and_ids=boxes(group,bound,reference)
    tests=[]
    for prime in PRIMES:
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
    for prime in (*PRIMES,1609,1663,1873,1993,2017):
        for test in samples(prime,group,tau,kind,remaining_labels):
            candidate_indices={triple for triple in candidate_indices if survives(triple,test)}
    survivors={tuple(remaining_labels[i] for i in triple) for triple in candidate_indices}
    print(kind,group,tau,len(boxes_and_ids),'boxes;',len(labels),'labels;',len(survivors),'surviving triples',flush=True)
    return survivors


def canonical(first,second,shift,group):
    from reference_sieve import rotate
    values=[]
    for _ in range(3):
        values.append((first,second,shift))
        first,second=rotate(first),rotate(second)
        if group=='two' and shift:
            shift=shift%3+1
    return min(values)


def check_sector(survivors,group,tau,kind):
    if kind=='rainbow' or kind.startswith('same'):
        zero=(0,0)
        expected=set()
        for sign in (-1,1):
            signed=(sign,0)
            shift=3-tau if group=='flex' and sign==-1 and tau else tau
            third=signed if kind=='rainbow' else (-sign,0)
            slots=[(signed,zero,0),(zero,signed,0),(third,third,shift)]
            expected.add(tuple(sorted(canonical(a,b,t,group) for a,b,t in slots)))
        assert survivors == expected, (group,tau,kind,survivors)
    elif kind in SUM_COEFFICIENTS:
        expected=set()
        zero=(0,0)
        for sign in (-1,1):
            shift=3-tau if group=='flex' and sign==-1 and tau else tau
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
    parser.add_argument('--group',choices=('flex','two'))
    core=('rainbow','repeat+','repeat-','same0','same1','same2')
    parser.add_argument('--kind',choices=sorted(set((*core,*SUM_COEFFICIENTS,*REPEAT_COEFFICIENTS))))
    parser.add_argument('--bound',type=int,default=7)
    parser.add_argument('--tau',type=int)
    args=parser.parse_args()
    root=Path(__file__).absolute().parent
    with TemporaryDirectory(prefix='.pivot-',dir=root) as work:
        tmp=Path(work)
        executable=tmp/'sieve'
        run(['g++','-std=c++17','-O3',str(root/'pivot_sieve.cpp'),'-o',str(executable)],check=True)
        for kind in (core if args.kind is None else (args.kind,)):
            for group,count in (('flex',3),('two',4)):
                if args.group is not None and group!=args.group:
                    continue
                for tau in range(count):
                    if (args.tau is not None and tau!=args.tau) or (kind in ('repeat-','same0') and tau==0):
                        continue
                    result=screen(executable,tmp,group,tau,kind,args.bound)
                    check_sector(result,group,tau,kind)
