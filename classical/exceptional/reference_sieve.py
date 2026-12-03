"""Bounded Eisenstein readings on two smooth reference packet models.

Every failed product has a characteristic-zero witness by smooth Hensel
lifting on the specified irreducible reference curve. Surviving products
are necessary candidates, not asserted identities.
"""

import argparse
from collections import defaultdict
from itertools import product
from math import isqrt
import random

from unimodular_packets import add, neg, cayley


SUM_COEFFICIENTS={
    'double-':(-2,0), 'double+0':(2,0), 'double+1':(2,0), 'double+2':(2,0),
    'ramified+':(1,-1), 'ramified-':(-1,1),
}
REPEAT_COEFFICIENTS={
    'repeat+':(1,0), 'repeat-':(-1,0), 'repeat2+':(2,0), 'repeat2-':(-2,0),
    'repeatpi+':(1,-1), 'repeatpi-':(-1,1),
}


def norm(alpha):
    a,b=alpha
    return a*a-a*b+b*b


def rotate(alpha):
    a,b=alpha
    return -b,a-b


SHIFT_COUNTS={'flex':3,'two':4,'mixed':12,'six':36}


def rotate_shift(shift,group):
    if group=='flex':
        return shift
    primary,two=divmod(shift,4)
    nonflex,flex=divmod(primary,3)
    return 4*(3*nonflex+(flex+nonflex)%3)+(two%3+1 if two else 0)


def negate_shift(shift,group):
    if group=='flex':
        return -shift%3
    primary,two=divmod(shift,4)
    nonflex,flex=divmod(primary,3)
    return 4*(3*(-nonflex%3)+(-flex%3))+two


def swarm(bound, group):
    cap = int((4*bound/3)**.5) + 1
    scalars = [(a,b) for a,b in product(range(-cap,cap+1),repeat=2) if norm((a,b)) <= bound]
    result=[]
    for first,second,shift in product(scalars,scalars,range(SHIFT_COUNTS[group])):
        if first == second == (0,0):
            continue
        label = first,second,shift
        for _ in range(2):
            first,second=rotate(first),rotate(second)
            shift=rotate_shift(shift,group)
            if (first,second,shift) < label:
                break
        else:
            if (first,second,shift) >= label:
                result.append(label)
    return result


def finite_data(prime,group):
    assert prime > 3 and prime % 6 == 1 and all(prime % d for d in range(2, 1 + isqrt(prime)))
    squares=defaultdict(list)
    for y in range(prime):
        squares[y*y%prime].append(y)
    points=[(x,y) for x in range(prime) for y in squares[(x**3+16)%prime] if x]
    omega=next(x for x in range(prime) if (x*x+x+1)%prime == 0)
    flex=[None,(0,4),(0,prime-4)]
    if group=='flex':
        torsion=flex
    else:
        xi=next((x for x in range(prime) if (x**3+16)%prime==0),None)
        if xi is None:
            return None
        two=[None,(xi,0),(xi*omega%prime,0),(xi*omega**2%prime,0)]
        if group=='six':
            if prime%9!=1:
                return None
            nonflex=(-4%prime,4*(1+2*omega)%prime)
            torsion=[add(add(multiply(nonflex,i,prime),f,prime),t,prime)
                     for i,f,t in product(range(3),flex,two)]
            assert len(set(torsion))==36
        else:
            torsion=two if group=='two' else [add(f,t,prime) for f,t in product(flex,two)]
    for label,point in enumerate(torsion):
        rotated=None if point is None else (omega*point[0]%prime,point[1])
        assert torsion[rotate_shift(label,group)]==rotated
        assert torsion[negate_shift(label,group)]==neg(point,prime)
    return points,omega,torsion


def multiply(point,n,prime):
    if n < 0:
        point,n=neg(point,prime),-n
    value=None
    while n:
        if n%2:
            value=add(value,point,prime)
        n//=2
        if n:
            point=add(point,point,prime)
    return value


def cm_value(point,scalar,omega,prime):
    a,b=scalar
    phase=(point[0]*omega%prime,point[1])
    return add(multiply(point,a,prime),multiply(phase,b,prime),prime)


