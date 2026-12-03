#!/usr/bin/env sage-python
"""Independent recomputation (Sage) of a sample of the characteristic-zero relation curves.

Relation curve of a profile l = (l_-, l_0, l_+) on the chart d = D/m, s = S/m: the D-axis abscissa
X_i = (1 + i s)/d on E: Y^2 = X^3 - X; R_i = [l_i] P_i; some signed sum of the R_i is O iff the
Kummer biquadratic K(x(R_-), x(R_0), x(R_+)) = 0, K = (x1x2+x1x3+x2x3+1)^2 - 4(x1+x2+x3)x1x2x3
(homogeneous version for points at infinity).  Multiplication maps come from Sage's
EllipticCurve.multiplication_by_m, factorisation and resultants from Sage/Singular.
Run: sage -python -B reviews/squares-effective/char0.py [norm]
"""

import sys
from itertools import combinations_with_replacement
from math import gcd
import subprocess
from sage.all__sagemath_singular import QQ, PolynomialRing

R = PolynomialRing(QQ, ["d", "s"])
d, s = R.gens()
QX = PolynomialRing(QQ, "x").fraction_field()
xg = QX.gen()
SINGULAR = None   # path to a Singular binary for the optional genus check (argv[2])


def sigma(u, v):
    """x(P+Q) + x(P-Q) on Y^2 = X^3 - X."""
    return 2 * (u + v) * (u * v - 1) / (u - v) ** 2


_ladder = {}


def xmult(n):
    """x([n]P) as a rational function of x, by an x-only ladder (independent of division polynomials)."""
    if n not in _ladder:
        if n == 1:
            _ladder[1] = xg
        elif n == 2:
            _ladder[2] = (xg ** 2 + 1) ** 2 / (4 * (xg ** 3 - xg))
        else:
            _ladder[n] = sigma(xmult(n - 1), xg) - xmult(n - 2)
    return _ladder[n]
BOUNDARY = [d, s, d - s, d + s, d - 2 * s, d + 2 * s, 2 * d - s, 2 * d + s] + \
    [1 + i * s + j * d for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j]
def mon(f):
    return f * (1 / f.lc())


BOUNDARY = [mon(R(b)) for b in BOUNDARY]


def hom_x(n, i):
    """x([n]P_i) as a homogeneous pair (N, M) in Q[d, s]; n = 0 gives [1 : 0]."""
    if n == 0:
        return R(1), R(0)
    f = xmult(n)
    num, den = f.numerator(), f.denominator()
    deg = n * n
    assert num.degree() == deg and den.degree() == deg - 1
    X = (1 + i * s)
    N = sum(c * X ** k * d ** (deg - k) for k, c in enumerate(num.list()))
    M = sum(c * X ** k * d ** (deg - k) for k, c in enumerate(den.list()))
    return R(N), R(M)


def kummer(l):
    (a, A), (b, B), (c, C) = (hom_x(abs(n), i) for n, i in zip(l, (-1, 0, 1)))
    pairs = a * b * C + a * B * c + A * b * c + A * B * C
    return pairs ** 2 - 4 * (a * B * C + A * b * C + A * B * c) * a * b * c


def nonboundary(l):
    F = kummer(l)
    if F == 0:
        return None, []
    fac = [(mon(f), k) for f, k in F.factor()]
    keep = [(f, k) for f, k in fac if not (f.total_degree() == 1 and f in BOUNDARY)
            and f.total_degree() > 0]
    return F, keep


def swap(f):
    return f(s, d)


def on_open(dv, sv):
    if dv == 0 or sv == 0:
        return False
    cells = {1 + i * sv + j * dv for i in (-1, 0, 1) for j in (-1, 0, 1)}
    return len(cells) == 9 and 0 not in cells


def rational_intersections(f, g):
    common = f.gcd(g)
    f1, g1 = f // common, g // common
    pts = []
    if f1.total_degree() == 0 or g1.total_degree() == 0:
        return pts, common
    res = f1.resultant(g1, s)
    U = PolynomialRing(QQ, "t")
    t = U.gen()
    resu = U(res(t, 0)) if res.degree(s) == 0 else None
    assert resu is not None and resu != 0
    for root, _ in resu.roots(QQ):
        if root == 0:
            continue
        fa = U(f1(root, t))
        ga = U(g1(root, t))
        h = fa.gcd(ga)
        for sv, _ in h.roots(QQ):
            if on_open(root, sv):
                pts.append((root, sv))
    return pts, common


def profiles(norm):
    out = []
    for a in range(norm + 1):
        for b in range(norm + 1):
            for c in range(a, norm + 1):
                if (a, b, c) != (0, 0, 0) and gcd(gcd(a, b), c) == 1:
                    out.append((a, b, c))
    return out


def main():
    norm = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    qs = profiles(norm)
    if "--filtered" in sys.argv:
        def passes(q):
            sums = [e1 * q[0] + q[1] + e3 * q[2] for e1 in (1, -1) for e3 in (1, -1)]
            return any(v % 4 == 0 for v in sums) and any(v % 3 == 0 for v in sums)
        qs = [q for q in qs if passes(q)]
        print("profiles passing the mod-4 and mod-3 test:", qs, flush=True)
    curves = {}
    for l in qs:
        F, keep = nonboundary(l)
        curves[l] = keep
        print(l, "nonboundary degrees, multiplicities", [(f.total_degree(), k) for f, k in keep], flush=True)
    J = 3 - 6 * (d ** 2 + s ** 2) - (s ** 2 - d ** 2) ** 2
    assert kummer((1, 1, 1)) == -d ** 2 * J
    if len(sys.argv) > 2 and sys.argv[2] != "--filtered":
        for l in [(1, 1, 1), (1, 2, 1), (1, 1, 2)]:
            for f, k in curves[l]:
                code = 'LIB "normal.lib"; ring r=0,(d,s),dp; option(noredefine); poly P=' + str(f).replace("**", "^") + \
                       '; print("GENUS=" + string(genus(ideal(P)))); quit;'
                out = subprocess.run([sys.argv[2], "-q", "--no-rc"], input=code, text=True,
                                     capture_output=True, timeout=600).stdout
                g = [t for t in out.split() if t.startswith("GENUS=")]
                print(l, "geometric genus of degree", f.total_degree(), "factor:", g, flush=True)
    total = 0
    commons = []
    for a, b in combinations_with_replacement(qs, 2):
        f = 1
        for g, k in curves[a]:
            f *= g
        g2 = 1
        for g, k in curves[b]:
            g2 *= swap(g)
        if f == 1 or g2 == 1:
            continue
        pts, common = rational_intersections(R(f), R(g2))
        total += len(pts)
        if common.total_degree() > 0:
            commons.append((a, b, [str(c) for c, _ in common.factor()]))
        if pts:
            print("rational open intersection", a, b, pts, flush=True)
    print("pairs", len(list(combinations_with_replacement(qs, 2))), "open rational intersections", total)
    print("common nonboundary components:", commons)


if __name__ == "__main__":
    main()
