"""Small characteristic-zero necessary equations for the Part 4 fibres."""

import argparse
from itertools import combinations, combinations_with_replacement

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

from fibre_plane import PACKETS, Rational, t, z, dimension, triangular_points
from fibre_points import ROWS, read_boards, singular_basis


def opposite(v):
    return -v[0], -v[1]


def signed_characters(board):
    labels = sorted({max(row, opposite(row)) for row in board})
    M = Matrix([[sum(int(board[i] == row) - int(board[i] == opposite(row))
                     for i in packet) for row in labels] for packet in PACKETS])
    assert all(abs(n) <= 1 for n in smith_normal_form(M, domain=ZZ).diagonal())
    basis = Matrix.hstack(*M.nullspace())
    assert basis.cols == 2
    charts = []
    for i, j in combinations(range(len(labels)), 2):
        pivot = basis[[i, j], :]
        if pivot.det():
            transform = basis * pivot.inv()
            if all(a.is_Integer for a in transform):
                charts.append((sum(abs(a) for a in transform), i, j, transform))
    _, i, j, transform = min(charts, key=lambda a: a[:3])
    chars = dict(zip(labels, (tuple(map(int, row)) for row in transform.tolist())))
    chars.update({opposite(v): opposite(a) for v, a in list(chars.items())})
    return chars, (labels[i], labels[j])


def monomial(char):
    a, b = char
    return Rational(z**max(0, a)*t**max(0, b), z**max(0, -a)*t**max(0, -b))


def equations(board):
    chars, pivots = signed_characters(board)
    ws = {v: monomial(a) for v, a in chars.items()}
    ys = {v: (w+1)/(w-1) for v, w in ws.items()}
    polynomials = []
    for v in ws:
        double = v[0]*2, v[1]*2
        if double in ws:
            w = ws[v]
            polynomials.append((ws[double]*w*(2-w)**3-(2*w-1)**3).p)
    for u, v, w in combinations_with_replacement(sorted(ws), 3):
        if (u[0]+v[0]+w[0], u[1]+v[1]+w[1]) != (0, 0):
            continue
        a, b, c = ys[u], ys[v], ys[w]
        s2 = a*b+a*c+b*c
        s13 = a+b+c+a*b*c
        polynomials.append((s2*(s2+9)**2-27*s13**2).p)
    open_factors = [z, t]
    open_factors.extend((w-1).p for w in ws.values())
    polynomials = list({str(p): p for p in polynomials}.values())
    return polynomials, open_factors, pivots


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    parser.add_argument("row", nargs="*", type=int, default=ROWS)
    parser.add_argument("--singular")
    args = parser.parse_args()
    boards = read_boards(args.input)
    for i in args.row:
        eq, factors, pivots = equations(boards[i])
        status, data = dimension(eq, factors)
        print(i, pivots, [p.total_degree() for p in eq], status, flush=True)
        if status == "finite-or-empty":
            polys, factors = data
            polys.sort(key=lambda p: p.total_degree())
            if args.singular:
                basis = singular_basis(polys, factors, args.singular)
                assert basis == "1", (i, basis)
            else:
                points = triangular_points(polys, factors)
                assert not points, (i, points)
        else:
            assert status == "empty", (i, status)
        print("  empty", flush=True)


if __name__ == "__main__":
    main()
