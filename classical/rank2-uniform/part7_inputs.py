#!/usr/bin/env python3
"""Rebuild the pinned family representatives and the small determinant sample."""

from itertools import combinations, product
from math import gcd, prod
from random import Random

PSET = (5,7,11,13,17,19,23,29,31,37,41,43,47)


def alternating(primes, k=2, L=101, N=1):
    # Programme B VII (14), matching the packet-to-additive indexing.
    M = 6*prod(p**(2*k) for p in primes)
    a = -(L//3)
    out = [(1,0)]
    for s,sign in enumerate((-1,0,-1,1,0,0,0),1):
        i,j = divmod(s,3)
        target = a+3*((i+j)%3)+(i-j)%3
        r = (sign+M*((target*pow(a,-1,L)-sign)*pow(M,-1,L)%L))%(M*L)
        d = 10**s
        out.append((r+N*M*L*d,N*M*L*d*d))
    return tuple(out+[(0,1)])


def cubic_compatible():
    N = 10**9*prod(PSET)
    D = 6*113*19
    R,S = 114*5**3,114*401**3
    first = (583,R-583,222,S-583,583-R-S,246,336,132,444)
    second = (1,-1,5,-1,1,-5,401,-401,0)
    powers = dict(zip((2,5,6,7,8),range(1,6)))
    return tuple((a+(D*N**powers[i] if i in powers else 0),b) for i,(a,b) in enumerate(zip(first,second)))


def fully_finite(N=32):
    log_numerators = ((30,31,32), (-16,-15,-14), (-4,-3,-2))
    second = ((0,1,4), (1,0,7), (4,7,0))
    diagonal = (4,7,28)
    power = 0
    labels = []
    for i,j in product(range(3),repeat=2):
        if i==j:
            labels.append((diagonal[i],0))
            continue
        power += 1
        m = log_numerators[(i+j)%3][(i-j)%3]
        a = m*pow(64,-1,113)%113
        a += 113*(2*(2-a)%3)
        labels.append((a+339*N**power,second[i][j]))
    return tuple(labels)


def flex_crt(N=32):
    """Same fully finite signature, with the first weighted corrections prescribed."""
    out = []
    for (a,b) in fully_finite(N):
        if not b:
            out.append((a,b))
            continue
        m = 339
        R = a%m
        for p in PSET:
            modulus = p**4
            r = -2*b**4*p*p*pow(3,-1,modulus)%modulus
            R += m*((r-R)*pow(m,-1,modulus)%modulus)
            m *= modulus
        out.append((R+m*((a-a%339)//339),b))
    return tuple(out)


def properties(board):
    assert len(set(board)|{(-a,-b) for a,b in board})==18
    minors = [abs(a*d-b*c) for (a,b),(c,d) in combinations(board,2)]
    assert gcd(*minors)==1
    add = {((i+j)%3,(i-j)%3):board[3*i+j] for i,j in product(range(3),repeat=2)}
    for (i,j),(k,l) in product(combinations(range(3),2),repeat=2):
        assert tuple(a+b for a,b in zip(add[i,k],add[j,l]))!=tuple(a+b for a,b in zip(add[i,l],add[j,k]))
    return max(minors)


def sample():
    rng = Random(771)
    targets = {10,15,18,21,24,27,30,33,36,40}
    sets = [[x for x in range(-5,6) if (x-e)%5==0] for e in (1,-1,0,-1,1,0,0,0,0)]
    found = {}
    for _ in range(50000):
        a = [rng.choice(xs) for xs in sets]
        b = [rng.randrange(-5,6) for _ in range(9)]
        board = tuple(zip(a,b))
        try:
            d = properties(board)
        except AssertionError:
            continue
        if d in targets:
            found.setdefault(d,board)
            if set(found)==targets:
                return found
    raise ValueError('incomplete sample')


if __name__=='__main__':
    boards = [('alt14-inert',alternating([p for p in PSET if p%3==2])),
              ('alt14-all',alternating(PSET)),('cubic-family',cubic_compatible()),
              ('finite-flex',fully_finite()),('flex-crt',flex_crt())]
    boards += [(f'sample-{d}',v) for d,v in sorted(sample().items())]
    for name,v in boards:
        properties(v)
        print(name,v)
