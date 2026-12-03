"""Symbolic checks behind exotic/wildcard sections 2 and 3.1 (referee, independent code).

Requires sympy (and its bundled mpmath).  Run: nice -n 19 python3 -B verify_identities.py

Conventions (cube attack dictionary): additive values M_ij = P_i - Q_j = c_ij^3, cell mark
Z_ij = (4u_ij, 4L_ij) on y^2 = x^3 + 16D, u_ij = product of the four arm roots,
L_ij = (product of the two other row values) + (product of the two other column values) - S M_ij,
S = sum of the values on any transversal.
"""

from itertools import permutations, product

import mpmath as mp
import sympy as sp

P = sp.symbols("P0:3")
Q = sp.symbols("Q0:3")
CELLS = list(product(range(3), repeat=2))
M = {(i, j): P[i] - Q[j] for i, j in CELLS}
S = sum(P) - sum(Q)


def e2(v):
    return v[0] * v[1] + v[0] * v[2] + v[1] * v[2]


D_sym = (e2(P) - e2(Q)) ** 2 - 4 * S * (P[0] * P[1] * P[2] - Q[0] * Q[1] * Q[2])


def L(i, j):
    row = [M[i, k] for k in range(3) if k != j]
    col = [M[k, j] for k in range(3) if k != i]
    return row[0] * row[1] + col[0] * col[1] - S * M[i, j]


def U(i, j):  # u_ij^3 = product of the four arm values
    row = [M[i, k] for k in range(3) if k != j]
    col = [M[k, j] for k in range(3) if k != i]
    return row[0] * row[1] * col[0] * col[1]


def zero(expr):
    return sp.expand(expr) == 0


# 1. Every cell mark lies on the same curve: D = L^2 - 4u^3 for all nine cells.
assert all(zero(L(i, j) ** 2 - 4 * U(i, j) - D_sym) for i, j in CELLS)
assert all(zero(S - sum(M[i, p[i]] for i in range(3))) for p in permutations(range(3)))
print("PASS: nine cell marks on y^2 = x^3 + 16D with D = E2^2 - 4 S E3")

# 2. Transversal identities used by the search: sum of pairwise ordinate products is -16D,
#    and the sum of two ordinates is -8 c^3 with c the line coefficient of the third cell.
signs = {}
for p in permutations(range(3)):
    cells = [(i, p[i]) for i in range(3)]
    y = [4 * L(*c) for c in cells]
    assert zero(y[0] * y[1] + y[0] * y[2] + y[1] * y[2] + 16 * D_sym)
    for k in range(3):
        a, b = [m for m in range(3) if m != k]
        # coefficient of cell k: product of roots at (a, p_b) and (b, p_a); its cube:
        c3 = M[a, p[b]] * M[b, p[a]]
        s = sp.simplify((y[a] + y[b]) / (-8 * c3))
        signs[p, k] = s
        assert s == 1, (p, k, s)
print("PASS: y_a y_b + y_a y_c + y_b y_c = -16D and y_a + y_b = -8 c^3 on all six transversals")

# 3. Abscissa along a row: u^3 = R^3 (A+x)(A+y)/A, and f(A) = f(B) iff A = B or AB = xy.
for i, j in CELLS:
    A = M[i, j]
    others = [k for k in range(3) if k != i]
    x, y = (P[k] - P[i] for k in others)
    R3 = M[i, 0] * M[i, 1] * M[i, 2]
    assert zero(U(i, j) * A - R3 * (A + x) * (A + y))
A, B, x, y = sp.symbols("A B x y")
f = lambda t: (t + x) * (t + y) / t
assert zero(sp.together(f(A) - f(B)) * A * B - (A - B) * (A * B - x * y))
print("PASS: row abscissa law u^3 = R^3 (A+x)(A+y)/A and its coincidence criterion AB = xy")

# 4. Inverse formula: with roots c_ij, v_ij = u_ij / s^2, A_i = prod_j v_ij, B_j = prod_i v_ij,
#    A_i B_j / v_ij = T^2 c_ij^2 / s^10 (a monomial identity in the roots).
c = {cell: sp.Symbol(f"c{cell[0]}{cell[1]}", positive=True) for cell in CELLS}
s_ = sp.Symbol("s", positive=True)
u = {(i, j): sp.Mul(*[c[i, k] for k in range(3) if k != j]) * sp.Mul(*[c[k, j] for k in range(3) if k != i])
     for i, j in CELLS}
