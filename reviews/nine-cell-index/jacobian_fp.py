"""Referee check 2: exact Jacobian ranks at random points of W over F_p.

Points are built from the ORIGINAL root-grid parametrisation (cells
M_ij = P_i - Q_j with cube roots c_ij and a sixth root w of Delta), not from the
Cayley torus.  The tangent map is computed by forward differentiation in the six
parameters P_1..3, Q_1..3 and written in the invariant-differential coordinate
omega = dx/(2y) of each factor.  For quotient matrices A over Z[omega] (with
omega acting on differentials by a primitive cube root of unity zeta in F_p),
the generic image dimension rho_A is rank(A * J) at a random point.

Compared with: the common-independent-set value
  max{|I| : columns A_I independent over Q(omega), characters r_I independent on U}
computed exactly (Q(omega) arithmetic for A, the integral cycle basis for U).

Rigour: a nonzero minor mod p at an F_p-point proves the characteristic-zero
generic rank is at least that large; equality with the predicted value at a
random point is strong evidence for the upper bound (which is proved in theory).
"""

import random
from itertools import combinations

from common import (CELLS, EVEN, ODD, TRANSVERSALS, TORUS_ROWS, Eis, P, cells_of,
                    cube_root, is_cube, is_square, primitive_cube_root_of_unity,
                    rank_eis, rank_frac, rank_mod, sqrt_mod)
from matroid_table import analyse

p = P
NPAR = 6


class Dual:
    """Value in F_p with a gradient in the six grid parameters."""

    __slots__ = ('v', 'g')

    def __init__(self, v, g=None):
        self.v = v % p
        self.g = [x % p for x in g] if g is not None else [0] * NPAR

    def __add__(self, o):
        o = o if isinstance(o, Dual) else Dual(o)
        return Dual(self.v + o.v, [a + b for a, b in zip(self.g, o.g)])

    def __sub__(self, o):
        o = o if isinstance(o, Dual) else Dual(o)
        return Dual(self.v - o.v, [a - b for a, b in zip(self.g, o.g)])

    def __mul__(self, o):
        o = o if isinstance(o, Dual) else Dual(o)
        return Dual(self.v * o.v, [self.v * b + o.v * a for a, b in zip(self.g, o.g)])

    __rmul__ = __mul__

    def inv(self):
        iv = pow(self.v, p - 2, p)
        return Dual(iv, [-a * iv * iv for a in self.g])

    def __truediv__(self, o):
        o = o if isinstance(o, Dual) else Dual(o)
        return self * o.inv()


def var(k, value):
    g = [0] * NPAR
    g[k] = 1
    return Dual(value, g)


def root_of(value_dual, root, n):
    """Dual number for an n-th root 'root' of value_dual: d root = root d value/(n value)."""
    coef = root * pow(n * value_dual.v, p - 2, p) % p
    return Dual(root, [coef * a for a in value_dual.g])


def random_point(rng):
    """Random root grid over F_p with all nine cells cubes and Delta a sixth power."""
    zeta = primitive_cube_root_of_unity()
    tries = 0
    while True:
        tries += 1
        Pv = [rng.randrange(p) for _ in range(3)]
        Qv = [rng.randrange(p) for _ in range(3)]
        if not all(is_cube((a - b) % p) for a in Pv for b in Qv):
            continue
        J = sum(Pv) - sum(Qv)
        e2 = (Pv[0] * Pv[1] + Pv[0] * Pv[2] + Pv[1] * Pv[2]) - (Qv[0] * Qv[1] + Qv[0] * Qv[2] + Qv[1] * Qv[2])
        e3 = Pv[0] * Pv[1] * Pv[2] - Qv[0] * Qv[1] * Qv[2]
        Delta = (e2 * e2 - 4 * J * e3) % p
        if not is_square(Delta):
            continue
        s = sqrt_mod(Delta)
        if not is_cube(s):
            s = p - s
            if not is_cube(s):
                continue
        return Pv, Qv, tries, zeta


