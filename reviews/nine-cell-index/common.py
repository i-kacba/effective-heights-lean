"""Shared exact helpers for the referee scripts (independent of classical/geometry).

Everything here is built from scratch: the grid, its transversals, the torus of
Cayley values, exact rational linear algebra, and arithmetic in Q(omega).
"""

from fractions import Fraction
from itertools import permutations

# ---------------------------------------------------------------- the grid ---

CELLS = [(i, j) for i in range(3) for j in range(3)]


def sign(perm):
    s = 1
    for a in range(3):
        for b in range(a + 1, 3):
            if perm[a] > perm[b]:
                s = -s
    return s


TRANSVERSALS = list(permutations(range(3)))           # transversal pi: cells (i, pi(i))
EVEN = [t for t in TRANSVERSALS if sign(t) == 1]
ODD = [t for t in TRANSVERSALS if sign(t) == -1]


def cells_of(t):
    return [(i, t[i]) for i in range(3)]


# Constraint matrix of the torus U: one row per transversal, entry 1 if the cell
# lies on the transversal.  U = {r in G_m^9 : prod_{cells of t} r = 1 for all t}.
TORUS_ROWS = [[1 if c in cells_of(t) else 0 for c in CELLS] for t in TRANSVERSALS]

# --------------------------------------------------- exact linear algebra ---


def rank_frac(rows):
    """Rank over Q of a list of rows (ints or Fractions)."""
    m = [[Fraction(x) for x in r] for r in rows]
    if not m:
        return 0
    rank, ncol = 0, len(m[0])
    for col in range(ncol):
        piv = next((r for r in range(rank, len(m)) if m[r][col] != 0), None)
        if piv is None:
            continue
        m[rank], m[piv] = m[piv], m[rank]
        for r in range(len(m)):
            if r != rank and m[r][col] != 0:
                f = m[r][col] / m[rank][col]
                m[r] = [a - f * b for a, b in zip(m[r], m[rank])]
        rank += 1
    return rank


def nullspace_frac(rows, ncol):
    """Basis of the right kernel over Q, as a list of column vectors."""
    m = [[Fraction(x) for x in r] for r in rows]
    pivots, rank = [], 0
    for col in range(ncol):
        piv = next((r for r in range(rank, len(m)) if m[r][col] != 0), None)
        if piv is None:
            continue
        m[rank], m[piv] = m[piv], m[rank]
        pv = m[rank][col]
        m[rank] = [a / pv for a in m[rank]]
        for r in range(len(m)):
            if r != rank and m[r][col] != 0:
                f = m[r][col]
                m[r] = [a - f * b for a, b in zip(m[r], m[rank])]
        pivots.append(col)
        rank += 1
    free = [c for c in range(ncol) if c not in pivots]
    basis = []
    for fcol in free:
        v = [Fraction(0)] * ncol
        v[fcol] = Fraction(1)
        for r, pc in enumerate(pivots):
            v[pc] = -m[r][fcol]
        basis.append(v)
    return basis


def det_int(mat):
    """Exact determinant (Bareiss) of a square integer matrix."""
    m = [list(r) for r in mat]
    n = len(m)
    sgn, prev = 1, 1
    for k in range(n - 1):
        if m[k][k] == 0:
            sw = next((r for r in range(k + 1, n) if m[r][k] != 0), None)
            if sw is None:
                return 0
            m[k], m[sw] = m[sw], m[k]
            sgn = -sgn
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                m[i][j] = (m[i][j] * m[k][k] - m[i][k] * m[k][j]) // prev
        prev = m[k][k]
    return sgn * m[n - 1][n - 1]


# ------------------------------------------------------- arithmetic in Q(w) ---


class Eis:
    """a + b*w with w^2 + w + 1 = 0, coefficients Fractions."""

    __slots__ = ('a', 'b')

    def __init__(self, a, b=0):
        self.a, self.b = Fraction(a), Fraction(b)

    def __add__(self, o):
        o = o if isinstance(o, Eis) else Eis(o)
        return Eis(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        o = o if isinstance(o, Eis) else Eis(o)
        return Eis(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        o = o if isinstance(o, Eis) else Eis(o)
        # (a + b w)(c + d w) = ac + (ad + bc) w + bd w^2,  w^2 = -1 - w
        return Eis(self.a * o.a - self.b * o.b, self.a * o.b + self.b * o.a - self.b * o.b)

    def conj(self):
        # conj(w) = w^2 = -1 - w
        return Eis(self.a - self.b, -self.b)

    def norm(self):
        return self.a * self.a - self.a * self.b + self.b * self.b

    def inv(self):
        n = self.norm()
        c = self.conj()
        return Eis(c.a / n, c.b / n)

    def __truediv__(self, o):
        o = o if isinstance(o, Eis) else Eis(o)
        return self * o.inv()

    def iszero(self):
        return self.a == 0 and self.b == 0


def rank_eis(rows):
    """Exact rank over Q(omega)."""
    m = [[x if isinstance(x, Eis) else Eis(x) for x in r] for r in rows]
    if not m:
        return 0
    rank, ncol = 0, len(m[0])
    for col in range(ncol):
        piv = next((r for r in range(rank, len(m)) if not m[r][col].iszero()), None)
        if piv is None:
            continue
        m[rank], m[piv] = m[piv], m[rank]
        for r in range(len(m)):
            if r != rank and not m[r][col].iszero():
                f = m[r][col] / m[rank][col]
                m[r] = [a - f * b for a, b in zip(m[r], m[rank])]
        rank += 1
    return rank


# ----------------------------------------------------------- prime field ---

# p = 2^61 - 229 is prime, p = 7 mod 9 and p = 3 mod 4 (so p = 1 mod 3):
# square roots are a^((p+1)/4) and cube roots of cubes are a^((p+2)/9).
P = 2305843009213693723


def is_cube(a, p=P):
    return a % p != 0 and pow(a, (p - 1) // 3, p) == 1


def is_square(a, p=P):
    return a % p != 0 and pow(a, (p - 1) // 2, p) == 1


def cube_root(a, p=P):
    r = pow(a, (p + 2) // 9, p)
    assert r * r * r % p == a % p
    return r


def sqrt_mod(a, p=P):
    r = pow(a, (p + 1) // 4, p)
    assert r * r % p == a % p
    return r


def primitive_cube_root_of_unity(p=P):
    g = 2
    while True:
        z = pow(g, (p - 1) // 3, p)
        if z != 1:
            return z
        g += 1


def rank_mod(rows, p=P):
    m = [[x % p for x in r] for r in rows]
    if not m:
        return 0
    rank, ncol = 0, len(m[0])
    for col in range(ncol):
        piv = next((r for r in range(rank, len(m)) if m[r][col]), None)
        if piv is None:
            continue
        m[rank], m[piv] = m[piv], m[rank]
        inv = pow(m[rank][col], p - 2, p)
        m[rank] = [a * inv % p for a in m[rank]]
        for r in range(len(m)):
            if r != rank and m[r][col]:
                f = m[r][col]
                m[r] = [(a - f * b) % p for a, b in zip(m[r], m[rank])]
        rank += 1
    return rank
