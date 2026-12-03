"""Exhaust all reduced t=u/v with |u|, v <= H by the {2,3} descent."""
from bisect import bisect_right
from fractions import Fraction
from math import gcd
from sys import argv


def iroot(n):
    if n < 2:
        return n
    x = 1 << ((n.bit_length()+2)//3)
    while True:
        y = (2*x+n//(x*x))//3
        if y >= x:
            return x
        x = y


def form(u,w):
    v = w-u
    return u*w*(u**4-u**3*v+u*u*v*v+3*v**4)


def run(height):
    ps = (7,13,19,31,37,43)
    tables = []
    for p in ps:
        cubes = {x**3%p for x in range(p)}
        tables.append([[form(i,j)%p in cubes for j in range(p)] for i in range(p)])
    masks = [(p,tab) for p,tab in zip(ps,tables)]
    hits = {(-1,1,0),(0,1,0)}
    for a in (1,9):
        for b in (1,2,4,9,18,36):
            if gcd(a,b)>1:
                continue
            bound = iroot(2*height//b)
            ws = [b*y**3 for y in range(-bound,bound+1) if y]
            nx = iroot(height//a)
            for x in range(-nx,nx+1):
                u = a*x**3
                if not u:
                    continue
                rows = [(p,tab[u%p]) for p,tab in masks]
                for w in ws[bisect_right(ws,u):bisect_right(ws,u+height)]:
                    if any(not row[w%p] for p,row in rows) or gcd(w,u)!=1:
                        continue
                    val = form(u,w)
                    z = iroot(abs(val))
                    if z**3 == abs(val):
                        hits.add((u,w-u,z if val>=0 else -z))
    print("height",height,"affine (t,h)",sorted((Fraction(u,v),Fraction(z,v*v)) for u,v,z in hits))


if __name__ == "__main__":
    run(int(argv[1]) if len(argv)>1 else 10**9)
