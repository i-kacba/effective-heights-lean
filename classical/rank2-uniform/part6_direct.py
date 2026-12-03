#!/usr/bin/env python3
"""Check every Part VI witness by direct point and trace arithmetic."""

from ast import literal_eval
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path


P = 11
LINES = [tuple(range(3*r, 3*r+3)) for r in range(3)]
LINES += list(zip(*LINES))
DIRS = [(1, 0)] + [(a, 1) for a in range(P)]


def plus(q, r):
    if q is None or r is None:
        return r if q is None else q
    x, y = q
    u, v = r
    if x == u:
        if (y + v) % P == 0:
            return None
        m = 3*x*x * pow(2*y, -1, P) % P
    else:
        m = (v-y) * pow(u-x, -1, P) % P
    a = (m*m-x-u) % P
    return a, (m*(x-a)-y) % P


def multiple(n, q):
    if q is not None and n < 0:
        q = q[0], (-q[1]) % P
    r = None
    for _ in range(abs(n)):
        r = plus(q,r)
    return r


def times(a, b):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(4)]


def evaluate(v, s):
    return v[0]*s[0] + v[1]*s[1]


def trace(mark, board, line, b, slope):
    ys, zs = [], []
    for i in line:
        k = evaluate(board[i], slope)
        if mark[i] is None:
            ys.append((1, 0, 0, 0))
            zs.append((0, 0, 0, -k**3))
        else:
            x,y = mark[i]
            ys.append((y,3*x*x*k,6*x*y*k*k,(4*y*y+6*x**3)*k**3))
            zs.append((1,0,0,0))
    terms = [times(times(ys[j-1], ys[j-2]), zs[j]) for j in range(3)]
    terms.append([b*x for x in times(times(zs[0],zs[1]),zs[2])])
    return tuple(map(sum, zip(*terms)))


def parallel(v, w):
    a = next(i for i,x in enumerate(v[:2]) if x)
    q = Fraction(w[a],v[a])
    assert tuple(q*x for x in v[:2]) == tuple(w[:2])
    return q


def unit_minor(mark, line, board, direction):
    finite = [i for i in line if mark[i] is not None and mark[i][0] == 0]
    assert len(finite) == 3
    m = next(i for i in finite if sum(mark[i] == mark[j] for j in finite) == 1)
    coeff = parallel(direction,board[m])
    assert coeff.denominator == 1 and coeff.numerator % P
    d = (-direction[1],direction[0])
    a,c = [evaluate(board[i],d) for i in finite if i != m]
    assert a*c % P
    return coeff.numerator, 2*mark[m][1]*(a*c)**3 % P


