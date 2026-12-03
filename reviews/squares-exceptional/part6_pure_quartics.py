#!/usr/bin/env python3
"""Independent re-enumeration of PART6 §1 (pure-block quartics), with no symmetry reduction.

    nice -n 19 python3 part6_pure_quartics.py START STOP > part6_pure_quartics_K.out   (sympy, python-flint)

Shares no code with quartic_linear_gluing.py / pure_quartic_gluing.py / quartic_sign_orbits.py; the sign
classes, gauge and value equations come from this folder's part5_quartic_screen.py.

Definitions.  An integral quartic F whose nine cell restrictions are squares gives quadratics q_k on the
cell lines L_k = {r = -i t - j z} (coordinates (t, z)) with F(-i t - j z, t, z) = q_k(t, z)^2.  By the
restriction sequence (H^1(P^2, O(-5)) = 0) a tuple (q_k^2) comes from a quartic iff it is compatible at
every crossing in the local ring of the union of lines:
  * value:   q_k(P)^2 equal for the lines through P  ->  q_k(P) = s_k q_a(P)   (signs = the 2^20 classes);
  * first order at a triple crossing P (lines a < b < c): a linear form lambda = dF_P on C^3 restricts
    correctly to the three planes.  We derive this condition here directly in C^3: with w = (1,0), or
    (0,1) when z_P = 0, put u_k = X_k(w) where X_k(t, z) = (-i_k t - j_k z, t, z), solve
    u_c = alpha u_a + beta u_b + gamma P, and use lambda(u_k) = 2 q_k(P) Dq_k(P).w, lambda(P) = 4 q_a(P)^2.
    This gives q_a(P) * ell_P(q) = 0 with ell_P(q) = s_c Dq_c.w - alpha Dq_a.w - beta s_b Dq_b.w
    - 2 gamma q_a(P)  (a different but equivalent form of the author's condition);
  * higher order: no condition (binary forms of degree >= 2 interpolate any values on 3 directions).
Procedure for every one of the 2^20 classes (no orbit representatives): modular rank of the value
system (prime 998244353); exact kernel; >3 forced zero crossings or a forced vanishing q_k exclude
(non-integral); depth-first split q_a(P) = 0 | ell_P = 0 over the eight triple crossings; at every leaf
reconstruct F from the squares by an exact inverse of the restriction map, CHECK all 45 restriction
coefficients (this tests the gluing conditions), and factor F (one-dimensional leaves) or test the
generic member of the family (higher-dimensional leaves).  Orbit counts are taken by canonical minimal
representatives under the eight plane symmetries, to compare with the author's 131,976 / 96,168.
"""
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import product

import sympy as sp
from flint import fmpz_mat, nmod_mat

import part5_quartic_screen as S

r, t, z = sp.symbols("r t z")
TERMS = [(a, b, 4 - a - b) for a in range(4, -1, -1) for b in range(4 - a, -1, -1)]


def restriction_inverse():
    """Exact left inverse of F -> (restrictions to the nine cell lines), from 15 independent rows."""
    rows = []
    for (i, j) in S.CELLS:
        for k in range(5):           # coefficient of t^(4-k) z^k
            row = []
            for a, b, c in TERMS:
                poly = sp.Poly(sp.expand((-i*t - j*z)**a * t**b * z**c), t, z)
                row.append(poly.coeff_monomial(t**(4 - k) * z**k))
            rows.append(row)
    M = sp.Matrix(rows)
    assert M.rank() == 15
    chosen = []
    for n in range(45):
        if sp.Matrix([rows[m] for m in chosen + [n]]).rank() == len(chosen) + 1:
            chosen.append(n)
        if len(chosen) == 15:
            break
    inv = sp.Matrix([rows[m] for m in chosen]).inv()
    return M, chosen, inv


def squares_vector(q):
    """Coefficients of q_k^2 (t^4 .. z^4) for the nine lines, q a list of 27 entries (sympy or int)."""
    out = []
    for k in range(9):
        a, b, c = q[3*k:3*k + 3]
        out += [a*a, 2*a*b, b*b + 2*a*c, 2*b*c, c*c]
    return out