v = {cell: u[cell] / s_**2 for cell in CELLS}
T = sp.Mul(*c.values())
for i, j in CELLS:
    Ai = sp.Mul(*[v[i, k] for k in range(3)])
    Bj = sp.Mul(*[v[k, j] for k in range(3)])
    assert sp.simplify(Ai * Bj / v[i, j] - T**2 * c[i, j] ** 2 / s_**10) == 0
print("PASS: A_i B_j / v_ij = T^2 c_ij^2 / s^10")

# 5. Phase action of the nine root phases on the nine arm-product phases over F_3.
I3, J3 = sp.eye(3), sp.ones(3, 3)
N = sp.kronecker_product(J3, I3) + sp.kronecker_product(I3, J3)
op = sp.eye(9) + N
direct = sp.zeros(9, 9)
for (i, j) in CELLS:
    for (k, l) in CELLS:
        # psi_ij = sum of phi over the four arms of (i, j), reduced mod 3
        arm = (k == i) != (l == j)
        direct[3 * i + j, 3 * k + l] = 1 if arm else 0
assert (direct - op).applyfunc(lambda z: z % 3) == sp.zeros(9, 9)
assert op.det() % 3 != 0
assert (N**2).applyfunc(lambda z: z % 3) != sp.zeros(9, 9)
assert (N**3).applyfunc(lambda z: z % 3) == sp.zeros(9, 9)
print("PASS: phase map I + J(x)I + I(x)J is invertible mod 3 (N nilpotent, N^2 != 0, N^3 = 0)")

# 6. High-precision control in the distinct-root regime (no rational example is known):
#    random positive real grids, completion of each transversal from two ordinates,
#    uniqueness of the real abscissa, and root recovery from abscissae alone.
mp.mp.dps = 60
rng = __import__("random").Random(20261203)
worst = mp.mpf(0)
for trial in range(200):
    Pn = [mp.mpf(rng.uniform(5, 50)) for _ in range(3)]
    Qn = [mp.mpf(rng.uniform(-4, 4)) for _ in range(3)]
    Mn = {(i, j): Pn[i] - Qn[j] for i, j in CELLS}
    root = {cell: mp.cbrt(Mn[cell]) for cell in CELLS}
    Sn = sum(Pn) - sum(Qn)
    def Ln(i, j):
        r = [Mn[i, k] for k in range(3) if k != j]
        q = [Mn[k, j] for k in range(3) if k != i]
        return r[0] * r[1] + q[0] * q[1] - Sn * Mn[i, j]
    un = {(i, j): mp.fprod([root[i, k] for k in range(3) if k != j] + [root[k, j] for k in range(3) if k != i])
          for i, j in CELLS}
    Dn = Ln(0, 0) ** 2 - 4 * un[0, 0] ** 3
    marks = {cell: (4 * un[cell], 4 * Ln(*cell)) for cell in CELLS}
    for p in permutations(range(3)):
        cells = [(i, p[i]) for i in range(3)]
        for k in range(3):
            a, b = [cells[m] for m in range(3) if m != k]
            ya, yb = marks[a][1], marks[b][1]
            w = (-16 * Dn - ya * yb) / (ya + yb)
            worst = max(worst, abs(w - marks[cells[k]][1]) / (1 + abs(w)))
            xw = mp.cbrt(w * w - 16 * Dn)  # the unique real abscissa
            worst = max(worst, abs(xw - marks[cells[k]][0]) / (1 + abs(xw)))
    vn = {cell: marks[cell][0] / 4 for cell in CELLS}
    rec = {(i, j): mp.fprod([vn[i, k] for k in range(3)]) * mp.fprod([vn[k, j] for k in range(3)]) / vn[i, j]
           for i, j in CELLS}
    for cell in CELLS:
        ratio = mp.sqrt(rec[cell] / rec[0, 0])
        worst = max(worst, abs(ratio - root[cell] / root[0, 0]))
assert worst < mp.mpf(10) ** -45, worst
print(f"PASS: 200 random distinct positive real grids, completion and inverse to {mp.nstr(worst, 3)}")