def validate(board, b, mode, u, v, mark, witness):
    name, *data = witness
    if name.startswith('slope-'):
        failures, = data
        assert len(failures) == len(DIRS)
        for s,j in zip(DIRS,failures):
            assert 1 <= j <= 6
            line = LINES[j-1]
            _, a, _, c = trace(mark,board,line,b,s)
            finite = [mark[i] for i in line if mark[i] is not None]
            if name == 'slope-two-or-origin' and finite:
                assert len(finite) == 2 and not any(q[1] for q in finite)
                assert a % P
            else:
                assert not any(q[0] for q in finite) and c % P
    elif name == 'fractional-flex':
        j, = data
        assert mode == 'bad-flex' and all(mark[i] and not mark[i][0] for i in LINES[j-1])
    elif name == 'flex-coefficient':
        direction, rows = data
        assert gcd(*direction) == 1
        need = set()
        for j,a,c in rows:
            assert unit_minor(mark,LINES[j-1],board,direction) == (a,c)
            need.add(pow(c,7,P)*pow(a,-1,P) % P)
        assert len(need) >= 2
    elif name == 'flex-sum-depth':
        j,k,direction,w = data
        assert gcd(*direction) == 1
        unit_minor(mark,LINES[j-1],board,direction)
        pair = [i for i in LINES[k-1] if mark[i] is not None]
        assert len(pair) == 2 and not any(mark[i][0] for i in pair)
        assert plus(*(mark[i] for i in pair)) is None
        assert w == tuple(sum(board[i][l] for i in pair) for l in range(2))
        ratio = parallel(direction,w)
        assert ratio.denominator == 1 and ratio.numerator % P**2
    elif name == 'translated-depth':
        j,i,pole,outer = data
        a,c = [k for k in LINES[j-1] if k != i-1]
        assert mark[i-1] is None and mark[a][0] and plus(mark[a],mark[c]) is None
        assert pole == board[i-1][:2] and outer == tuple(x+y for x,y in zip(board[a][:2],board[c][:2]))
        ratio = parallel(pole,outer)
        assert ratio.numerator % P**2
    elif name == 'diagonal':
        i,j,value = data
        assert u == v
        a,c = LINES[i-1], LINES[j-1]
        same = lambda line: sorted((x+y,t) for x,y,t in (board[k] for k in line))
        assert same(a) == same(c)
        assert (trace(mark,board,a,b,(0,1))[1]-trace(mark,board,c,b,(0,1))[1]) % P == value != 0
    elif name == 'torsion-centre':
        i,j,value = data
        for line in LINES:
            pair = [mark[k] for k in line if mark[k] is not None]
            assert not pair or (len(pair) == 2 and plus(*pair) is None)
        a,c,e,f = [trace(mark,board,LINES[k-1],b,s)[1] for k,s in
                   product((i,j),((1,0),(0,1)))]
        assert (a*f-c*e) % P == value != 0
    else:
        raise ValueError(witness)


def check(kind, board, cert):
    modes = [('good-square',1),('good-nonsquare',2),('bad-two',1)]
    if kind == 'free':
        modes += [('bad-origin',1),('bad-flex',1)]
    assert set(cert) == {m for m,_ in modes}
    for mode,b in modes:
        field = [None] + [(x,y) for x,y in product(range(P),repeat=2) if (x**3+b-y*y) % P == 0]
        cycle = [multiple(j,(7,5) if b == 1 else (1,5)) for j in range(12)]
        assert len(set(cycle)) == 12 and set(cycle) == set(field)
        witnesses = {tuple(cycle[j] for j in triple): w for triple,w in cert[mode]}
        assert len(witnesses) == len(cert[mode])
        domain = [q for q in field if mode.startswith('good') or q is None
                  or (mode == 'bad-two' and q[1] == 0) or (mode == 'bad-flex' and q[0] == 0)]
        tag = [None] if kind == 'free' else [q for q in field if q and plus(q,q) is None]
        for u,v,t in product(domain,domain,tag):
            mark = [plus(plus(multiple(a,u),multiple(c,v)), t if j else None) for a,c,j in board]
            if any(trace(mark,board,line,b,(0,0))[0] % P for line in LINES):
                continue
            witness = witnesses.pop((u,v,t))
            validate(board,b,mode,u,v,mark,witness)
        assert not witnesses


if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    source = here.parent/'coupled-packets'
    ledgers = {'free': (source/'part6_delta8_q5.txt').read_text().splitlines(),
               'C2': (source/'part6_delta5_C2_q5.txt').read_text().splitlines()}
    expected = {f'{kind} {row}' for kind,lines in ledgers.items() for row in lines if ' SURVIVOR ' in row}
    selected = (here/'part6_inputs.txt').read_text().splitlines()
    assert len(selected) == 66 and set(selected) == expected
    certificates = {}
    for row in (here/'part6_certificates.txt').read_text().splitlines():
        kind,i,data = row.split(maxsplit=2)
        assert (kind,i) not in certificates
        certificates[kind,i] = literal_eval(data)
    for line in selected:
        kind,i,_,data = line.split(maxsplit=3)
        board = literal_eval(data)
        if kind == 'free':
            board = [(*v,0) for v in board]
        check(kind,board,certificates.pop((kind,i)))
    assert not certificates
    print('66 exclusions at 11, every residue footprint and witness checked directly.')