def readings(prime,bases,omega,torsion,labels):
    tables=[]
    for j in range(2):
        point=bases[j]
        phase=(point[0]*omega%prime,point[1])
        tables.append({(a,b):add(multiply(point,a,prime),multiply(phase,b,prime),prime)
                       for a,b in {label[j] for label in labels}})
    values=[]
    for first,second,shift in labels:
        point=add(add(tables[0][first],tables[1][second],prime),torsion[shift],prime)
        if point is None:
            value=1
        elif point[0]==0:
            value=0 if point[1]==prime-4 else -1  # -1 denotes a pole, not a residue
        else:
            value=cayley(point,prime)
        values.append(value)
    return values


def chord_value(first,second,prime):
    x,y=first
    u,v=second
    if u==x:
        return None
    return (u*y-x*v)*pow(u-x,-1,prime)%prime


def shifted_line_ratio(point,tau,prime):
    x,y=point

    def line(through):
        partner=add(tau,neg(through,prime),prime)
        slope=(partner[1]-through[1])*pow(partner[0],-1,prime)
        return (y-through[1]-slope*x)%prime

    divisor=line((0,prime-4))
    return line((0,4))*pow(divisor,-1,prime)%prime if divisor else None


def all_same_base(point,tau,group,tau_id,prime):
    if tau is None:
        return 1
    if group=='six':
        nonflex_id,mixed_id=divmod(tau_id,12)
        if not nonflex_id:
            return all_same_base(point,tau,'mixed',mixed_id,prime)
        omega=next(x for x in range(prime) if (x*x+x+1)%prime==0)
        zeta=next(x for x in range(1,prime) if x**3%prime==omega)
        nonflex=multiply((-4%prime,4*(1+2*omega)%prime),nonflex_id,prime)
        shifted=add(point,neg(nonflex,prime),prime)
        if cayley(shifted,prime) is None:
            return None
        first=all_same_base(shifted,add(tau,neg(nonflex,prime),prime),'mixed',mixed_id,prime)
        second=shifted_line_ratio(point,nonflex,prime)
        return -pow(zeta,3-nonflex_id,prime)*first*second%prime if first is not None and second is not None else None
    if group=='mixed':
        flex_id,two_id=divmod(tau_id,4)
        two=multiply(tau,3,prime)
        flex=add(tau,neg(two,prime),prime)
        shifted=add(point,neg(two,prime),prime)
        if flex is not None and cayley(shifted,prime) is None:
            return None
        first=all_same_base(shifted,flex,'flex',flex_id,prime)
        second=all_same_base(point,two,'two',two_id,prime)
        return first*second%prime if first is not None and second is not None else None
    x,y=point
    r=cayley(point,prime)
    if group=='flex':
        if tau_id==1:
            return x*(r-1)*pow(4*r,-1,prime)%prime
        return x*x*(1-r)*pow(16*r,-1,prime)%prime
    ratio=shifted_line_ratio(point,tau,prime)
    return -ratio%prime if ratio is not None else None


def double_base(point,tau,group,tau_id,prime):
    x,y=point
    if not y:
        return None
    intercept=(y-3*x**3*pow(2*y,-1,prime))%prime
    if intercept in (4,prime-4):
        return None
    base=(intercept+4)*pow((intercept-4)*cayley(point,prime),-1,prime)%prime
    if tau is not None:
        doubled=add(point,point,prime)
        if cayley(doubled,prime) is None:
            return None
        inverse_id=negate_shift(tau_id,group)
        ratio=all_same_base(doubled,neg(tau,prime),group,inverse_id,prime)
        if not ratio:
            return None
        base=base*pow(ratio,-1,prime)%prime
    return base


