#!/usr/bin/env python3
"""Independent check of PART5 claim 1: the nine-root cover of the quartics J0, J1.

    nice -n 19 python3 part5_quartic_cover.py > part5_quartic_cover.out      (needs sympy)

Method (not the author's square test in C(x)(y)):
  * Model.  x=(t+z)/r, y=(t-z)/r maps the plane birationally to P^1 x P^1.  The image of J_k is a
    curve C of bidegree (2,2); we check exactly (Groebner bases in all four charts) that it is smooth,
    hence of genus 1, and that its places are its points.
  * Divisors.  Each cell ratio L_ij/r is 1 + a x + b y.  Its zeros and poles are located on C
    (numerically, 60 digits) and its valuation at every such point is computed from a power-series
    branch of C through the point.  This gives the exact parity of every divisor, the branch places
    (a place where some ratio has odd valuation) and the degree check sum(v)=0.
  * Square classes.  For a prime p of good reduction we enumerate C(F_p), record the 8 quadratic
    characters of the ratios at each affine point, and take the Walsh transform of the histogram.
    For a product f_S: S_hat(S) = +-N exactly iff f_S is a constant times a square over F_p(C);
    otherwise Weil's bound keeps it far below N.  rank = 8 - dim(kernel).
    Transfer to characteristic 0 (written out in REVIEW-PART5.md, section 2): a non-square mod p is a
    non-square over Q-bar (descent of square roots + Hensel); a square mod p is a square over Q-bar
    when C has good reduction and no two points of the divisor support merge mod p, because
    reduction is injective on 2-torsion of the Jacobian.  Both conditions are checked below.
  * Genus by Riemann-Hurwitz for the (Z/2)^k cover of a genus-1 curve with b branch places:
    g = 1 + 2^k b / 4, and 256 / 2^k components.
"""
from itertools import product, combinations

import mpmath as mp
import sympy as sp

mp.mp.dps = 60
r, t, z, x, y, X, Y = sp.symbols("r t z x y X Y")
QUARTICS = {
    "J0": 3*r**4 - 6*r**2*(t**2 + z**2) - (t**2 - z**2)**2,
    "J1": 5*r**4 - 2*r**2*(t**2 + z**2) + (t**2 - z**2)**2,
}
CELLS = [(i, j) for i, j in product((-1, 0, 1), repeat=2)]
RATIOS = [(i, j) for i, j in CELLS if (i, j) != (0, 0)]
PRIMES = (1000003, 999983)


def model(J):
    """The (2,2) curve F(x,y)=0 and the ratios as (a,b) with L_ij/r = 1 + a x + b y."""
    sub = {t: (x + y) / 2 * r, z: (x - y) / 2 * r}
    F = sp.Poly(sp.expand(J.subs(sub, simultaneous=True) / r**4), x, y)
    F = sp.Poly(F.as_expr() / F.LC(), x, y)          # monic in the term x^2 y^2
    ab = []
    for i, j in RATIOS:
        e = sp.expand((r + i*t + j*z).subs(sub, simultaneous=True) / r)
        ab.append((sp.Rational(e.coeff(x)), sp.Rational(e.coeff(y))))
    return F, ab


def charts(F):
    """Equations of C in the charts (x,y), (X,y), (x,Y), (X,Y) with X=1/x, Y=1/y."""
    G = F.as_expr()
    return {
        "xy": sp.Poly(G, x, y),
        "Xy": sp.Poly(sp.expand(G.subs(x, 1/X) * X**2), X, y),
        "xY": sp.Poly(sp.expand(G.subs(y, 1/Y) * Y**2), x, Y),
        "XY": sp.Poly(sp.expand(G.subs({x: 1/X, y: 1/Y}) * X**2 * Y**2), X, Y),
    }


def smooth_everywhere(ch, modulus=None):
    for P in ch.values():
        u, w = P.gens
        opts = {"modulus": modulus} if modulus else {}
        gb = sp.groebner([P.as_expr(), sp.diff(P.as_expr(), u), sp.diff(P.as_expr(), w)], u, w,
                         order="grevlex", **opts)
        if list(gb.exprs) != [1]:
            return False
    return True


