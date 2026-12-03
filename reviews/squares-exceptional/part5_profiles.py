#!/usr/bin/env python3
"""Independent recomputation of PART5 §4 (single-axis relation curves and their nine-root covers).

    nice -n 19 python3 part5_profiles.py equations     > part5_profiles_equations.out   (sympy)
    nice -n 19 python3 part5_profiles.py rank PROFILE  > part5_profiles_rank_PROFILE.out (sympy, flint)

Base curves, derived here from the group law (not from ../effective/curves.py):
  row marks P_i on E: y^2 = x^3 - x with abscissae X_i = (r + i t)/z, i = -1, 0, 1 (chart z = 1).
  A profile (c_-1, c_0, c_1) means c_-1 P_-1 + c_0 P_0 + c_1 P_1 = 0 for some signs.  With
      S(u,v)  = x(P+Q) + x(P-Q) = 2 (u+v)(uv-1)/(u-v)^2,   Pr(u,v) = x(P+Q) x(P-Q) = (uv+1)^2/(u-v)^2,
  "x(c_k P_k) = x(c_i P_i +- c_j P_j)" is w^2 - S(u,v) w + Pr(u,v) = 0 with w = x(c_k P_k), and a
  two-term profile is x(c_i P_i) = x(c_j P_j).  x([2]P), x([3]P) come from division polynomials; both
  formulas are checked numerically on points of E below.
Rank of the square classes of L_ij/r on a component B (method as for J0/J1 in part5_quartic_cover.py):
  quadratic characters at the smooth affine F_p-points of B off the cell lines, Walsh transform; a
  product is a constant times a square over F_p(B) iff its character sum is exactly +-N.
"""
import json
import sys
from itertools import product

import sympy as sp

r, t, z, u = sp.symbols("r t z u")
CELLS = [(i, j) for i, j in product((-1, 0, 1), repeat=2)]
RATIOS = [c for c in CELLS if c != (0, 0)]


def S(a, b):
    return 2*(a + b)*(a*b - 1)/(a - b)**2


def Pr(a, b):
    return (a*b + 1)**2/(a - b)**2


def mult(n, a):
    if n == 1:
        return a
    if n == 2:
        return (a**2 + 1)**2/(4*(a**3 - a))
    if n == 3:
        psi3 = 3*a**4 - 6*a**2 - 1
        return a - 8*(a**3 - a)*(a**6 - 5*a**4 - 5*a**2 + 1)/psi3**2
    if n == 4:
        return mult(2, mult(2, a))
    raise ValueError(n)


def check_formulas():
    """Numerical check of S, Pr, x(2P), x(3P) with the chord-tangent law on two points of E."""
    import mpmath as mp
    mp.mp.dps = 40
    def add(P, Q):
        (x1, y1), (x2, y2) = P, Q
        lam = (3*x1**2 - 1)/(2*y1) if (x1 == x2 and y1 == y2) else (y2 - y1)/(x2 - x1)
        x3 = lam**2 - x1 - x2
        return (x3, lam*(x1 - x3) - y1)
    P = (mp.mpf(3), mp.sqrt(mp.mpf(24)))
    Q = (mp.mpf("-0.5"), mp.sqrt(mp.mpf("-0.125") + mp.mpf("0.5")))
    Qm = (Q[0], -Q[1])
    s_num = add(P, Q)[0] + add(P, Qm)[0]
    p_num = add(P, Q)[0]*add(P, Qm)[0]
    ok = abs(s_num - S(P[0], Q[0])) < 1e-30 and abs(p_num - Pr(P[0], Q[0])) < 1e-30
    P2 = add(P, P)
    P3 = add(P2, P)
    ok &= abs(P2[0] - mult(2, P[0])) < 1e-30 and abs(P3[0] - mult(3, P[0])) < 1e-30
    ok &= abs(add(P2, P2)[0] - mult(4, P[0])) < 1e-25
    return ok


