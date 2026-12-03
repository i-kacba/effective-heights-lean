"""Independent checks of PART3 section 2 boundary claims (identity and transposition branches).

1. Characteristic zero, exact: for the identity permutation board, with the author's
   first-order ansatz [[1,qx,qy],[qu,a1,qz],[qv,qw,a2]], x = 1, the three conics divided by
   q^2 force u = w0 x, v = w0 y, w = w0 z with w0 a primitive cube root of unity; the two
   column balances divided by q are computed here by implicit differentiation over Q(omega)
   and solved exactly.  A nondegenerate solution gives an analytic branch over C by the
   implicit function theorem (no reduction modulo 7 is needed).
2. Numerical, from the ORIGINAL seven equations (four semi-magic cubics, three root conics
   with diagonal designation; chart g00 = 1 or g01 = 1): for decreasing q, Newton's method
   started at the leading-order ansatz converges to genuine points of the scheme, which are
   followed as q -> 0 and tested for nonzero cells, D != 0 and non-Latin values.  This is a
   numerical confirmation of the formal branches, not a proof.

Usage: python3 part3_boundary_branches.py
"""

from mpmath import mp, mpc, matrix, lu_solve, mpf, exp, pi, sqrt, mnorm
from sympy import (Rational, diff, expand, factor, simplify, solve, symbols, sqrt as ssqrt,
                   I as sI, nsimplify, cancel, together, fraction, Poly)

mp.dps = 50

# ---------------------------------------------------------------- 1. exact leading equations
q, x, y, z, u, v, w, W = symbols("q x y z u v w W")
OMEGA = Rational(-1, 2) + sI*ssqrt(3)/2            # primitive cube root of unity
# conics divided by q^2 (a1 = a2 = 1 + O(q^3) do not affect first order)
c0 = q*u*v*(w + z) - (w**2 + w*z + z**2)           # packet 0: designated q^2 uv
c1 = q*w*x*(y + v) - (y**2 + y*v + v**2)           # packet 1: designated q^2 wx
c2 = q*y*z*(u + x) - (u**2 + u*x + x**2)           # packet 2: designated q^2 yz
lead = {u: OMEGA*x, v: OMEGA*y, w: OMEGA*z}
for c in (c0, c1, c2):
    assert simplify(c.subs(q, 0).subs(lead)) == 0
# first q-derivatives of u, v, w at q = 0 by implicit differentiation of the system
du, dv, dw = symbols("du dv dw")
eqs = [diff(c, q) + diff(c, u)*du + diff(c, v)*dv + diff(c, w)*dw for c in (c0, c1, c2)]
sol = solve([e.subs(q, 0).subs(lead) for e in eqs], [du, dv, dw], dict=True)[0]
# column balances E1 = u^3+v^3-x^3-y^3, E2 = x^3+w^3-u^3-z^3 vanish at q = 0; divide by q
F1 = (3*u**2*du + 3*v**2*dv).subs(sol).subs(lead)
F2 = (3*w**2*dw - 3*u**2*du).subs(sol).subs(lead)
F1, F2 = (factor(simplify(f.subs(x, 1))) for f in (F1, F2))
print("identity board: F1 =", F1)
print("identity board: F2 =", F2)
target = {y: -OMEGA**2, z: OMEGA}
assert simplify(F1.subs(target)) == 0 and simplify(F2.subs(target)) == 0
J = [[diff(f, t).subs(target) for t in (y, z)] for f in (F1, F2)]
det = simplify(J[0][0]*J[1][1] - J[0][1]*J[1][0])
print("identity board: exact solution y = -omega^2, z = omega; Jacobian determinant", det)
assert det != 0
# reduction modulo 7 with omega = 2: (y, z) = (-4, 2) = (3, 2), as in the author's certificate
print("identity board: modulo 7 (omega = 2) this is (y, z) =", ((-4) % 7, 2))

# ---------------------------------------------------------------- 2. numerical branches
ROWS = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]


def equations(g):
    """Seven equations: rows 1,2 and columns 0,1 sums of cubes minus row 0; three conics."""
    r = [sum(g[i][j]**3 for j in range(3)) for i in range(3)]
    c = [sum(g[i][j]**3 for i in range(3)) for j in range(3)]
    out = [r[1] - r[0], r[2] - r[0], c[0] - r[0], c[1] - r[0]]
    for i in range(3):
        s, t = [k for k in range(3) if k != i]
        P = [g[s][j]*g[t][j] for j in range(3)]
        a, b, cc = P[(i + 1) % 3], P[(i - 1) % 3], P[i]
        out.append(cc*(a + b) - a*a - a*b - b*b)
    return out