def marks_and_tangent(Pv, Qv, rng, zeta):
    Pd = [var(i, Pv[i]) for i in range(3)]
    Qd = [var(3 + j, Qv[j]) for j in range(3)]
    M = {(i, j): Pd[i] - Qd[j] for i, j in CELLS}
    c = {}
    for cell in CELLS:
        r0 = cube_root(M[cell].v)
        c[cell] = root_of(M[cell], r0 * pow(zeta, rng.randrange(3), p) % p, 3)
    J = Pd[0] + Pd[1] + Pd[2] - Qd[0] - Qd[1] - Qd[2]
    e2 = (Pd[0] * Pd[1] + Pd[0] * Pd[2] + Pd[1] * Pd[2]) - (Qd[0] * Qd[1] + Qd[0] * Qd[2] + Qd[1] * Qd[2])
    e3 = Pd[0] * Pd[1] * Pd[2] - Qd[0] * Qd[1] * Qd[2]
    Delta = e2 * e2 - 4 * J * e3
    s = sqrt_mod(Delta.v)
    if not is_cube(s):
        s = p - s
    w6root = cube_root(s)                         # w^3 = s, w^6 = Delta
    sign = rng.choice([1, p - 1])                 # w -> -w also allowed
    w = root_of(Delta, w6root * sign * pow(zeta, rng.randrange(3), p) % p, 6)
    marks, tangent = {}, []
    for (i, j) in CELLS:
        rows = [l for l in range(3) if l != j]
        cols = [k for k in range(3) if k != i]
        u = c[i, rows[0]] * c[i, rows[1]] * c[cols[0], j] * c[cols[1], j]
        b = M[i, rows[0]] * M[i, rows[1]]
        e = M[cols[0], j] * M[cols[1], j]
        ell = b + e - J * M[i, j]
        x = 4 * u / (w * w)
        y = 4 * ell / (w * w * w)
        assert (y.v * y.v - x.v ** 3 - 16) % p == 0
        tx = [a * pow(2 * y.v, p - 2, p) % p for a in x.g]      # dx/(2y)
        ty = [a * pow(3 * x.v * x.v, p - 2, p) % p for a in y.g]  # dy/(3x^2)
        assert tx == ty
        marks[i, j] = (x.v, y.v)
        tangent.append(tx)
    return marks, tangent


def check_packets(marks):
    for t in TRANSVERSALS:
        ys = [marks[c][1] for c in cells_of(t)]
        assert (ys[0] * ys[1] + ys[0] * ys[2] + ys[1] * ys[2] + 16) % p == 0


def to_fp(z, zeta):
    return (int(z.a) + int(z.b) * zeta) % p


def predicted_rank(A, C, q):
    """max |I| with A_I independent over Q(omega) and C_I (characters) independent."""
    for size in range(min(q, 4), -1, -1):
        for I in combinations(range(9), size):
            if rank_frac([C[e] for e in I]) == size and \
               rank_eis([[A[r][e] for e in I] for r in range(q)]) == size:
                return size
    return 0


def rand_eis(rng, box=3):
    return Eis(rng.randint(-box, box), rng.randint(-box, box))


UNITS = [Eis(1), Eis(-1), Eis(0, 1), Eis(0, -1), Eis(-1, -1), Eis(1, 1)]