def ratio_in_chart(name, a, b):
    """Numerator and denominator of 1 + a x + b y in chart coordinates (u, w)."""
    if name == "xy":
        return 1 + a*x + b*y, sp.Integer(1)
    if name == "Xy":
        return X + a + b*X*y, X
    if name == "xY":
        return Y + a*x*Y + b, Y
    return X*Y + a*Y + b*X, X*Y


def candidate_points(F, ab):
    """All points of C where some ratio has a zero or pole, as (chart, (u0, w0)) numerically."""
    ch = charts(F)
    pts = []
    def add(name, u0, w0):
        pts.append((name, (mp.mpc(u0), mp.mpc(w0))))
    # points with x = oo or y = oo
    for name, var_fixed in (("Xy", X), ("xY", Y)):
        P = ch[name]
        other = [g for g in P.gens if g != var_fixed][0]
        q = sp.Poly(P.as_expr().subs(var_fixed, 0), other)
        if q.degree() > 0:
            for root in mp.polyroots([mp.mpf(sp.Rational(c).p)/sp.Rational(c).q for c in q.all_coeffs()],
                                     maxsteps=200, extraprec=200):
                add(name, 0, root) if name == "Xy" else add(name, root, 0)
    if ch["XY"].as_expr().subs({X: 0, Y: 0}) == 0:
        add("XY", 0, 0)
    # affine zeros of the ratios
    for a, b in ab:
        if b != 0:
            q = sp.Poly(F.as_expr().subs(y, -(1 + a*x)/b), x)
            for root in mp.polyroots([mp.mpf(c.p)/c.q for c in map(sp.Rational, q.all_coeffs())],
                                     maxsteps=400, extraprec=400):
                add("xy", root, -(1 + a*root)/b)
        else:
            x0 = -1/a
            q = sp.Poly(F.as_expr().subs(x, x0), y)
            if q.degree() > 0:
                for root in mp.polyroots([mp.mpf(c.p)/c.q for c in map(sp.Rational, q.all_coeffs())],
                                         maxsteps=400, extraprec=400):
                    add("xy", x0, root)
    return ch, pts


def to_p1p1(name, pt):
    u0, w0 = pt
    inv = lambda v: mp.inf if abs(v) < mp.mpf(10)**-25 else 1/v
    xs = u0 if name[0] == "x" else inv(u0)
    ys = w0 if name[1] == "y" else inv(w0)
    return xs, ys


def same(p, q):
    def eq(a, b):
        if a == mp.inf or b == mp.inf:
            return a == b
        return abs(a - b) < mp.mpf(10)**-20
    return eq(p[0], q[0]) and eq(p[1], q[1])


def branch(P, pt, order):
    """Power series branch of the chart curve through a smooth point: returns (U(s), W(s))."""
    u, w = P.gens
    Pu, Pw = sp.diff(P.as_expr(), u), sp.diff(P.as_expr(), w)
    fu = sp.lambdify((u, w), Pu, "mpmath")
    fw = sp.lambdify((u, w), Pw, "mpmath")
    u0, w0 = pt
    gu, gw = fu(u0, w0), fw(u0, w0)
    assert max(abs(gu), abs(gw)) > mp.mpf(10)**-20, "singular point on the smooth model"
    terms = P.terms()
    def evaluate(U, W):
        total = [mp.mpc(0)] * (order + 1)
        for (i, j), c in terms:
            s = series_pow(U, i, order)
            s = series_mul(s, series_pow(W, j, order), order)
            for k in range(order + 1):
                total[k] += mp.mpf(sp.Rational(c).p) / sp.Rational(c).q * s[k]
        return total
    if abs(gw) >= abs(gu):          # u - u0 is a uniformizer
        U = [u0, mp.mpc(1)] + [mp.mpc(0)] * (order - 1)
        W = [w0] + [mp.mpc(0)] * order
        for k in range(1, order + 1):
            W[k] = -evaluate(U, W)[k] / gw
    else:
        W = [w0, mp.mpc(1)] + [mp.mpc(0)] * (order - 1)
        U = [u0] + [mp.mpc(0)] * order
        for k in range(1, order + 1):
            U[k] = -evaluate(U, W)[k] / gu
    res = evaluate(U, W)
    assert max(abs(c) for c in res) < mp.mpf(10)**-40, "branch does not lie on the curve"
    return U, W