def triple_conditions(pts):
    """For each triple crossing: (P, a, b, c, w, alpha, beta, gamma)."""
    out = []
    for P, lines in pts.items():
        if len(lines) != 3:
            continue
        a, b, c = lines
        rP, tP, zP = P
        w = (1, 0) if zP != 0 else (0, 1)
        def u(k):
            i, j = S.CELLS[k]
            return sp.Matrix([-i*w[0] - j*w[1], w[0], w[1]])
        A = sp.Matrix.hstack(u(a), u(b), sp.Matrix([sp.Rational(x) for x in P]))
        assert A.det() != 0
        alpha, beta, gamma = A.solve(u(c))
        out.append((P, a, b, c, w, alpha, beta, gamma))
    return out


def value_functional(k, P):
    _, tP, zP = P
    v = [0]*27
    v[3*k:3*k + 3] = [tP*tP, tP*zP, zP*zP]
    return v


def grad_functional(k, P, w):
    _, tP, zP = P
    v = [0]*27
    # q = A t^2 + B t z + C z^2:  Dq.w = (2 A t + B z) w0 + (B t + 2 C z) w1
    v[3*k:3*k + 3] = [2*tP*w[0], zP*w[0] + tP*w[1], 2*zP*w[1]]
    return v


def apply(f, vec):
    return sum(Fraction(x)*y for x, y in zip(f, vec) if x)


def restrict(basis, f):
    """Subspace of span(basis) on which the functional f vanishes (exact)."""
    vals = [apply(f, v) for v in basis]
    piv = next(n for n, x in enumerate(vals) if x)
    ref = basis[piv]
    out = []
    for n, v in enumerate(basis):
        if n != piv:
            out.append([vals[piv]*y - vals[n]*x for x, y in zip(ref, v)])
    return out


def setup():
    pts = S.crossings()
    inc = S.incidences(pts)
    Gb = S.echelon_high(S.gauge(pts, inc))
    free = [n for n in range(28) if n not in Gb]
    R = S.rows(inc)
    # the eight symmetries as linear maps on 20-bit masks
    maps = []
    for swap, st, sz in product((False, True), (1, -1), (1, -1)):
        def img_point(P):
            rr, tt, zz = P
            t2, z2 = (zz, tt) if swap else (tt, zz)
            Q = (rr, st*t2, sz*z2)
            g = next(x for x in Q if x)
            return tuple(x / g for x in Q)
        def img_line(k):
            i, j = S.CELLS[k]
            i2, j2 = (j, i) if swap else (i, j)
            return S.CELLS.index((st*i2, sz*j2))
        def image_inc(n):
            P, k0, km = inc[n]
            Q = img_point(P)
            s_ = {img_line(k): int(k == km) for k in pts[P]}
            v = 0
            for m, (R_, c0, cm) in enumerate(inc):
                if R_ == Q and s_[c0] ^ s_[cm]:
                    v ^= 1 << m
            return v
        def reduce(v):
            for h in sorted(Gb, reverse=True):
                if v >> h & 1:
                    v ^= Gb[h]
            return v
        imgs = []
        for n, f in enumerate(free):
            v = reduce(image_inc(f))
            imgs.append(sum(1 << m for m, g in enumerate(free) if v >> g & 1))
        lo = [0]
        for col in imgs[:10]:
            lo += [x ^ col for x in lo]
        hi = [0]
        for col in imgs[10:]:
            hi += [x ^ col for x in hi]
        maps.append((lo, hi))
    return pts, inc, free, R, maps