def relation(profile):
    X = {-1: r - t, 0: r, 1: r + t}
    c = dict(zip((-1, 0, 1), profile))
    support = [i for i in (-1, 0, 1) if c[i]]
    if len(support) == 2:
        i, j = support
        expr = mult(c[i], X[i]) - mult(c[j], X[j])
    else:
        expr = mult(c[-1], X[-1])**2 - S(mult(c[0], X[0]), mult(c[1], X[1]))*mult(c[-1], X[-1]) \
            + Pr(mult(c[0], X[0]), mult(c[1], X[1]))
    num = sp.numer(sp.together(expr))
    out = []
    for fac, e in sp.factor_list(sp.expand(num), r, t)[1]:
        d = sp.Poly(fac, r, t).total_degree()
        hom = sp.Poly(sp.expand(sp.Poly(fac, r, t).homogenize(z).as_expr()), r, t, z)
        out.append((hom, d, e))
    return out


def main_components(profile):
    return [(F, d) for F, d, e in relation(profile) if d >= 2]


def legendre_table(p):
    table = bytearray(p)
    for a in range(1, p):
        table[a * a % p] = 1
    return table


def rank_mod_p(F, p):
    import flint
    sq = legendre_table(p)
    Fa = sp.Poly(F.as_expr().subs(z, 1), r, t)
    Fr, Ft = Fa.diff(r), Fa.diff(t)
    hist = [0]*256
    count = 0

    def by_t_power(P):
        """Coefficients of t^j as nmod_polys in r."""
        rows = {}
        for (i, j), c in P.terms():
            rows.setdefault(j, {})[i] = int(c) % p
        deg = P.degree(t)
        return [flint.nmod_poly([rows.get(j, {}).get(i, 0) for i in range(max(rows.get(j, {0: 0})) + 1)], p)
                for j in range(deg + 1)]
    A, Ar, At = by_t_power(Fa), by_t_power(Fr), by_t_power(Ft)
    for rv in range(1, p):
        g = flint.nmod_poly([int(a(rv)) for a in A], p)
        if g.degree() <= 0:
            continue
        for tv, _ in g.roots():
            tv = int(tv)
            vals = [(rv + i*tv + j) % p for i, j in RATIOS]
            if 0 in vals:
                continue
            gr = int(flint.nmod_poly([int(a(rv)) for a in Ar], p)(tv))
            gt = int(flint.nmod_poly([int(a(rv)) for a in At], p)(tv))
            if gr == 0 and gt == 0:
                continue                                 # singular point of the plane model
            inv = pow(rv, -1, p)
            bits = 0
            for k, v in enumerate(vals):
                if not sq[v*inv % p]:
                    bits |= 1 << k
            hist[bits] += 1
            count += 1
    walsh = [0]*256
    for s_ in range(256):
        walsh[s_] = sum(h*(-1 if bin(s_ & v).count("1") & 1 else 1) for v, h in enumerate(hist) if h)
    kernel = [s_ for s_ in range(256) if abs(walsh[s_]) == count]
    assert all((a ^ b) in kernel for a in kernel for b in kernel)
    dim = len(kernel).bit_length() - 1
    off = max(abs(walsh[s_]) for s_ in range(256) if s_ not in kernel)
    return dict(prime=p, points=count, kernel_dim=dim, rank=8 - dim, max_offkernel=off)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "equations":
        print("group-law formulas agree with the chord-tangent law:", check_formulas())
        extra = [tuple(int(c) for c in a) for a in sys.argv[2:]]
        for prof in extra or [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 1, 1), (1, 1, 2), (1, 2, 1), (1, 2, 2),
                              (2, 1, 2), (1, 2, 3), (1, 3, 2), (2, 1, 3)]:
            facs = relation(prof)
            print(json.dumps({"profile": prof,
                              "factors": [(int(d), int(e), str(F.as_expr()) if d <= 1 else f"degree {d}")
                                          for F, d, e in facs]}))
            for F, d, e in facs:
                if d >= 2:
                    print(json.dumps({"profile": prof, "degree": int(d), "F": sp.sstr(F.as_expr())}))
    elif mode == "rank":
        prof = tuple(int(c) for c in sys.argv[2])
        for F, d in main_components(prof):
            for p in map(int, sys.argv[3:] or ["1000003"]):
                print(json.dumps({"profile": prof, "degree": int(d), **rank_mod_p(F, p)}), flush=True)