def series_mul(A, B, order):
    C = [mp.mpc(0)] * (order + 1)
    for i, a in enumerate(A):
        if a == 0:
            continue
        for j in range(order + 1 - i):
            C[i + j] += a * B[j]
    return C


def series_pow(A, n, order):
    R = [mp.mpc(1)] + [mp.mpc(0)] * order
    for _ in range(n):
        R = series_mul(R, A, order)
    return R


def valuation(poly_expr, gens, U, W, order):
    P = sp.Poly(poly_expr, *gens)
    total = [mp.mpc(0)] * (order + 1)
    for (i, j), c in P.terms():
        s = series_mul(series_pow(U, i, order), series_pow(W, j, order), order)
        for k in range(order + 1):
            total[k] += mp.mpf(sp.Rational(c).p) / sp.Rational(c).q * s[k]
    for k, c in enumerate(total):
        if abs(c) > mp.mpf(10)**-30:
            return k
    raise ValueError("valuation beyond the series order")


def f2_rank(rows):
    basis = {}
    for row in rows:
        while row:
            p = row.bit_length() - 1
            if p in basis:
                row ^= basis[p]
            else:
                basis[p] = row
                break
    return len(basis)


def divisor_table(F, ab):
    ch, raw = candidate_points(F, ab)
    places = []
    for name, pt in raw:
        if not any(same(to_p1p1(name, pt), to_p1p1(n2, p2)) for n2, p2 in places):
            places.append((name, pt))
    order = 12
    table = []
    for name, pt in places:
        P = ch[name]
        U, W = branch(P, pt, order)
        vals = []
        for a, b in ab:
            num, den = ratio_in_chart(name, a, b)
            vals.append(valuation(num, P.gens, U, W, order) - valuation(den, P.gens, U, W, order))
        table.append((name, to_p1p1(name, pt), vals))
    for k in range(len(ab)):
        assert sum(row[2][k] for row in table) == 0, "degree of a principal divisor is not zero"
    return table


def support_polys(F, ab):
    """Polynomials whose roots contain every finite x (resp. y) coordinate of the divisor support."""
    ch = charts(F)
    xs, ys = [], []
    for a, b in ab:
        if b != 0:
            xs.append(sp.Poly(sp.numer(sp.together(F.as_expr().subs(y, -(1 + a*x)/b))), x))
        else:
            xs.append(sp.Poly(x + 1/a, x))
        if a != 0:
            ys.append(sp.Poly(sp.numer(sp.together(F.as_expr().subs(x, -(1 + b*y)/a))), y))
        else:
            ys.append(sp.Poly(y + 1/b, y))
    ys.append(sp.Poly(ch["Xy"].as_expr().subs(X, 0), y))   # y-coordinates of the points x = oo
    xs.append(sp.Poly(ch["xY"].as_expr().subs(Y, 0), x))   # x-coordinates of the points y = oo
    def radical(polys, v):
        prod_ = sp.Poly(1, v)
        for q in polys:
            for fac, _ in sp.factor_list(q.as_expr(), v)[1]:
                fac = sp.Poly(fac, v)
                if fac.degree() > 0 and sp.rem(prod_.as_expr(), fac.as_expr(), v) != 0:
                    prod_ = prod_ * fac
        return prod_
    return radical(xs, x), radical(ys, y)


