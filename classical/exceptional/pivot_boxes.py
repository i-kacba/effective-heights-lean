"""Eisenstein coefficient boxes transported along unit packet pivots."""

from functools import lru_cache
from itertools import product
from reference_sieve import norm, rotate, swarm


def mul(left, right):
    a,b=left
    c,d=right
    return a*c-b*d,a*d+b*c-b*d


def sub(left, right):
    return left[0]-right[0],left[1]-right[1]


def add(left, right):
    return left[0]+right[0],left[1]+right[1]


def conjugate(z):
    a,b=z
    return a-b,-b


def canonical_column(column):
    units=((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1))
    return min(tuple(mul(value,unit) for value in column) for unit in units)


@lru_cache(maxsize=4)
def pivots(bound,rainbow):
    rows=[(a,b) for a,b,_ in swarm(bound,'flex')]
    # Undo the simultaneous cubic-phase reduction on each row.
    rows=sorted({item for a,b in rows for item in ((a,b),(rotate(a),rotate(b)),
                                               (rotate(rotate(a)),rotate(rotate(b))))})
    sols={}
    for first in rows:
        for second in rows:
            if norm(sub(mul(first[0],second[1]),mul(first[1],second[0]))) != 1:
                continue
            if rainbow:
                m,n=((1,0),(1,0)) if rainbow is True else rainbow
                if any(norm(add(mul(m,x),mul(n,y)))>bound for x,y in zip(first,second)):
                    continue
            key=tuple(sorted(canonical_column(col) for col in zip(first,second)))
            if key not in sols:
                sols[key]=(first,second)
    return rows,tuple(sols.values())


def image_boxes(bound,rainbow,group):
    _, boxes=pivots(bound,rainbow)
    small=swarm(bound,group)
    result=[]
    transforms={}
    for u,v in boxes:
        inverse=conjugate(sub(mul(u[0],v[1]),mul(u[1],v[0])))
        images=[]
        for x,y,shift in small:
            a=mul(sub(mul(x,v[1]),mul(y,v[0])),inverse)
            b=mul(sub(mul(u[0],y),mul(u[1],x)),inverse)
            key=(a,b,shift)
            if key not in transforms:
                s1=s2=shift
                # The two rotations of a nonzero T2 index are sigma(i)=i mod 3+1.
                if group=='two' and shift:
                    s2=shift%3+1
                    s1=s2%3+1
                transforms[key]=min(key,(rotate(a),rotate(b),s2),
                                    (rotate(rotate(a)),rotate(rotate(b)),s1))
            images.append(transforms[key])
        result.append(tuple(sorted(set(images))))
    return list(dict.fromkeys(result))

if __name__=='__main__':
    for rainbow in (False,True):
        rows,dirs=pivots(7,rainbow)
        images=image_boxes(7,rainbow,'two')
        labels=set().union(*map(set,images))
        print('rainbow',rainbow,'raw rows',len(rows),'unit pivots',len(dirs),'distinct boxes',len(images),'labels',len(labels))
