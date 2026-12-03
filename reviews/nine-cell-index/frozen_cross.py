"""Referee check 3: the frozen cross through a physical point.

(a) Exact, in Q(sqrt(Delta)), at a positive real root grid with nine distinct
    cubes: ordinates y_ij = 4 l_ij / v (v = w^3, v^2 = Delta), Cayley values
    r = (y+4)/(y-4); the six transversal products are 1.  Freezing one even and
    one odd transversal leaves a 1-dimensional torus fibre r_e(t) = r_e(p) t^{z_e}
    on a 4-cycle.  The Kummer radicands y_e^2 - 16 = 64 r_e/(r_e-1)^2 give an
    exact valuation matrix over P^1_t, hence the Galois group (Z/3)^k, the
    ramification and the genus (Riemann-Hurwitz and, independently, the sum over
    the cyclic cubic subcovers).  Also the L-degree of the curve.
(b) Over F_p: the frozen cross through a random point of W lies on W (six packet
    equations), and the four restricted invariant differentials dy/(3x^2) are
    linearly independent (abelian span exactly four).
(c) Structural fact used for non-physical points of W°: two adjacent cycle edges
    always meet at a vertex whose third edge is frozen, so a reciprocal/direct
    branch coincidence forces a frozen Cayley value 1.
"""

import random
from fractions import Fraction
from itertools import combinations, product

from common import (CELLS, EVEN, ODD, TORUS_ROWS, P, cells_of, cube_root, is_cube,
                    rank_frac)
from jacobian_fp import marks_and_tangent, random_point