def make_A(rng, q, family, extra_rows):
    if family == 'dense':
        rows = [[rand_eis(rng) for _ in range(9)] for _ in range(q)]
    elif family == 'sparse':
        rows = [[rand_eis(rng) if rng.random() < 0.3 else Eis(0) for _ in range(9)] for _ in range(q)]
    elif family == 'structured':
        rows = []
        for _ in range(q):
            v = [Eis(0)] * 9
            for _ in range(rng.randint(1, 3)):
                base = rng.choice(extra_rows)
                u = rng.choice(UNITS) * rand_eis(rng, 1)
                v = [a + u * Eis(b) for a, b in zip(v, base)]
            rows.append(v)
    elif family == 'repeated':
        # columns are unit multiples of a few random columns (graphs P_e = u P_f)
        k = rng.randint(1, q)
        base = [[rand_eis(rng) for _ in range(q)] for _ in range(k)]
        cols = [[rng.choice(UNITS) * x for x in rng.choice(base)] if rng.random() < 0.8
                else [Eis(0)] * q for _ in range(9)]
        rows = [[cols[e][r] for e in range(9)] for r in range(q)]
    else:
        raise ValueError(family)
    return rows


if __name__ == '__main__':
    rng = random.Random(20261203)
    info = analyse('grid', TORUS_ROWS, 9, 4)
    C, table = info['C'], info['table']

    unit_rows = [[1 if e == f else 0 for e in range(9)] for f in range(9)]
    pair_rows = [[(1 if e == a else (-1 if e == b else 0)) for e in range(9)]
                 for a, b in combinations(range(9), 2)]
    trans_rows = [list(r) for r in TORUS_ROWS]
    cycle_rows = [[C[e][k] for e in range(9)] for k in range(4)]
    extra_rows = unit_rows + pair_rows + trans_rows + cycle_rows

    points = []
    for _ in range(3):
        Pv, Qv, tries, zeta = random_point(rng)
        marks, Jm = marks_and_tangent(Pv, Qv, rng, zeta)
        check_packets(marks)
        assert rank_mod(Jm) == 4
        # matroid of the nine tangent forms = matroid of the nine characters
        for size in range(1, 6):
            for I in combinations(range(9), size):
                assert rank_mod([Jm[e] for e in I]) == rank_frac([C[e] for e in I])
        dominant = sum(1 for I in combinations(range(9), 4) if rank_mod([Jm[e] for e in I]) == 4)
        assert dominant == 81
        points.append((Jm, zeta))
        print(f'point found after {tries} trials: rank J = 4, six packet equations hold, '
              f'tangent-form matroid = character matroid, dominant 4-projections = {dominant}')

    # coordinate quotients: rank = character rank of the frozen set, all 512 sets
    Jm, zeta = points[0]
    for q in range(10):
        vals = []
        for Q in combinations(range(9), q):
            A = [[1 if e == f else 0 for e in range(9)] for f in Q]
            AJ = [[sum(A[r][e] * Jm[e][k] for e in range(9)) % p for k in range(6)] for r in range(q)]
            vals.append(rank_mod(AJ) if q else 0)
        assert min(vals) == table[q]
    print('coordinate quotients: minimal ranks', table, 'reproduced from the Jacobian')

    stats = {}
    mismatches = 0
    tests = 0
    for family in ('dense', 'sparse', 'structured', 'repeated'):
        for q in range(1, 10):
            for trial in range(12):
                A = make_A(rng, q, family, extra_rows)
                if rank_eis(A) < q:
                    continue
                Jm, zeta = points[trial % len(points)]
                AJ = [[sum(to_fp(A[r][e], zeta) * Jm[e][k] for e in range(9)) % p
                       for k in range(6)] for r in range(q)]
                got = rank_mod(AJ)
                pred = predicted_rank(A, C, q)
                tests += 1
                if got != pred:
                    mismatches += 1
                    print('MISMATCH', family, q, got, pred)
                assert got >= table[q], ('below the table', family, q, got)
                key = (family, q)
                stats[key] = min(stats.get(key, 9), got)
    print(f'{tests} random Eisenstein quotient matrices of full rank: '
          f'{mismatches} mismatches between Jacobian rank and common-independent-set value')
    for family in ('dense', 'sparse', 'structured', 'repeated'):
        print(f'  minimal observed rank, {family:10s}:', [stats.get((family, q), '-') for q in range(1, 10)])
    print('  table (q = 1..9)               :', table[1:])
    assert mismatches == 0
    print('all assertions passed')
