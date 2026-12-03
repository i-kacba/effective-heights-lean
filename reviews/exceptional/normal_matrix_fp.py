"""Referee check B: the normal matrix, the rank identity and the root-ratio formula.

At random points of V over F_p built from the ROOT-GRID parametrisation
(cells M_ij = P_i - Q_j, cube roots c_ij, sixth root w of Delta; marks
x = 4u/w^2, y = 4l/w^3), with tangent vectors written in the invariant
coordinate omega = dx/(2y):
  (a) the six transversal rows times diag(1/x) annihilate the tangent space
      (the normal matrix of V on the chart is incidence * diag(1/x));
  (b) rank [J; C diag(x)] = 5 + rank d(q_C|V) for random CM quotient matrices C;
  (c) the root-ratio identity (c_i/c_j)^2 = prod_k (x_k/4)^{a_k},
      a = (B + I)(e_i - e_j), B the arms matrix, holds exactly;
  (d) one symbolic minor of [J; C diag(x)] is multi-affine in x_1..x_9.
"""

import random
from itertools import combinations

from common import (CELLS, TRANSVERSALS, P, cells_of, cube_root, is_cube, is_square,
                    primitive_cube_root_of_unity, rank_mod, sqrt_mod)

p = P


def random_grid(rng):
    zeta = primitive_cube_root_of_unity()
    while True:
        Pv = [rng.randrange(p) for _ in range(3)]
        Qv = [rng.randrange(p) for _ in range(3)]
        if not all(is_cube((a - b) % p) for a in Pv for b in Qv):
            continue
        J = sum(Pv) - sum(Qv)
        e2 = (Pv[0]*Pv[1] + Pv[0]*Pv[2] + Pv[1]*Pv[2]) - (Qv[0]*Qv[1] + Qv[0]*Qv[2] + Qv[1]*Qv[2])
        e3 = Pv[0]*Pv[1]*Pv[2] - Qv[0]*Qv[1]*Qv[2]
        Delta = (e2*e2 - 4*J*e3) % p
        if not is_square(Delta):
            continue
        sq = sqrt_mod(Delta)
        if not is_cube(sq):
            continue
        return Pv, Qv, zeta


def point_and_tangent(rng):
    """Values, roots, marks and tangent forms (9 x 6) at a random point."""
    Pv, Qv, zeta = random_grid(rng)
    inv = lambda a: pow(a % p, p - 2, p)
    M = {(i, j): (Pv[i] - Qv[j]) % p for i, j in CELLS}
    c = {cell: cube_root(M[cell]) * pow(zeta, rng.randrange(3), p) % p for cell in CELLS}
    J = sum(Pv) - sum(Qv)
    e2 = (Pv[0]*Pv[1] + Pv[0]*Pv[2] + Pv[1]*Pv[2]) - (Qv[0]*Qv[1] + Qv[0]*Qv[2] + Qv[1]*Qv[2])
    e3 = Pv[0]*Pv[1]*Pv[2] - Qv[0]*Qv[1]*Qv[2]
    Delta = (e2*e2 - 4*J*e3) % p
    w3 = sqrt_mod(Delta)
    w = cube_root(w3) * pow(zeta, rng.randrange(3), p) % p
    # gradients with respect to (P0,P1,P2,Q0,Q1,Q2)
    def gM(i, j):
        g = [0]*6
        g[i] += 1
        g[3 + j] -= 1
        return g
    gJ = [1, 1, 1, -1, -1, -1]
    gP2 = [(Pv[1] + Pv[2]), (Pv[0] + Pv[2]), (Pv[0] + Pv[1])]
    gQ2 = [(Qv[1] + Qv[2]), (Qv[0] + Qv[2]), (Qv[0] + Qv[1])]
    ge2 = gP2 + [-a for a in gQ2]
    ge3 = [Pv[1]*Pv[2], Pv[0]*Pv[2], Pv[0]*Pv[1], -Qv[1]*Qv[2], -Qv[0]*Qv[2], -Qv[0]*Qv[1]]
    gDelta = [(2*e2*ge2[k] - 4*(gJ[k]*e3 + J*ge3[k])) % p for k in range(6)]
    gw = [w * gDelta[k] * inv(6 * Delta) % p for k in range(6)]
    gc = {cell: [c[cell] * a * inv(3 * M[cell]) % p for a in gM(*cell)] for cell in CELLS}
    marks, tangent = {}, []
    for (i, j) in CELLS:
        rows = [l for l in range(3) if l != j]
        cols = [k for k in range(3) if k != i]
        arms = [(i, rows[0]), (i, rows[1]), (cols[0], j), (cols[1], j)]
        u = 1
        for a in arms:
            u = u * c[a] % p
        gu = [sum(u * inv(c[a]) * gc[a][k] for a in arms) % p for k in range(6)]
        b = M[i, rows[0]] * M[i, rows[1]] % p
        e = M[cols[0], j] * M[cols[1], j] % p
        ell = (b + e - J * M[i, j]) % p
        gb = [(M[i, rows[0]] * gM(i, rows[1])[k] + M[i, rows[1]] * gM(i, rows[0])[k]) % p for k in range(6)]
        ge = [(M[cols[0], j] * gM(cols[1], j)[k] + M[cols[1], j] * gM(cols[0], j)[k]) % p for k in range(6)]
        gell = [(gb[k] + ge[k] - gJ[k] * M[i, j] - J * gM(i, j)[k]) % p for k in range(6)]
        x = 4 * u * inv(w * w) % p
        y = 4 * ell * inv(pow(w, 3, p)) % p
        assert (y * y - x ** 3 - 16) % p == 0
        gx = [4 * (gu[k] * w * w - u * 2 * w * gw[k]) * inv(pow(w, 4, p)) % p for k in range(6)]
        tangent.append([gx[k] * inv(2 * y) % p for k in range(6)])     # omega = dx/(2y)
        marks[i, j] = (x, y)
    return c, w, marks, tangent, zeta


