#!/usr/bin/env python3
"""Referee check of the sign-symmetry degree bound of PART2 section 4.

For two relations on disjoint triples the deck signs of the two blocks form a
group of order four preserving the wedge divisor; the relative-sign norm is the
norm over the remaining 16 sheets, so its non-boundary part (with multiplicity)
must have degree <= 160/4 = 40.  Code of section G copied from check_curves.py.

    nice -n 19 python3 check_part2_norms.py > check_part2_norms.out   # passagemath Python
"""
from sage.all__sagemath_singular import *  # noqa: F401,F403
from itertools import product as iproduct
from sage.misc.misc_c import prod

idx = (-1, 0, 1)
# ---------------------------------------------------------------------------
# G. Independent critical norms (iterated resultants) and tangent tests
# ---------------------------------------------------------------------------

# block order: the root variables (p, q, P, Q, I) dominate (r, t), so that the
# relations v^2 - S_v have pure-power leading terms and form a Groebner basis
B = PolynomialRing(QQ, "p,q,P,Q,I,r,t", order=TermOrder("degrevlex", 5) + TermOrder("degrevlex", 2))
pb, qb, Pb, Qb, Ib, rb, tb = B.gens()
cells_b = [[rb + i * tb + j for j in idx] for i in idx]
radicands = [prod(cells_b[a]) for a in range(3)] + [tb * prod(cells_b[i][b] for i in range(3)) for b in range(3)]
# d X_k * (normalisation of Y_k): rows (1, i); columns t^2 * (1/t, -(r+j)/t^2)
partials = [(B(1), B(i)) for i in idx] + [(tb, -(rb + j)) for j in idx]


def scaled_form(group, coeffs, pv, qv):
    """R_1 * y0 y1 y2 * sum c_k dX_k / y_k in the relative variables
    pv = y0 y1, qv = y1 y2 (so y0 y2 = pv qv / R_1)."""
    R1 = radicands[group[1]]
    mult = [R1 * qv, pv * qv, R1 * pv]
    fr = sum(c * partials[k][0] * m for c, k, m in zip(coeffs, group, mult))
    ft = sum(c * partials[k][1] * m for c, k, m in zip(coeffs, group, mult))
    return fr, ft


def norm(expr, pairs):
    """Product of expr over the sign changes of the listed square roots
    (Galois conjugates of the multiquadratic algebra), computed step by step:
    for expr = A + B v (reduced, so of degree <= 1 in v) multiply by its
    conjugate A - B v and reduce modulo all relations v^2 = S_v and I^2 = -1.
    This equals Res_v(expr, v^2 - S_v) up to sign.  The norm over I is applied
    last: a^2 + b^2 for expr = a + b I, or just a when b = 0 (the case for every
    coefficient list run here, since conjugating I amounts to sign changes of
    marks)."""
    rels = [v**2 - sq for v, sq in pairs if v != Ib] + [Ib**2 + 1]
    expr = expr.reduce(rels)
    for var, sq in pairs:
        if var == Ib:
            continue
        conj = expr.subs({var: -var})
        expr = (expr * conj).reduce(rels)
        assert expr.degree(var) <= 0
    a = expr.coefficient({Ib: 0})
    b = expr.coefficient({Ib: 1})
    if b == 0:
        return a
    return (a * a + b * b).reduce(rels)


def coeff_to_B(c):
    a, b = c
    return a * (Ib if b else 1)


def critical(groups, cl, cr):
    L, Rg = groups
    ar, at = scaled_form(L, [coeff_to_B(c) for c in cl], pb, qb)
    br, bt = scaled_form(Rg, [coeff_to_B(c) for c in cr], Pb, Qb)
    G = ar * bt - at * br
    pairs = [(pb, radicands[L[0]] * radicands[L[1]]), (qb, radicands[L[1]] * radicands[L[2]]),
             (Pb, radicands[Rg[0]] * radicands[Rg[1]]), (Qb, radicands[Rg[1]] * radicands[Rg[2]]),
             (Ib, B(-1))]
    return norm(G, pairs)


A2 = PolynomialRing(QQ, "r,t")
boundary = [A2(f) for f in [A2.gen(1)] + [A2.gen(0) + i * A2.gen(1) + j for i in idx for j in idx]]


def tangent_vanishes(F, group, coeffs):
    """Exact: norm over relative signs (and i) of the relation form on the
    tangent (F_t, -F_r), reduced modulo F."""
    FB = B(F)
    ar, at = scaled_form(group, [coeff_to_B(c) for c in coeffs], pb, qb)
    expr = ar * FB.derivative(tb) - at * FB.derivative(rb)
    nrm = norm(expr, [(pb, radicands[group[0]] * radicands[group[1]]),
                      (qb, radicands[group[1]] * radicands[group[2]]), (Ib, B(-1))])
    return F.divides(A2(nrm))


def classify(groups, cl, cr):
    N = A2(critical(groups, cl, cr))
    assert N != 0
    out = {"boundary": [], "other": [], "fiber": []}
    for f, e in N.factor():
        if f.degree() == 0:
            continue
        if f.degree() == 1 and any(f == bnd or f == -bnd for bnd in boundary):
            out["boundary"].append((f.degree(), e))
        elif tangent_vanishes(f, groups[0], cl) and tangent_vanishes(f, groups[1], cr):
            out["fiber"].append(f)
        else:
            out["other"].append((f.degree(), e))
    return N, out



row_g, col_g = (0, 1, 2), (3, 4, 5)
units = [(a, 0, b) for a in (0, 1) for b in (0, 1)]
cases = [((1, 0), (1, 0), (1, 0)), ((1, 1), (1, 0), (1, 1))]
tests = [(tuple((1, p) for p in pl), tuple((1, p) for p in pr)) for pl, pr in iproduct(units, repeat=2)]
tests += [(((1, 0), (4, 0), (5, 0)), ((2, 0), (3, 0), (5, 0))), (((1, 0), (2, 0), (2, 0)), ((2, 0), (1, 0), (1, 0)))]
worst = 0
for cl, cr in tests:
    N = A2(critical((row_g, col_g), list(cl), list(cr)))
    nb = 0
    bd = 0
    for f, e in N.factor():
        if f.degree() == 0:
            continue
        if f.degree() == 1 and any(f == b or f == -b for b in boundary):
            bd += e
        else:
            nb += f.degree() * e
    worst = max(worst, nb)
    print("  ", [c for c in cl], [c for c in cr], " total degree", N.degree(), " boundary lines with mult.", bd,
          " non-boundary degree with mult.", nb)
print("max non-boundary degree:", worst, " (bound 40)")
assert worst <= 40
