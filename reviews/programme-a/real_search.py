"""Numerical probe (not a proof): does the three-mixed-conic curve of claim 3
have real points with nine positive, pairwise distinct cube values?

Additive parameters (x1, x2, y1, y2), cube values V_rc = 1 + x_{r+c} + y_{r-c}
(indices mod 3, x0 = y0 = 0), real positive cube roots g_rc.  Conic in row
packet r: c(a+b) - a^2 - ab - b^2 with (a, b, c) the products of rows r+1, r+2
in columns (r+1, r+2, r).  Gauss-Newton (minimum-norm steps) from random
starts; a hit is reported with its residual, the minimal gap between cube
values and the sign of D.  Pure Python, deterministic seed.

Usage: python3 real_search.py [starts]
"""

import random
import sys


def grid(t):
    x = (0.0, t[0], t[1])
    y = (0.0, t[2], t[3])
    V = [[1 + x[(r + c) % 3] + y[(r - c) % 3] for c in range(3)] for r in range(3)]
    return V


LATIN_DEFLATE = False


def residual(t):
    V = grid(t)
    if min(min(row) for row in V) <= 0:
        return None
    g = [[v ** (1 / 3) for v in row] for row in V]
    out = []
    for r in range(3):
        s, u = (r + 1) % 3, (r + 2) % 3
        a, b, c = (g[s][k] * g[u][k] for k in ((r + 1) % 3, (r + 2) % 3, r))
        scale = (a + b + c) ** 2
        out.append((c * (a + b) - a * a - a * b - b * b) / scale)
    if LATIN_DEFLATE:
        # divide by the distance to the repeated-value plane x1 = x2 = 0
        d = (t[0] ** 2 + t[1] ** 2) ** 0.5
        out = [v / d for v in out] if d > 0 else [float("inf")] * 3
    return out


def jac(t, h=1e-7):
    f0 = residual(t)
    cols = []
    for k in range(4):
        tt = list(t)
        tt[k] += h
        f1 = residual(tt)
        if f1 is None:
            return None, None
        cols.append([(f1[i] - f0[i]) / h for i in range(3)])
    return f0, [[cols[k][i] for k in range(4)] for i in range(3)]


def solve3(A, b):
    # Gaussian elimination for a 3x3 system
    M = [row[:] + [bb] for row, bb in zip(A, b)]
    for i in range(3):
        p = max(range(i, 3), key=lambda r: abs(M[r][i]))
        if abs(M[p][i]) < 1e-300:
            return None
        M[i], M[p] = M[p], M[i]
        for r in range(3):
            if r != i:
                f = M[r][i] / M[i][i]
                M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return [M[i][3] / M[i][i] for i in range(3)]


def newton(t, steps=60):
    for _ in range(steps):
        f, J = jac(t)
        if f is None:
            return None
        if max(abs(v) for v in f) < 1e-15:
            return t
        # minimum-norm step: dt = J^T (J J^T)^{-1} f
        JJt = [[sum(J[i][k] * J[j][k] for k in range(4)) for j in range(3)] for i in range(3)]
        lam = solve3(JJt, f)
        if lam is None:
            return None
        t = [t[k] - sum(J[i][k] * lam[i] for i in range(3)) for k in range(4)]
    f = residual(t)
    return t if f is not None and max(abs(v) for v in f) < 1e-13 else None


def describe(t):
    V = grid(t)
    flat = sorted(v for row in V for v in row)
    gap = min(b - a for a, b in zip(flat, flat[1:])) / flat[-1]
    g = [[v ** (1 / 3) for v in row] for row in V]
    a, b, c = (g[1][k] * g[2][k] for k in (1, 2, 0))
    D = (a**3 - b**3 - c**3) ** 2 - 4 * b**3 * c**3
    return gap, D, V


random.seed(20261203)
starts = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
LATIN_DEFLATE = len(sys.argv) > 2 and sys.argv[2] == "deflate"
hits = []
for _ in range(starts):
    t = [random.uniform(-0.95, 6.0) * random.choice((1, 10)) for _ in range(4)]
    sol = newton(t)
    if sol is None:
        continue
    gap, D, V = describe(sol)
    hits.append((gap, D, sol))
hits.sort(reverse=True)
print("converged real positive points:", len(hits))
for gap, D, sol in hits[:5]:
    print(f"  params {[round(x, 6) for x in sol]}  min relative value gap {gap:.3e}  D {D:.4e}")
print("points with relative gap > 1e-6:", sum(1 for h in hits if h[0] > 1e-6))
