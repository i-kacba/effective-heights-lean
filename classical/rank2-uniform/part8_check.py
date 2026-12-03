#!/usr/bin/env python3
"""Large-prime replay on the selected small torsion-centre groups."""

from ast import literal_eval
from itertools import combinations, product
from math import gcd
from pathlib import Path

from part7_check import PACKETS, SIX, det, graph_cut, jacobian, jet, trace

P = 295*2**128+1


def trim(f):
    f = list(f)
    while f and not f[-1]:
        f.pop()
    return f


def mod(f,g):
    f = trim(x%P for x in f)
    while len(f)>=len(g):
        k = len(f)-len(g)
        c = f[-1]*pow(g[-1],-1,P)%P
        for j,x in enumerate(g):
            f[k+j] = (f[k+j]-c*x)%P
        f = trim(f)
    return f


def pgcd(a,b):
    a,b = trim(a),trim(b)
    while b:
        a,b = b,mod(a,b)
    return [x*pow(a[-1],-1,P)%P for x in a] if a else []


def pmul(a,b):
    if not a or not b:
        return []
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] = (out[i+j]+x*y)%P
    return out


def roots(g):
    if not g:
        return None
    if len(g)==1:
        return []
    n = P
    x = mod([0,1],g)
    y = [1]
    while n:
        if n%2:
            y = mod(pmul(x,y),g)
        x = mod(pmul(x,x),g)
        n //= 2
    y += [0]*max(0,2-len(y))
    y[1] = (y[1]-1)%P
    h = pgcd(g,y)
    return [] if len(h)==1 else h


def interpolate(values):
    out = [0]*len(values)
    for k,v in enumerate(values):
        basis = [1]
        for j in range(len(values)):
            if j!=k:
                basis = pmul(basis,[-j,1])
                v = v*pow(k-j,-1,P)%P
        out = [(x+v*y)%P for x,y in zip(out,basis)]
    return out


def slope_test(board,centres,geometric=False,allowed=()):
    X = [0,1,0,0,0,0]
    values = []
    for line in PACKETS:
        values.append([jet(board,centres,line,X,[0,r,0,0,0,0]) for r in range(6)])
    g,inf = [],True
    for packet in values:
        d = next((d for d in range(1,6) if any(v[d] for v in packet)),None)
        if d is None:
            continue
        poly = interpolate([v[d] for v in packet[:d+1]])
        if any(poly):
            inf &= not poly[d]
            g = pgcd(g,poly)
    if g:
        for r in allowed:
            if r is not None:
                # Remove the entire contribution at a known excluded slope.
                for _ in range(3):
                    h = pgcd(g,[-r,1])
                    if len(h)==1:
                        break
                    quotient = [0]*(len(g)-1)
                    for j in reversed(range(len(quotient))):
                        quotient[j] = (g[j+1]+(r*quotient[j+1] if j+1<len(quotient) else 0))%P
                    g = quotient
    inf &= None not in allowed
    if geometric:
        return inf, [] if len(g)==1 else g
    return inf, roots(g)


def depth_cut(board,mark):
    for j,line in enumerate(PACKETS):
        pole = [i for i in line if mark[i] is None]
        if len(pole)!=1:
            continue
        i, = pole
        a,b = [k for k in line if k!=i]
        if mark[a]!=(mark[b][0],-mark[b][1]):
            continue
        v = board[i][:2]
        w = tuple(board[a][k]+board[b][k] for k in range(2))
        if any(v) and not det(v,w) and (not any(w) or gcd(*w)%P):
            return 'translated',j
    return None


def flex_cut(board,mark,bad):
    groups = {}
    for j,line in enumerate(PACKETS):
        if not all(mark[i] is not None and not mark[i][0] for i in line):
            continue
        if bad:
            return 'fractional-flex',j
        m = next(i for i in line if sum(mark[i]==mark[k] for k in line)==1)
        x,y = board[m][:2]
        n = gcd(x,y)
        if x<0 or (x==0 and y<0):
            n = -n
        D = x//n,y//n
        a,b = [det(D,board[i]) for i in line if i!=m]
        if a*b%P:
            r = 2*mark[m][1]*(a*b)**3*pow(n,-3,P)%P
            groups.setdefault(D,[]).append((j,r))
    for D,rows in groups.items():
        for (i,u),(j,v) in combinations(rows,2):
            if u!=v:
                return 'flex-coefficient',i,j,D
        for j,line in enumerate(PACKETS):
            pair = [i for i in line if mark[i] is not None]
            if len(pair)==2 and not any(mark[i][0] for i in pair):
                w = tuple(sum(board[i][k] for i in pair) for k in range(2))
                if not det(D,w):
                    return 'flex-sum',rows[0][0],j,D
    return None


def cut(board,indices,mode,free):
    pts = [SIX[i] for i in indices]
    labels = set(tuple(v[:2]) for v in board)
    distinct_free = free and len(labels | {(-a,-b) for a,b in labels})==18
    rows = [jacobian(board,pts,line) for line in PACKETS]
    for (i,a),(j,b) in combinations(enumerate(rows),2):
        if det(a,b)%P:
            return 'linear',i,j
    if not any(indices):
        infinity, finite = slope_test(board,pts,geometric=True)
        if not infinity and finite==[]:
            return 'origin-gcd',
        if distinct_free:
            # The affine chart uses slope v/u.  The annihilator of (a,b)
            # has slope -a/b, with the point at infinity when b=0.
            tangents = {None if b==0 else (-a)*pow(b,-1,P)%P for a,b in labels
                        if all(sum((board[i][0]*b-board[i][1]*a)**3 for i in line)==0
                               for line in PACKETS)}
            infinity, finite = slope_test(board,pts,allowed=tangents)
            if tangents and not infinity and finite==[]:
                return 'origin-rational',
    infinity, finite = slope_test(board,pts)
    if not infinity and finite==[]:
        return 'first-slopes',
    w = depth_cut(board,pts) or flex_cut(board,pts,mode=='bad-flex')
    if w:
        return w
    if distinct_free and set(indices)<={0,2,3,4} and any(indices):
        return 'uniform-small',
    if any(any(row) for row in rows):
        mark = [None if q is None else tuple(x%P for x in q) for q in pts]
        return graph_cut(board,mark,P)
    return None


def replay(board,free):
    domains = [('good-square',range(6)),('good-nonsquare-two',(0,3)),('bad-two',(0,3))]
    if free:
        domains += [('bad-origin',(0,)),('bad-flex',(0,2,4))]
    out = []
    for mode,domain in domains:
        for u,v in product(domain,repeat=2):
            idx = [(a*u+b*v+(0 if free else 3*t))%6 for a,b,*tag in board
                   for t in (tag[0] if tag else 0,)]
            if any(trace([SIX[i] for i in idx],line,1) for line in PACKETS):
                continue
            out.append((mode,u,v,cut(board,idx,mode,free)))
    return out


if __name__=='__main__':
    assert 295<2**128 and pow(3,(P-1)//2,P)==P-1 and P%3==2
    for row in Path(__file__).with_name('part8_inputs.txt').read_text().splitlines():
        kind,i,raw = row.split(maxsplit=2)
        board = literal_eval(raw)
        free = not kind.startswith('C2')
        if kind!='free9':
            assert slope_test(board,[None]*9,geometric=True)==(False,[])
        print(kind,i,replay(board,free))