def main(start, stop):
    pts, inc, free, R, maps = setup()
    M45, chosen, inv = restriction_inverse()
    triples = triple_conditions(pts)
    counts = Counter()
    found = Counter()
    families = []
    for mask in range(start, stop):
        canon = min(lo[mask & 1023] ^ hi[mask >> 10] for lo, hi in maps)
        is_rep = canon == mask
        counts["orbit representatives"] += is_rep
        signs = 0
        for n, f in enumerate(free):
            if mask >> n & 1:
                signs |= 1 << f
        rows = [R[n][1] if signs >> n & 1 else R[n][0] for n in range(28)]
        if nmod_mat(rows, S.PRIME).rank() == 27:
            counts["full value rank"] += 1
            counts["orbit representatives with full value rank"] += is_rep
            continue
        K, nul = fmpz_mat(rows).nullspace()
        basis = [[int(K[i, j]) for i in range(27)] for j in range(nul)]
        if not basis:
            counts["zero kernel"] += 1
            continue
        if any(all(not any(v[3*k:3*k + 3]) for v in basis) for k in range(9)):
            counts["forced vanishing q_k (cell-line factor)"] += 1
            continue
        forced = sum(all(apply(value_functional(lines[0], P), v) == 0 for v in basis)
                     for P, lines in pts.items())
        if forced > 3:
            counts["more than three forced zero crossings"] += 1
            continue
        sgn = {}
        for n, (P, k0, km) in enumerate(inc):
            sgn[(P, km)] = -1 if signs >> n & 1 else 1
        leaves = []

        def dfs(B, depth):
            if not B:
                return
            if depth == len(triples):
                leaves.append(B)
                return
            P, a, b, c, w, al, be, ga = triples[depth]
            val = value_functional(a, P)
            ell = [sgn[(P, c)]*x for x in grad_functional(c, P, w)]
            ga_ = grad_functional(a, P, w)
            gb_ = grad_functional(b, P, w)
            ell = [e - al*x - be*sgn[(P, b)]*y - 2*ga*v
                   for e, x, y, v in zip(ell, ga_, gb_, val)]
            v0 = [apply(val, v) for v in B]
            e0 = [apply(ell, v) for v in B]
            if not any(v0) or not any(e0):
                dfs(B, depth + 1)
                return
            dfs(restrict(B, val), depth + 1)
            dfs(restrict(B, ell), depth + 1)
        dfs([[Fraction(x) for x in v] for v in basis], 0)
        for B in leaves:
            counts[f"leaves of dimension {len(B)}"] += 1
            lam = sp.symbols(f"l0:{len(B)}")
            q = [sum(sp.Rational(v[i]) * l for v, l in zip(B, lam)) for i in range(27)]
            sq = [sp.expand(x) for x in squares_vector(q)]
            coeffs = inv * sp.Matrix([sq[m] for m in chosen])
            check = M45 * coeffs - sp.Matrix(sq)
            assert all(sp.expand(x) == 0 for x in check), "gluing conditions do not reconstruct a quartic"
            F = sp.expand(sum(cf*r**a*t**b*z**c for cf, (a, b, c) in zip(coeffs, TERMS)))
            if F == 0:
                counts["zero quartic"] += 1
                continue
            if len(B) == 1:
                F = sp.Poly(F.subs(lam[0], 1), r, t, z)
                F = sp.Poly(F.as_expr() / F.LC(), r, t, z)
                facs = sp.factor_list(F.as_expr())[1]
                if len(facs) == 1 and facs[0][1] == 1:
                    found[sp.sstr(F.as_expr())] += 1
                else:
                    counts["reducible over Q"] += 1
            else:
                facs = sp.factor_list(F, r, t, z, *lam)[1]
                rtz = [(f, e) for f, e in facs if sp.Poly(f, r, t, z).total_degree() > 0]
                if len(rtz) == 1 and rtz[0][1] == 1 and sp.Poly(rtz[0][0], r, t, z).total_degree() == 4:
                    families.append((mask, len(B), sp.sstr(F)))
                    counts["family with irreducible generic member"] += 1
                else:
                    counts["family with reducible generic member"] += 1
    print(json.dumps({"range": [start, stop], "counts": counts,
                      "irreducible_quartics": found, "families": families}), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
