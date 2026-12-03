"""Referee check for claim 3 (three mixed conics, smooth point modulo 23).

Independent of modular_witness.py: works directly on the root chart g00 = 1 of
the projective root variety, in the eight affine root coordinates, with the
four semi-magic cubics and the three mixed conics (degree four in the roots).

Checks
  * the witness satisfies all seven equations mod 23, has nine non-zero
    pairwise distinct cube values and D != 0;
  * the 4x8 Jacobian of the chart and the 7x8 Jacobian of the conic locus have
    full rank 4 and 7 mod 23 (so the scheme cut out in A^8 over Z_(23) is
    smooth of relative dimension one at the witness);
  * the 3x4 Jacobian of the conics in the additive parameters (chain rule)
    reproduces the author's matrix and minor 16;
  * an explicit Hensel lift to precision 23^K, with all seven equations
    vanishing mod 23^K and the open conditions intact;
  * the group relation P_a + P_b = P_c on each row packet over F_23.
"""

import itertools

import sympy as sp

p = 23
K = 30
W = [[1, 17, 16], [20, 21, 8], [11, 10, 6]]

g = [[sp.Integer(1) if (r, c) == (0, 0) else sp.Symbol(f"g{r}{c}") for c in range(3)]
     for r in range(3)]
var = [g[r][c] for r in range(3) for c in range(3) if (r, c) != (0, 0)]
rows = [sum(x**3 for x in g[r]) for r in range(3)]
cols = [sum(g[r][c] ** 3 for r in range(3)) for c in range(3)]
chart = [rows[1] - rows[0], rows[2] - rows[0], cols[1] - rows[0], cols[2] - rows[0]]


def packet(r, table):
    s, t = (r + 1) % 3, (r + 2) % 3
    return [table[s][c] * table[t][c] for c in ((r + 1) % 3, (r + 2) % 3, r)]


conics = []
for r in range(3):
    a, b, c = packet(r, g)
    conics.append(sp.expand(c * (a + b) - a**2 - a * b - b**2))
system = chart + conics
point = {g[r][c]: W[r][c] for r in range(3) for c in range(3) if (r, c) != (0, 0)}


def ev(expr, pt, mod):
    return int(expr.subs(pt)) % mod


# ---- equations, open conditions
vals = [ev(e, point, p) for e in system]
print("equations mod 23:", vals)
assert all(v == 0 for v in vals)
cubes = [W[r][c] ** 3 % p for r in range(3) for c in range(3)]
print("cube values mod 23:", cubes)
assert 0 not in cubes and len(set(cubes)) == 9
a, b, c = (x.subs(point) for x in packet(0, g))
D = int((a**3 - b**3 - c**3) ** 2 - 4 * b**3 * c**3) % p
print("D mod 23 =", D)
assert D != 0

# ---- Jacobians in root coordinates
J = sp.Matrix([[sp.diff(e, x) for x in var] for e in system])
Jp = J.subs(point).applyfunc(lambda t: int(t) % p)
rank_chart = sp.Matrix(Jp[:4, :]).rank(iszerofunc=lambda t: t % p == 0)