def stays_separated(poly, p):
    v = poly.gens[0]
    num, den = sp.fraction(sp.together(poly.as_expr()))
    q = sp.Poly(sp.expand(num), v)
    if q.LC() % p == 0 or any(sp.Rational(c).q % p == 0 for c in poly.all_coeffs()):
        return False
    qp = sp.Poly(q.as_expr(), v, modulus=p)
    return sp.gcd(qp, qp.diff(v)).degree() == 0 and qp.degree() == q.degree()


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def kummer_rank_mod_p(F, ab, p):
    assert p % 4 == 3
    coeffs = {mon: int(sp.Rational(c).p * pow(sp.Rational(c).q, -1, p)) % p for mon, c in F.terms()}
    inv2 = pow(2, -1, p)
    abp = [((sp.Rational(a).p * pow(sp.Rational(a).q, -1, p)) % p,
            (sp.Rational(b).p * pow(sp.Rational(b).q, -1, p)) % p) for a, b in ab]
    hist = [0] * 256
    count = 0
    for xv in range(p):
        A = sum(c * pow(xv, i, p) for (i, j), c in coeffs.items() if j == 2) % p
        Bc = sum(c * pow(xv, i, p) for (i, j), c in coeffs.items() if j == 1) % p
        Cc = sum(c * pow(xv, i, p) for (i, j), c in coeffs.items() if j == 0) % p
        if A == 0:
            continue                 # points over this x include y = oo; skip the whole fibre
        disc = (Bc * Bc - 4 * A * Cc) % p
        if disc == 0:
            roots = [(-Bc * pow(2 * A, -1, p)) % p]
        elif legendre(disc, p) == 1:
            s = pow(disc, (p + 1) // 4, p)
            roots = [((-Bc + s) * pow(2 * A, -1, p)) % p, ((-Bc - s) * pow(2 * A, -1, p)) % p]
        else:
            roots = []
        for yv in roots:
            bits = 0
            ok = True
            for k, (a, b) in enumerate(abp):
                val = (1 + a * xv + b * yv) % p
                ch = legendre(val, p)
                if ch == 0:
                    ok = False
                    break
                if ch == -1:
                    bits |= 1 << k
            if ok:
                hist[bits] += 1
                count += 1
    # Walsh transform: S_hat(S) = sum_v hist[v] (-1)^{|S & v|}
    walsh = []
    for S in range(256):
        walsh.append(sum(h * (-1 if bin(S & v).count("1") % 2 else 1) for v, h in enumerate(hist)))
    kernel = [S for S in range(256) if abs(walsh[S]) == count]
    assert all((a ^ b) in kernel for a in kernel for b in kernel), "squares do not form a subspace"
    others = max(abs(walsh[S]) for S in range(256) if S not in kernel)
    dim = len(kernel).bit_length() - 1
    return dict(prime=p, affine_points_used=count, kernel_dim=dim, rank=8 - dim,
                kernel=[format(S, "08b") for S in kernel], largest_nonsquare_sum=others)


def main():
    for name, J in QUARTICS.items():
        F, ab = model(J)
        ch = charts(F)
        print(f"== {name}: C: {F.as_expr()} = 0 on P^1 x P^1 (x=(t+z)/r, y=(t-z)/r)")
        print("   smooth bidegree (2,2) curve, genus 1:", smooth_everywhere(ch))
        table = divisor_table(F, ab)
        rows = []
        branch_places = []
        for chart, coords, vals in table:
            odd = [RATIOS[k] for k, v in enumerate(vals) if v % 2]
            rows.append(vals)
            if odd:
                branch_places.append((coords, odd))
            fmt = lambda c: "oo" if c == mp.inf else mp.nstr(c, 8)
            print(f"   place ({fmt(coords[0])}, {fmt(coords[1])}): valuations {vals}")
        parity = [sum(1 << n for n, row in enumerate(rows) if row[k] % 2) for k in range(len(ab))]
        b = len(branch_places)
        print(f"   branch places b = {b}; F2-rank of the divisor parities = {f2_rank(parity)}")
        xs, ys = support_polys(F, ab)
        for p in PRIMES:
            good = smooth_everywhere(ch, modulus=p)
            sep = stays_separated(xs, p) and stays_separated(ys, p)
            res = kummer_rank_mod_p(F, ab, p)
            k = res["rank"]
            n = 2**k
            genus = sp.Rational(4 + n * b, 4)
            print(f"   p={p}: good reduction {good}, support separated {sep}; "
                  f"N={res['affine_points_used']}, square kernel dim {res['kernel_dim']}, "
                  f"max |S_hat| off kernel {res['largest_nonsquare_sum']}")
            print(f"      => Kummer rank {k}, relative degree {n}, components {256 // n}, "
                  f"root degree {n * 4 // 2}, genus 1 + {n}*{b}/4 = {genus}")


if __name__ == "__main__":
    main()
