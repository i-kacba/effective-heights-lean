#!/usr/bin/env python3
"""Check the weighted examples and the two all-prime CRT footprints."""

from ast import literal_eval
from fractions import Fraction
from pathlib import Path
from itertools import product


PRIMES = tuple(p for p in range(5,50) if all(p%d for d in range(2,p)))
PACKETS = [tuple(range(3*r,3*r+3)) for r in range(3)]
PACKETS += list(zip(*PACKETS))


def valuation(n,p):
    assert n
    s = 0
    while not n%p:
        n //= p
        s += 1
    return s


def anchor(v):
    assert v[0]==(1,0) and v[8]==(0,1)
    for s,k in enumerate((1,-1,0,-1,1,0,0,0)):
        x,y = v[s]
        assert x%6==k%6 and y%6==0
    m = 5**4
    assert all(v[i][0]%m==v[i][1]%m==0 for i in (2,5,6,7))
    for i,j in ((0,1),(3,4),(0,3),(1,4)):
        pair = v[i][0]+v[j][0]
        if pair and valuation(pair,5)==4:
            assert (v[i][1]+v[j][1])%m==0
            return i,j
    raise ValueError('missing anchored depth witness')


def cubic(v,residual):
    assert all(u is not None and w is None for mode,B,u,w,witness in residual if witness is None)
    assert v[0][1]+v[3][1]==0 and (v[0][0]+v[3][0])%5
    assert all(v[i][1]%5 for i in (0,3,6))
    assert tuple(v[i][1] for i in (6,7,8))==(401,-401,0)
    assert (v[6][0]+v[7][0])%5


def flex(v,p,footprints):
    B = next(b for b in range(1,p) if any(b*u**6%p==16%p for u in range(1,p)))
    q = next(u for u in range(1,p) if B*u**6%p==16%p)
    K = 4*pow(q,-3,p)%p
    assert {a[:4] for a in footprints if a[-1] is None} == {
        ('good',B,(0,K),None),('good',B,(0,-K%p),None)}
    x,z = 2*p*p,p
    for line in PACKETS:
        (n,t), = [v[i] for i in line if v[i][1]==0]
        (a,b),(c,d) = [v[i] for i in line if v[i][1]]
        assert not t and n==b*d and n%3==1 and a%3==c%3==2
        s1,s2 = a*x+b*z,c*x+d*z
        g = lambda u: u-Fraction(4,3)*u**4
        psi = lambda u: -g(-u)
        diff = (g(n*x)-2*psi(s1)*psi(s2))/Fraction(n*z*z)
        assert diff.denominator%p and diff.numerator%p**4==0


if __name__=='__main__':
    here = Path(__file__).resolve().parent
    boards = {n:literal_eval(s) for n,s in (row.split(maxsplit=1) for row in
              (here/'part7_inputs.txt').read_text().splitlines())}
    cert = {(n,int(p)):literal_eval(r) for n,p,r in (row.split(maxsplit=2) for row in
            (here/'part7_certificates.txt').read_text().splitlines())}
    for name in ('alt14-inert','alt14-all'):
        print(name, 'p=5 active pair', anchor(boards[name]))
    cubic(boards['cubic-family'],cert['cubic-family',5])
    print('cubic-family p=5 all remaining footprints satisfy the weighted cut')
    for p in PRIMES:
        flex(boards['flex-crt'],p,cert['flex-crt',p])
    print('CRT label: two flex footprints at each of 13 primes; weighted terms checked')