def check_normal(marks, tangent):
    inv = lambda a: pow(a % p, p - 2, p)
    for t in TRANSVERSALS:
        for k in range(6):
            assert sum(tangent[CELLS.index(cell)][k] * inv(marks[cell][0]) for cell in cells_of(t)) % p == 0


def check_rank_identity(marks, tangent, zeta, rng, trials=60):
    rows5 = [[1 if cell in cells_of(t) else 0 for cell in CELLS] for t in TRANSVERSALS[:5]]
    assert rank_mod(rows5) == 5
    xs = [marks[cell][0] for cell in CELLS]
    for _ in range(trials):
        q = rng.randint(1, 9)
        C = [[(rng.randint(-2, 2) + rng.randint(-2, 2) * zeta) % p if rng.random() < 0.6 else 0
              for _ in range(9)] for _ in range(q)]
        big = rows5 + [[C[r][e] * xs[e] % p for e in range(9)] for r in range(q)]
        CJ = [[sum(C[r][e] * tangent[e][k] for e in range(9)) % p for k in range(6)] for r in range(q)]
        assert rank_mod(big) == 5 + rank_mod(CJ)
    return trials


def check_root_ratio(c, marks):
    inv = lambda a: pow(a % p, p - 2, p)
    B = [[int((i == k) != (j == l)) for (k, l) in CELLS] for (i, j) in CELLS]
    BI = [[B[a][b] + (a == b) for b in range(9)] for a in range(9)]
    for i, j in combinations(range(9), 2):
        a = [BI[k][i] - BI[k][j] for k in range(9)]
        assert sum(a) == 0 and set(a) <= {-1, 0, 1}
        rhs = 1
        for k in range(9):
            xk4 = marks[CELLS[k]][0] * inv(4) % p
            rhs = rhs * pow(xk4, a[k] % (p - 1), p) % p
        lhs = pow(c[CELLS[i]] * inv(c[CELLS[j]]) % p, 2, p)
        assert lhs == rhs
    return True


def check_multiaffine():
    from sympy import Matrix, Poly, symbols
    xs = symbols('x1:10')
    rng = random.Random(3)
    rows5 = [[1 if cell in cells_of(t) else 0 for cell in CELLS] for t in TRANSVERSALS[:5]]
    C = [[rng.randint(-2, 2) for _ in range(9)] for _ in range(4)]
    big = Matrix(rows5 + [[C[r][e] * xs[e] for e in range(9)] for r in range(4)])
    minor = big[:, :9].det()          # 9 x 9 minor: 5 incidence rows + 4 quotient rows
    P_ = Poly(minor, *xs)
    assert all(max(m) <= 1 for m in P_.monoms())
    return P_.total_degree()


if __name__ == '__main__':
    rng = random.Random(20261203)
    total = 0
    for _ in range(3):
        c, w, marks, tangent, zeta = point_and_tangent(rng)
        assert rank_mod(tangent) == 4
        check_normal(marks, tangent)
        total += check_rank_identity(marks, tangent, zeta, rng)
        check_root_ratio(c, marks)
    print('three random F_p points of V (root-grid parametrisation):')
    print('  incidence rows * diag(1/x) annihilate the 4-dimensional tangent space')
    print(f'  rank [J; C diag(x)] = 5 + rank d(q_C|V) for {total} random CM quotient matrices')
    print('  (c_i/c_j)^2 = prod_k (x_k/4)^{a_k} with a = (B+I)(e_i - e_j) for all 36 pairs')
    deg = check_multiaffine()
    print(f'a symbolic 9 x 9 minor is multi-affine in x_1..x_9 (total degree {deg})')
    print('all assertions passed')