def reference_points(prime,group,tau_id,kind,data):
    points,omega,torsion=data
    tau=torsion[tau_id]
    rng=random.Random(222+prime+tau_id)
    by_r=defaultdict(list)
    for point in points:
        by_r[cayley(point,prime)].append(point)
    for _ in range(80*prime):
        first=rng.choice(points)
        if kind == 'rainbow' or kind.startswith('same'):
            second=rng.choice(points)
            total=add(first,second,prime)
            sign=1 if kind=='rainbow' else -1
            third=add(total if sign==1 else neg(total,prime),tau,prime)
            r=cayley(third,prime)
            if r is None or cayley(first,prime)*cayley(second,prime)*r%prime != 1:
                continue
            if (first[0]+sign*third[0])%prime == (second[0]+sign*third[0])%prime == 0:
                continue
            if sign==-1:
                intercept=chord_value(first,second,prime)
                base=all_same_base(third,tau,group,tau_id,prime)
                if intercept is None or base is None or base==0:
                    continue
                phase=pow(omega,int(kind[-1]),prime)
                if (intercept+4-phase*base*(intercept-4))%prime:
                    continue
        elif kind in SUM_COEFFICIENTS:
            second=rng.choice(points)
            scalar=SUM_COEFFICIENTS[kind]
            third=add(add(cm_value(first,scalar,omega,prime),neg(second,prime),prime),tau,prime)
            r=cayley(third,prime)
            if r is None or cayley(first,prime)*cayley(second,prime)*r%prime != 1:
                continue
            if (third[0]+(scalar[0]+scalar[1]*omega)*first[0])%prime == (third[0]-second[0])%prime == 0:
                continue
            if kind.startswith('double+'):
                intercept=chord_value(second,third,prime)
                base=double_base(first,tau,group,tau_id,prime)
                if intercept is None or not base:
                    continue
                phase=pow(omega,int(kind[-1]),prime)
                if (intercept+4-phase*base*(intercept-4))%prime:
                    continue
        else:
            companion=add(cm_value(first,REPEAT_COEFFICIENTS[kind],omega,prime),tau,prime)
            r=cayley(companion,prime)
            if r is None:
                continue
            candidates=by_r[pow(cayley(first,prime)*r,-1,prime)]
            if not candidates:
                continue
            second=rng.choice(candidates)
            third=companion
        yield first,second,third


def samples(prime,group,tau_id,kind,labels):
    data=finite_data(prime,group)
    if data is None:
        return
    _,omega,torsion=data
    for count,(first,second,_) in enumerate(reference_points(prime,group,tau_id,kind,data),1):
        values=readings(prime,(first,second),omega,torsion,labels)
        yield prime,values
        if count==2:
            return


def survives(triple,test):
    prime,values=test
    a,b,c=(values[i] for i in triple)
    if min(a,b,c)<=0:
        return 0 in (a,b,c) and -1 in (a,b,c)
    return a*b*c%prime==1


def candidates(tests):
    prime,values=tests[0]
    safe=[i for i,v in enumerate(values) if v>0]
    by_value=defaultdict(list)
    for i in safe:
        by_value[values[i]].append(i)
    inverse=[0]+[pow(i,-1,prime) for i in range(1,prime)]
    tail=tests[1:]
    for i in safe:
        for j in safe:
            if j<i:
                continue
            for k in by_value[inverse[values[i]*values[j]%prime]]:
                if k>=j and all(survives((i,j,k),test) for test in tail):
                    yield i,j,k
    for i,a in enumerate(values):
        if a!=0:
            continue
        for j,b in enumerate(values):
            if b!=-1:
                continue
            for k in range(len(values)):
                triple=tuple(sorted((i,j,k)))
                if all(survives(triple,test) for test in tail):
                    yield triple


PRIMES=(601, 643, 691, 727, 733, 739, 811, 919, 997, 1093, 1471)
SIX_PRIMES=tuple(p for p in range(613,6000,18)
                 if all(p%d for d in range(2,1+isqrt(p))) and pow(2,(p-1)//3,p)==1)[:12]


def screen(bound,group,tau_id,kind):
    labels=swarm(bound,group)
    tests=[]
    for prime in PRIMES:
        tests.extend(samples(prime,group,tau_id,kind,labels))
    assert len(tests)>=3
    tests.sort(key=lambda t:sum(v<=0 for v in t[1]))
    survivors=set(candidates(tests))
    print(bound,kind,group,tau_id,'labels',len(labels),'smooth samples',len(tests),'survivors',len(survivors),flush=True)
    for triple in sorted(survivors):
        print('  ',tuple(labels[i] for i in triple),flush=True)
    return {tuple(labels[i] for i in triple) for triple in survivors}


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bound',type=int)
    parser.add_argument('--group',choices=('flex','two'),default='flex')
    parser.add_argument('--tau',type=int,default=0)
    parser.add_argument('--kind',choices=('rainbow','repeat+','repeat-'),default='rainbow')
    args=parser.parse_args()
    screen(args.bound,args.group,args.tau,args.kind)