def newton(cells, free, fixed, steps=80):
    """cells: dict (r,c)->value; free: list of (r,c) unknowns."""
    vals = dict(cells)
    for _ in range(steps):
        g = [[vals[(r, c)] for c in range(3)] for r in range(3)]
        F = equations(g)
        h = mpf(10)**(-30)
        Jm = matrix(7, 7)
        for k, key in enumerate(free):
            old = vals[key]
            vals[key] = old + h
            g2 = [[vals[(r, c)] for c in range(3)] for r in range(3)]
            F2 = equations(g2)
            vals[key] = old
            for i in range(7):
                Jm[i, k] = (F2[i] - F[i])/h
        delta = lu_solve(Jm, matrix([-f for f in F]))
        for k, key in enumerate(free):
            vals[key] += delta[k]
        if mnorm(delta, 1) < mpf(10)**(-38):
            break
    g = [[vals[(r, c)] for c in range(3)] for r in range(3)]
    return g, max(abs(f) for f in equations(g))


def describe(g):
    V = [[g[r][c]**3 for c in range(3)] for r in range(3)]
    P = [g[1][j]*g[2][j] for j in range(3)]
    a3, b3, c3 = (p**3 for p in P)
    D = (a3 - b3 - c3)**2 - 4*b3*c3
    # Latin (circulant) values depend only on c - r: relative spread inside each class
    latin = max(max(abs(V[r][(r + k) % 3] - V[s][(s + k) % 3]) for r in range(3) for s in range(3))
                / max(abs(V[r][(r + k) % 3]) for r in range(3)) for k in range(3))
    return min(abs(g[r][c]) for r in range(3) for c in range(3)), abs(D), latin


om = exp(2j*pi/3)
print("\nidentity board, scaled unknowns (y,z,u,v,w,a1,a2), board [[1,q,qy],[qu,a1,qz],[qv,qw,a2]]:")


def identity_system(X, qq):
    yv, zv, uv, vv, wv, a1, a2 = X
    g = [[1, qq, qq*yv], [qq*uv, a1, qq*zv], [qq*vv, qq*wv, a2]]
    r = [sum(g[i][j]**3 for j in range(3)) for i in range(3)]
    c = [sum(g[i][j]**3 for i in range(3)) for j in range(3)]
    out = [r[1] - r[0], r[2] - r[0], (c[0] - r[0])/qq**3, (c[1] - r[0])/qq**3]
    for i in range(3):
        s, t = [k for k in range(3) if k != i]
        P = [g[s][j]*g[t][j] for j in range(3)]
        a, b, cc = P[(i + 1) % 3], P[(i - 1) % 3], P[i]
        out.append((cc*(a + b) - a*a - a*b - b*b)/qq**2)
    return out, g


def newton_scaled(X, qq, steps=100):
    X = list(X)
    for _ in range(steps):
        F, _ = identity_system(X, qq)
        h = mpf(10)**(-30)
        Jm = matrix(7, 7)
        for k in range(7):
            Y = list(X); Y[k] += h
            F2, _ = identity_system(Y, qq)
            for i in range(7):
                Jm[i, k] = (F2[i] - F[i])/h
        delta = lu_solve(Jm, matrix([-f for f in F]))
        X = [X[k] + delta[k] for k in range(7)]
        if mnorm(delta, 1) < mpf(10)**(-38):
            break
    F, g = identity_system(X, qq)
    return X, g, max(abs(f) for f in F)


for qq in (mpf("0.02"), mpf("0.005"), mpf("0.001")):
    yy, zz = -om**2, om
    u0, v0, w0 = om, om*yy, om*zz
    k1 = (1 + om)/(1 + 2*om)
    start = [yy, zz, u0 + qq*yy*zz*k1, v0 + qq*om*zz*k1, w0 + qq*om**2*yy*k1, 1, 1]
    X, g, res = newton_scaled(start, qq)
    mc, D, lat = describe(g)
    print(f"  q={float(qq):.3g}: residual {float(res):.1e}; min |cell| {float(mc):.2e}; "
          f"|D| {float(D):.2e}; Latin defect {float(lat):.2e}; y = {complex(X[0]):.6f}, z = {complex(X[1]):.6f}")
print("  (leading values: y -> -omega^2 = 0.5+0.866025j, z -> omega = -0.5+0.866025j)")

print("\ntransposition (0 1), chart g01 = 1, parameter g00 = q:")
for qq in (mpf("0.1"), mpf("0.05"), mpf("0.02")):
    A, B = om - 1, 1 - om
    start = {(0, 0): qq, (0, 1): 1, (0, 2): -qq**5*A, (1, 0): 1, (1, 1): qq*om,
             (1, 2): -qq**5*om*B, (2, 0): qq**4*A, (2, 1): qq**4*B, (2, 2): 1}
    free = [(0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)]
    g, res = newton(start, free, None)
    mc, D, lat = describe(g)
    print(f"  q={float(qq):.3g}: residual {float(res):.1e}; min |cell| {float(mc):.2e}; "
          f"|D| {float(D):.2e}; Latin defect {float(lat):.2e}; g20/q^4 = {complex(g[2][0]/qq**4):.6f}")