class Quad:
    """a + b*sqrt(D) with rational a, b (D fixed, not a square)."""

    D = None

    def __init__(self, a, b=0):
        self.a, self.b = Fraction(a), Fraction(b)

    def __add__(self, o):
        o = o if isinstance(o, Quad) else Quad(o)
        return Quad(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        o = o if isinstance(o, Quad) else Quad(o)
        return Quad(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        o = o if isinstance(o, Quad) else Quad(o)
        return Quad(self.a * o.a + self.b * o.b * Quad.D, self.a * o.b + self.b * o.a)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = o if isinstance(o, Quad) else Quad(o)
        n = o.a * o.a - o.b * o.b * Quad.D
        return self * Quad(o.a / n, -o.b / n)

    def __eq__(self, o):
        o = o if isinstance(o, Quad) else Quad(o)
        return self.a == o.a and self.b == o.b

    def __hash__(self):
        return hash((self.a, self.b))

    def inv(self):
        return Quad(1) / self


def is_rational_square(fr):
    if fr < 0:
        return False
    from math import isqrt
    n, d = fr.numerator, fr.denominator
    return isqrt(n) ** 2 == n and isqrt(d) ** 2 == d


def grid_invariants(Pv, Qv):
    M = {(i, j): Fraction(Pv[i] - Qv[j]) for i, j in CELLS}
    J = sum(Pv) - sum(Qv)
    e2 = (Pv[0] * Pv[1] + Pv[0] * Pv[2] + Pv[1] * Pv[2]) - (Qv[0] * Qv[1] + Qv[0] * Qv[2] + Qv[1] * Qv[2])
    e3 = Pv[0] * Pv[1] * Pv[2] - Qv[0] * Qv[1] * Qv[2]
    Delta = Fraction(e2 * e2 - 4 * J * e3)
    ell = {}
    for (i, j) in CELLS:
        rows = [l for l in range(3) if l != j]
        cols = [k for k in range(3) if k != i]
        b = M[i, rows[0]] * M[i, rows[1]]
        e = M[cols[0], j] * M[cols[1], j]
        ell[i, j] = b + e - J * M[i, j]
        assert ell[i, j] ** 2 - 4 * b * e == Delta          # elliptic equation identity
    return M, Delta, ell


def frozen_cycle(te, to):
    frozen = set(cells_of(te)) | set(cells_of(to))
    moving = [c for c in CELLS if c not in frozen]
    idx = [CELLS.index(c) for c in moving]
    # cocharacters of U supported on the moving cells
    sols = [v for v in product((-1, 0, 1), repeat=9)
            if any(v) and all(v[e] == 0 for e in range(9) if e not in idx)
            and all(sum(a * b for a, b in zip(r, v)) == 0 for r in TORUS_ROWS)]
    assert rank_frac([list(v) for v in sols]) == 1          # the torus fibre is a curve
    z = next(v for v in sols if v[idx[0]] == 1)
    assert all(abs(z[e]) == 1 for e in idx)
    return frozen, moving, {CELLS[e]: z[e] for e in idx}


def genus_from_valuations(V):
    """V: list of valuation rows (points) x columns (classes), integers.
    Returns Kummer rank k, genus by Riemann-Hurwitz, genus by subcover sum."""
    ncls = len(V[0])

    def rank3(rows):
        m = [[x % 3 for x in r] for r in rows]
        rk = 0
        for col in range(ncls):
            piv = next((i for i in range(rk, len(m)) if m[i][col]), None)
            if piv is None:
                continue
            m[rk], m[piv] = m[piv], m[rk]
            inv = 1 if m[rk][col] == 1 else 2
            m[rk] = [a * inv % 3 for a in m[rk]]
            for i in range(len(m)):
                if i != rk and m[i][col]:
                    f = m[i][col]
                    m[i] = [(a - f * b) % 3 for a, b in zip(m[i], m[rk])]
            rk += 1
        return rk

    k = rank3(V)
    ram = [any(x % 3 for x in row) for row in V]
    twice_g_minus_2 = Fraction(3 ** k) * (-2 + sum(Fraction(2, 3) for r in ram if r))
    g_rh = twice_g_minus_2 / 2 + 1
    # Kani-Rosen style: sum of genera of the cyclic cubic subcovers
    seen, g_sum = set(), 0
    for a in product(range(3), repeat=ncls):
        vals = tuple(sum(ai * x for ai, x in zip(a, row)) % 3 for row in V)
        if not any(vals):
            continue
        key = min(vals, tuple((2 * x) % 3 for x in vals))
        if key in seen:
            continue
        seen.add(key)
        g_sum += sum(1 for x in vals if x) - 2
    return k, g_rh, g_sum


def physical_frozen_cross(Pv, Qv, te, to, physical=True):
    M, Delta, ell = grid_invariants(Pv, Qv)
    if physical:
        assert all(M[c] > 0 for c in CELLS) and len(set(M.values())) == 9
    assert Delta != 0 and all(M[c] != 0 for c in CELLS)
    assert not is_rational_square(Delta)
    Quad.D = Delta
    v = Quad(0, 1)                                              # v = w^3, v^2 = Delta
    y = {c: Quad(4 * ell[c]) / v for c in CELLS}
    r = {c: (y[c] + 4) / (y[c] - 4) for c in CELLS}
    for t in EVEN + ODD:
        prod_ = Quad(1)
        for c in cells_of(t):
            prod_ = prod_ * r[c]
        assert prod_ == 1, 'transversal product of Cayley values is not 1'
    for c in CELLS:
        assert r[c] != 0 and r[c] != 1
    frozen, moving, z = frozen_cycle(te, to)
    # private branch points t_e where r_e(t) = 1
    branch = {c: (r[c].inv() if z[c] == 1 else r[c]) for c in moving}
    assert all(b != 0 for b in branch.values())
    if physical:
        assert len(set(branch.values())) == 4
    # valuation matrix: points 0, infinity, the four private points
    # one representative per distinct private branch value (they may coincide
    # at non-physical points of W°)
    reps = []
    for c in moving:
        if all(branch[c] != branch[d] for d in reps):
            reps.append(c)
    points = ['0', 'inf'] + reps
    V = []
    for pt in points:
        row = []
        for c in moving:
            if pt == '0':
                vr = z[c]; vr1 = min(0, z[c])
            elif pt == 'inf':
                vr = -z[c]; vr1 = min(0, -z[c])
            else:
                vr = 0
                # does r_c(t) - 1 vanish at the private point of pt?  (simple zero)
                val = r[c] * (branch[pt] if z[c] == 1 else branch[pt].inv())
                vr1 = 1 if val == 1 else 0
            row.append(vr - 2 * vr1)                          # radicand 64 r/(r-1)^2
        V.append(row)
    k, g_rh, g_sum = genus_from_valuations(V)
    degree = len(moving) * (3 ** k) // 3
    return dict(moving=moving, z=z, V=V, k=k, genus=g_rh, genus_sub=g_sum, degree=degree,
                branch=branch)


def span_over_fp(rng):
    p = P
    Pv, Qv, tries, zeta = random_point(rng)
    marks, _ = marks_and_tangent(Pv, Qv, rng, zeta)
    te, to = EVEN[1], ODD[2]
    frozen, moving, z = frozen_cycle(te, to)
    r0 = {c: (marks[c][1] + 4) * pow(marks[c][1] - 4, p - 2, p) % p for c in CELLS}
    vectors = []
    while len(vectors) < 8:
        t = rng.randrange(1, p)
        rt = {c: r0[c] * (t if z[c] == 1 else pow(t, p - 2, p)) % p for c in moving}
        if any(x == 1 for x in rt.values()):
            continue
        yt = {c: 4 * (rt[c] + 1) * pow(rt[c] - 1, p - 2, p) % p for c in moving}
        rad = {c: (yt[c] * yt[c] - 16) % p for c in moving}
        if not all(is_cube(x) for x in rad.values()):
            continue
        xt = {c: cube_root(rad[c]) * pow(zeta, rng.randrange(3), p) % p for c in moving}
        ys = {c: (yt[c] if c in moving else marks[c][1]) for c in CELLS}
        for tr in EVEN + ODD:
            a, b, cc = [ys[c] for c in cells_of(tr)]
            assert (a * b + a * cc + b * cc + 16) % p == 0
        # eta_c = (dy_c/dt) / (3 x_c^2) dt with dy/dt = -8 z r / (t (r-1)^2)
        vec = []
        for c in moving:
            dy = -8 * z[c] * rt[c] * pow(t * (rt[c] - 1) ** 2, p - 2, p)
            vec.append(dy * pow(3 * xt[c] * xt[c], p - 2, p) % p)
        vectors.append(vec)
    from common import rank_mod
    return rank_mod(vectors)


def adjacency_check():
    """Adjacent moving edges meet at a vertex whose third edge is frozen."""
    for te in EVEN:
        for to in ODD:
            frozen, moving, z = frozen_cycle(te, to)
            for c1, c2 in combinations(moving, 2):
                common = [t for t in EVEN + ODD if c1 in cells_of(t) and c2 in cells_of(t)]
                if common:
                    (v,) = common
                    third = [c for c in cells_of(v) if c not in (c1, c2)]
                    assert len(third) == 1 and third[0] in frozen
                    assert z[c1] == -z[c2]                       # reciprocal vs direct
                else:
                    assert z[c1] == z[c2]                        # opposite edges
                    assert c1[0] == c2[0] or c1[1] == c2[1]      # share a row or column
    return True


if __name__ == '__main__':
    Pv, Qv = (20, 21, 25), (0, 2, 9)
    for te in EVEN:
        for to in ODD:
            res = physical_frozen_cross(Pv, Qv, te, to)
            assert res['k'] == 4 and res['genus'] == 82 and res['genus_sub'] == 82
            assert res['degree'] == 108
    print('physical grid P =', Pv, 'Q =', Qv, ': all 9 frozen crosses have four distinct private',
          'branch values, Kummer group (Z/3)^4, genus 82 (Riemann-Hurwitz and subcover sum), L-degree 108')
    print('valuation matrix (rows 0, inf, four private points) for the last cross:', res['V'])
    # a second physical grid
    for Pv, Qv in [((7, 11, 30), (0, 1, 3)), ((100, 113, 129), (-5, 4, 50))]:
        res = physical_frozen_cross(Pv, Qv, EVEN[0], ODD[1])
        assert res['genus'] == 82
        print('physical grid P =', Pv, 'Q =', Qv, ': genus', res['genus'])
    # non-physical points of W° (equal cells on an axis): the Kummer rank can
    # drop, but never below 2, so every coordinate degree stays >= 3 (L-degree >= 12)
    for Pv, Qv in [((20, 21, 25), (0, 0, 9)), ((20, 20, 25), (0, 0, 9))]:
        ks = []
        for te in EVEN:
            for to in ODD:
                res = physical_frozen_cross(Pv, Qv, te, to, physical=False)
                assert res['k'] >= 2 and res['degree'] >= 12
                ks.append((res['k'], res['genus'], res['degree']))
        print('non-physical grid P =', Pv, 'Q =', Qv, ': (Kummer rank, genus, L-degree) over the 9 crosses:',
              sorted(set(ks)))
    assert adjacency_check()
    print('adjacency structure: adjacent cycle edges have opposite exponents and meet at a vertex'
          ' whose third edge is frozen; opposite edges share a row or column')
    rng = random.Random(7)
    rk = span_over_fp(rng)
    print('F_p frozen cross: lies on W (six packet equations), rank of the four restricted '
          'invariant differentials at 8 points =', rk)
    assert rk == 4
    print('all assertions passed')
