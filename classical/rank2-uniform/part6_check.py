#!/usr/bin/env python3
"""Per-footprint Q_11 certificates using cyclic residue tables."""

from ast import literal_eval
from itertools import combinations, product
from math import gcd
from pathlib import Path


P = 11
PACKETS = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8))
SLOPES = ((1, 0), *((a, 1) for a in range(P)))
GOOD = {
    1: (None, (7, 5), (2, 8), (5, 7), (0, 10), (9, 9), (10, 0), (9, 2), (0, 1), (5, 4), (2, 3), (7, 6)),
    2: (None, (1, 5), (7, 2), (6, 3), (9, 7), (10, 1), (4, 0), (10, 10), (9, 4), (6, 8), (7, 9), (1, 6)),
}


def inputs():
    for line in Path(__file__).with_name('part6_inputs.txt').read_text().splitlines():
        kind, i, _, raw = line.split(maxsplit=3)
        board = literal_eval(raw)
        yield kind, int(i), [(*v, 0) if kind == 'free' else v for v in board]


def dot(u, v):
    return u[0]*v[0] + u[1]*v[1]


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def valid(r, b):
    for line in PACKETS:
        ys = [r[i][1] for i in line if r[i] is not None]
        if len(ys) == 1:
            return False
        if len(ys) == 2 and sum(ys) % P:
            return False
        if len(ys) == 3 and (sum(y*z for y, z in combinations(ys, 2)) + b) % P:
            return False
    return True


def jacobian(board, r, line):
    out = [0, 0]
    for i in line:
        if r[i] is None:
            continue
        (y, a), (z, b) = [(1, 0) if r[k] is None else (r[k][1], 1) for k in line if k != i]
        c = 3*r[i][0]**2*(y*b+z*a)
        out[0] += c*board[i][0]
        out[1] += c*board[i][1]
    return out


def slope_cut(board, r, flex):
    charts = []
    for line in PACKETS:
        finite = [j for j in line if r[j] is not None]
        if not finite:
            charts.append((3, list(line)))
        elif not flex:
            charts.append((1, finite))
        elif len(finite) == 2:
            charts.append((3, finite))
        else:
            m = next(j for j in line if sum(r[j] == r[k] for k in line) == 1)
            charts.append((1, [m]))
    failures = [next((n for n, (degree, active) in enumerate(charts, 1)
                      if sum(dot(board[i], slope)**degree for i in active) % P), 0)
                for slope in SLOPES]
    return ('slope-flex' if flex else 'slope-two-or-origin', failures) if all(failures) else None


def flex_triples(board, r):
    for j, line in enumerate(PACKETS, 1):
        if not all(r[i] is not None and r[i][0] == 0 for i in line):
            continue
        m = next(i for i in line if sum(r[i] == r[k] for k in line) == 1)
        a, b = [i for i in line if i != m]
        yield j, m, a, b


def deep_flex(board, r, ramified):
    groups = {}
    for j, m, a, b in flex_triples(board, r):
        if ramified:
            return 'fractional-flex', j
        x, y = board[m][:2]
        n = gcd(x, y)
        if x < 0 or (x == 0 and y < 0):
            n = -n
        if n % P == 0:
            continue
        direction = x//n, y//n
        c, d = det(direction, board[a]), det(direction, board[b])
        if c*d % P:
            groups.setdefault(direction, []).append((j, n, 2*r[m][1]*(c*d)**3 % P))
    for direction, equations in groups.items():
        for k, line in enumerate(PACKETS, 1):
            a = [i for i in line if r[i] is not None]
            if len(a) != 2 or any(r[i][0] for i in a):
                continue
            w = tuple(sum(board[i][l] for i in a) for l in range(2))
            if not det(direction, w) and gcd(*w) % (P*P):
                return 'flex-sum-depth', equations[0][0], k, direction, w
        if not any(all(((n*x)**3-c) % P == 0 for _, n, c in equations) for x in range(1, P)):
            return 'flex-coefficient', direction, equations
    return None


def translated(board, r, indices):
    for j, line in enumerate(PACKETS, 1):
        poles = [i for i in line if r[i] is None]
        if len(poles) != 1:
            continue
        i, = poles
        a, b = [k for k in line if k != i]
        if not r[a][0] or (indices[a]+indices[b]) % 12:
            continue
        v = board[i][:2]
        w = tuple(board[a][k]+board[b][k] for k in range(2))
        c, d = gcd(*v), gcd(*w)
        g = gcd(c, d)
        if c and d and not det(v, w) and (d//g) % (P*P):
            return 'translated-depth', j, i+1, v, w
    return None


def good_cut(board, r, uv, indices):
    witness = translated(board, r, indices)
    if witness:
        return witness
    rows = [jacobian(board, r, line) for line in PACKETS]
    if uv[0] == uv[1]:
        ds = [sorted((sum(board[i][:2]), board[i][2]) for i in line) for line in PACKETS]
        for i,j in combinations(range(6), 2):
            delta = (rows[i][1]-rows[j][1]) % P
            if ds[i] == ds[j] and delta:
                return 'diagonal', i+1, j+1, delta
    for line in PACKETS:
        active = [indices[i] for i in line if indices[i]]
        if active and (len(active) != 2 or sum(active) % 12):
            break
    else:
        for (i,u), (j,v) in combinations(enumerate(rows, 1), 2):
            if det(u, v) % P:
                return 'torsion-centre', i, j, det(u,v) % P
    return deep_flex(board, r, False)


def certificate(board, kind):
    modes = [('good-square', 1, range(12)), ('good-nonsquare', 2, range(12)),
             ('bad-two', 1, (0, 6))]
    if kind == 'free':
        modes += [('bad-origin', 1, (0,)), ('bad-flex', 1, (0, 4, 8))]
    cert = {}
    for mode, b, domain in modes:
        cert[mode] = []
        for u, v in product(domain, repeat=2):
            t = 0 if kind == 'free' else 6
            idx = [(a*u+c*v+k*t) % 12 for a, c, k in board]
            r = [GOOD[b][i] for i in idx]
            if not valid(r, b):
                continue
            if set(idx) <= {0, 6}:
                witness = slope_cut(board, r, False)
            elif b == 1 and set(idx) <= {0, 4, 8}:
                witness = deep_flex(board, r, mode == 'bad-flex') or slope_cut(board, r, True)
            else:
                witness = good_cut(board, r, (u, v, t), idx)
            assert witness is not None, (mode, b, u, v, r)
            cert[mode].append(((u, v, t), witness))
    return cert


if __name__ == '__main__':
    for kind, i, board in inputs():
        print(kind, i, certificate(board, kind))