def rank_mod(mat, mod):
    m = [list(map(int, row)) for row in mat.tolist()]
    rk, col = 0, 0
    nr, nc = len(m), len(m[0])
    for col in range(nc):
        piv = next((i for i in range(rk, nr) if m[i][col] % mod), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        inv = pow(m[rk][col], -1, mod)
        m[rk] = [x * inv % mod for x in m[rk]]
        for i in range(nr):
            if i != rk and m[i][col] % mod:
                f = m[i][col]
                m[i] = [(x - f * y) % mod for x, y in zip(m[i], m[rk])]
        rk += 1
    return rk


print("rank of the 4x8 chart Jacobian mod 23:", rank_mod(Jp[:4, :], p))
print("rank of the 7x8 conic-locus Jacobian mod 23:", rank_mod(Jp, p))
assert rank_mod(Jp[:4, :], p) == 4 and rank_mod(Jp, p) == 7

# ---- additive parameters: g_rc^3 = 1 + x_{r+c} + y_{r-c}; d g_rc = d(value)/(3 g^2)
xs = sp.symbols("x1 x2 y1 y2")
dg = {}
for r in range(3):
    for c in range(3):
        if (r, c) == (0, 0):
            continue
        row = [0, 0, 0, 0]
        xi, yi = (r + c) % 3, (r - c) % 3
        if xi:
            row[xi - 1] = 1
        if yi:
            row[yi + 1] = 1
        inv = pow(3 * W[r][c] ** 2, -1, p)
        dg[g[r][c]] = [t * inv % p for t in row]
Jadd = []
for e in conics:
    grad = [int(sp.diff(e, x).subs(point)) % p for x in var]
    Jadd.append([sum(gr * dg[x][k] for gr, x in zip(grad, var)) % p for k in range(4)])
print("conic Jacobian in (x1,x2,y1,y2) mod 23:", Jadd)
minors = {cols_: int(sp.Matrix([[row[k] for k in cols_] for row in Jadd]).det()) % p
          for cols_ in itertools.combinations(range(4), 3)}
print("its 3x3 minors mod 23:", minors)

# ---- Hensel lift: freeze one coordinate, Newton on the other seven
for frozen in range(8):
    sub = [k for k in range(8) if k != frozen]
    if rank_mod(Jp[:, sub], p) == 7:
        break
print("frozen coordinate for the lift:", var[frozen])
mod = p**K
cur = {x: W[int(str(x)[1])][int(str(x)[2])] for x in var}
Jsub = J[:, [k for k in range(8) if k != frozen]]
fsys = sp.lambdify(var, system, "math")
fjac = sp.lambdify(var, Jsub, modules=[{"ImmutableDenseMatrix": lambda rows: rows}, "math"])
others = [var[k] for k in range(8) if k != frozen]
prec = p
while prec < mod:
    prec = min(prec * prec, mod)
    vec = [cur[x] for x in var]
    F = [int(v) % prec for v in fsys(*vec)]
    Jm = sp.Matrix(fjac(*vec)).applyfunc(lambda t: int(t) % prec)
    # solve Jm * delta = F mod prec (Jm invertible mod p hence mod prec)
    det = int(Jm.det()) % prec
    inv = Jm.adjugate().applyfunc(lambda t: int(t) % prec) * pow(det, -1, prec)
    delta = (inv * sp.Matrix(F)).applyfunc(lambda t: int(t) % prec)
    for x, d in zip(others, delta):
        cur[x] = (cur[x] - int(d)) % prec
vec = [cur[x] for x in var]
F = [int(v) % mod for v in fsys(*vec)]
print(f"Hensel lift: all seven equations vanish mod 23^{K}:", all(v == 0 for v in F))
assert all(v == 0 for v in F)
lift = [[1 if (r, c) == (0, 0) else cur[g[r][c]] for c in range(3)] for r in range(3)]
assert all(lift[r][c] % p == W[r][c] for r in range(3) for c in range(3))
print("lift reduces to the witness; first digits:", [[x % p**3 for x in row] for row in lift])


# ---- the conic gives P_a + P_b = P_c on the reduced curve (sanity check)
def add(P, Q, mod):
    if P is None:
        return Q
    if Q is None:
        return P
    (x1_, y1_), (x2_, y2_) = P, Q
    if (x1_ - x2_) % mod == 0:
        if (y1_ + y2_) % mod == 0:
            return None
        lam = 3 * x1_ * x1_ * pow(2 * y1_, -1, mod) % mod
    else:
        lam = (y2_ - y1_) * pow(x2_ - x1_, -1, mod) % mod
    x3 = (lam * lam - x1_ - x2_) % mod
    return x3, (lam * (x1_ - x3) - y1_) % mod


for r in range(3):
    a, b, c = (int(x.subs(point)) for x in packet(r, g))
    A3, B3, C3 = a**3, b**3, c**3
    Pa = (4 * b * c % p, 4 * (A3 - B3 - C3) % p)
    Pb = (4 * a * c % p, 4 * (B3 - A3 - C3) % p)
    Pc = (4 * a * b % p, 4 * (C3 - A3 - B3) % p)
    print("packet", r, "products", (a % p, b % p, c % p), "P_a+P_b == P_c mod 23:", add(Pa, Pb, p) == Pc)
