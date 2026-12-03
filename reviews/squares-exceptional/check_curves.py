#!/usr/bin/env python3
"""Referee checks for squares/exceptional/REPORT.md, sections 3 and (partly) 2.

Run with a passagemath/Sage Python (needs sage.all__sagemath_singular):
    nice -n 19 python3 check_curves.py > check_curves.out

Independent of the author's classify.py: the quartics are derived from the
collinearity criterion, the critical norms are built from iterated Singular
resultants (not from a hand-written square-root algebra), and the tangent test
is repeated both exactly (resultant norm reduced modulo the curve) and
numerically (relation forms evaluated on tangents at sample points).
"""

from sage.all__sagemath_singular import *  # noqa: F401,F403
from itertools import product as iproduct
from sage.misc.misc_c import prod

# ---------------------------------------------------------------------------
# A. The two quartics from the collinearity criterion (zero relations)
# ---------------------------------------------------------------------------
P3 = PolynomialRing(QQ, "r,t,z")
r, t, z = P3.gens()
idx = (-1, 0, 1)


def collinear(nums, den):
    """Three points of Y^2 = X^3 - X with abscissae n_k/den are collinear
    (for suitable ordinates) iff (s2+1)^2 = 4 s1 s3; cleared by den^4."""
    x1, x2, x3 = nums
    s1, s2, s3 = x1 + x2 + x3, x1 * x2 + x1 * x3 + x2 * x3, x1 * x2 * x3
    return (s2 + den ** 2) ** 2 - 4 * s1 * s3


def phased(nums, phases):
    # [i](X, Y) = (-X, iY): the coefficient i on a mark negates its abscissa
    return [(-1) ** p * n for n, p in zip(nums, phases)]


rows_num = [r + i * t for i in idx]          # over z
cols_num = [r + j * z for j in idx]          # over t
J0 = 3 * r**4 - 6 * r**2 * (t**2 + z**2) - (t**2 - z**2) ** 2
J1 = 5 * r**4 - 2 * r**2 * (t**2 + z**2) + (t**2 - z**2) ** 2

print("A. zero-relation curves for the 16 unit phase pairs (centre phase 1)")
found = {}
for ph_row, ph_col in iproduct([(a, 0, b) for a in (0, 1) for b in (0, 1)], repeat=2):
    fr = collinear(phased(rows_num, ph_row), z)
    fc = collinear(phased(cols_num, ph_col), t)
    g = gcd(fr, fc)
    curves = [f for f, _ in g.factor() if f.degree() > 0
              and f not in (r, t, z) and not (f.degree() == 1 and f in [r + i * t + j * z for i in idx for j in idx])]
    if curves:
        found[(ph_row, ph_col)] = curves
    print("  ", ph_row, ph_col, "common factor:", g.factor())
assert set(found) == {((0, 0, 0), (0, 0, 0)), ((1, 0, 1), (1, 0, 1))}
assert found[((0, 0, 0), (0, 0, 0))] == [J0] or found[((0, 0, 0), (0, 0, 0))] == [-J0]
assert found[((1, 0, 1), (1, 0, 1))] == [J1] or found[((1, 0, 1), (1, 0, 1))] == [-J1]
# The row condition alone equals the column condition alone (symmetry t <-> z)
assert collinear(rows_num, z) == -J0 or collinear(rows_num, z) == J0
assert collinear(cols_num, t) == collinear(rows_num, z).subs({t: z, z: t})
print("  only J0 (phases 1,1,1) and J1 (phases i,1,i) occur; for each, the row")
print("  condition and the column condition are the same quartic (t <-> z symmetric)")

# Singular points of the projective quartics
print("\nB. singular points and integrality")
for name, F in (("J0", J0), ("J1", J1)):
    I = P3.ideal([F] + [F.derivative(v) for v in (r, t, z)])
    pts = I.radical().primary_decomposition()
    print("  ", name, "singular locus components:", [p.gens() for p in pts])
    # check ordinary nodes at [0 : +-1 : 1]: Hessian of the dehomogenised F
    A2 = PolynomialRing(QQ, "R,S")
    R_, S_ = A2.gens()
    for sgn in (1, -1):
        loc = F.subs({r: R_, t: sgn + S_, z: 1})
        loc = A2(loc)
        quad = sum(c * m for c, m in zip(loc.coefficients(), loc.monomials()) if m.degree() == 2)
        lin = sum(c * m for c, m in zip(loc.coefficients(), loc.monomials()) if m.degree() <= 1)
        a, b, c = quad.monomial_coefficient(R_**2), quad.monomial_coefficient(R_ * S_), quad.monomial_coefficient(S_**2)
        print("     node at [0:%d:1]: linear part %s, quadratic part %s, disc %s" % (sgn, lin, quad, b * b - 4 * a * c))
        assert lin == 0 and b * b - 4 * a * c != 0
    assert len(pts) == 2

# Absolute irreducibility, second proof: irreducible over the splitting fields
# of the tangent cones and the points at infinity is implied by the node count;
# also check irreducibility over Q(i, sqrt 3) directly.
K = NumberField(PolynomialRing(QQ, "x")("x^4 - 2*x^2 + 4"), "w")   # Q(i, sqrt3)
PK = PolynomialRing(K, "r,t")
for name, F in (("J0", J0), ("J1", J1)):
    fac = PK(F.subs({z: 1})).factor()
    print("  ", name, "factorisation over Q(i,sqrt3):", [(f.degree(), e) for f, e in fac])
    assert len(fac) == 1 and fac[0][1] == 1

# ---------------------------------------------------------------------------
# C. The relations hold identically on the zero-sum lifts
# ---------------------------------------------------------------------------
print("\nC. identities on the lifts (z = 1)")
Q4 = PolynomialRing(QQ, "r,t,u,w")
r4, t4, u4, w4 = Q4.gens()


def lift_identity(F, xs, slope_sq, num_slope_var):
    """With u^2 = slope_sq (as a relation in u), Y_k = u X_k + v, v = -(s2+1)/(2u),
    check Y_k^2 - X_k^3 + X_k = 0 modulo (F, u^2 - slope_sq) after clearing."""
    x1, x2, x3 = xs
    s2 = x1 * x2 + x1 * x3 + x2 * x3
    ok = True
    for x in xs:
        # (u x + v)^2 - x^3 + x with v = -(s2+1)/(2u); multiply by 4 u^2
        expr = (2 * num_slope_var**2 * x - (s2 + 1)) ** 2 - 4 * num_slope_var**2 * (x**3 - x)
        I = Q4.ideal([F, num_slope_var**2 - slope_sq])
        ok = ok and (expr in I)
    return ok


F0 = Q4(J0.subs({z: 1}).subs({r: r4, t: t4}))
F1 = Q4(J1.subs({z: 1}).subs({r: r4, t: t4}))
# columns live over t; multiply the column abscissae by t: use X = (r+j)/t, so
# work with the field relation w^2 = 3 r / t written as t w^2 = 3 r (clear t).
rowsQ = [r4 - t4, r4, r4 + t4]
print("   J0 rows, u^2 = 3r:", lift_identity(F0, rowsQ, 3 * r4, u4))
print("   J1 rows ([i] on endpoints), u^2 = -r:", lift_identity(F1, [-(r4 - t4), r4, -(r4 + t4)], -r4, u4))
# Columns: X = x/t with x = +-(r+j), slope U = w/t with w^2 = t^2 U^2 = val*r*t.
# 4U^2((UX+V)^2 - X^3 + X), V = -(s2+1)/(2U), multiplied by t^6, equals
# (2 w^2 x - t (s2n + t^2))^2 - 4 w^2 t (x^3 - x t^2), where s2n = t^2 s2.
for name, F, signs, val in (("J0", F0, (1, 1, 1), 3), ("J1", F1, (-1, 1, -1), -1)):
    xs = [s * (r4 + j) for s, j in zip(signs, idx)]
    x1, x2, x3 = xs
    s2n = x1 * x2 + x1 * x3 + x2 * x3
    I = Q4.ideal([F, w4**2 - val * r4 * t4])
    ok = True
    for x in xs:
        expr = (2 * w4**2 * x - t4 * (s2n + t4**2)) ** 2 - 4 * w4**2 * t4 * (x**3 - x * t4**2)
        ok = ok and (expr in I)
    print("   %s columns, (tU)^2 = %d r t: %s" % (name, val, ok))
    assert ok

# Non-squares: r and t have odd valuations on the normalisation (series check)
print("\nD. r, t, rt are not squares on J0 / J1 (local branches)")
for name, F in (("J0", J0), ("J1", J1)):
    # at t = 0 (z=1): F(r,0) has 4 simple roots and dF/dr != 0 there, so t is a
    # local parameter (the curve is even in t) while r is a unit
    f0 = PolynomialRing(QQ, "x")(F.subs({t: 0, z: 1}).subs({r: PolynomialRing(QQ, "x").gen()}))
    print("   ", name, "F(r,0) =", f0, " squarefree:", f0.is_squarefree(), " r=0 root:", f0(0) == 0)
    assert f0.is_squarefree() and f0(0) != 0
    # at the nodes r = 0, t = +-1 the tangent cone has no factor r (computed in B),
    # so r restricted to each branch has a simple zero, while t is a unit.

# ---------------------------------------------------------------------------
# E. Real admissible point on J0; positivity of J1
# ---------------------------------------------------------------------------
print("\nE. real locus")
x = PolynomialRing(QQ, "x").gen()
g = J0.subs({t: 3, z: 1}).subs({r: x})
g = PolynomialRing(QQ, "x")(g)
roots = [a for a in g.roots(RR, multiplicities=False) if a > 4]
print("   J0(4,3,1) =", J0.subs({r: 4, t: 3, z: 1}), " root r > 4:", roots)
rr = roots[0]
cells = sorted(rr + i * 3 + j for i in idx for j in idx)
print("   cells:", [round(c, 4) for c in cells], " min > 0:", min(cells) > 0)
print("   row slope^2 = 3r =", 3 * rr, " column slope^2 = 3r/t =", rr)
# J1 > 0 when r > 1 + t > 0 (z = 1): J1 = r^2 (5 r^2 - 2(t^2+1)) + (t^2-1)^2
assert J1 == r**2 * (5 * r**2 - 2 * (t**2 + z**2)) + (t**2 - z**2) ** 2
print("   J1 = r^2(5r^2 - 2(t^2+z^2)) + (t^2-z^2)^2  (positive for r > t + z > 0)")

# ---------------------------------------------------------------------------
# F. J = 3 mod 144 on primitive boards (residue enumeration)
# ---------------------------------------------------------------------------
print("\nF. J0(m,a,b) mod 144 over residue triples with nine square cells")
sq16 = {(k * k) % 16 for k in range(16)}
sq9 = {(k * k) % 9 for k in range(9)}
vals = set()
count = 0
for m, a, b in iproduct(range(144), repeat=3):
    if m % 2 == 0 and a % 2 == 0 and b % 2 == 0:
        continue
    if m % 3 == 0 and a % 3 == 0 and b % 3 == 0:
        continue
    good = True
    for i in idx:
        for j in idx:
            c = m + i * a + j * b
            if c % 16 not in sq16 or c % 9 not in sq9:
                good = False
                break
        if not good:
            break
    if good:
        count += 1
        vals.add((3 * m**4 - 6 * (a * a + b * b) * m * m - (a * a - b * b) ** 2) % 144)
print("   admissible residue triples:", count, " values of J0 mod 144:", sorted(vals))
assert vals == {3}

# ---------------------------------------------------------------------------
# G. Independent critical norms (iterated resultants) and tangent tests
# ---------------------------------------------------------------------------
print("\nG. critical norms by conjugate products (= iterated resultants)")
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
fibers = {}
for ph_l, ph_r in iproduct(units, repeat=2):
    cl = [(1, p) for p in ph_l]
    cr = [(1, p) for p in ph_r]
    N, out = classify((row_g, col_g), cl, cr)
    fibers[(ph_l, ph_r)] = out["fiber"]
    print("   units %s/%s: deg N = %d, boundary %d lines, other factor degrees %s, fibre curves %s"
          % (ph_l, ph_r, N.degree(), len(out["boundary"]), [d for d, _ in out["other"]], out["fiber"]))
nonempty = {k: v for k, v in fibers.items() if v}
assert set(nonempty) == {((0, 0, 0), (0, 0, 0)), ((1, 0, 1), (1, 0, 1))}
J0a, J1a = A2(J0.subs({z: 1})), A2(J1.subs({z: 1}))
assert [abs_f for abs_f in nonempty[((0, 0, 0), (0, 0, 0))]] in ([J0a], [-J0a])
assert nonempty[((1, 0, 1), (1, 0, 1))] in ([J1a], [-J1a])
print("   -> only J0 and J1, as reported")

for cl, cr in (((1, 4, 5), (2, 3, 5)), ((1, 1, 1), (1, 1, 1))):
    N, out = classify((row_g, col_g), [(c, 0) for c in cl], [(c, 0) for c in cr])
    print("   real %s/%s: other degrees %s, fibre curves %s" % (cl, cr, [d for d, _ in out["other"]], out["fiber"]))

# ---------------------------------------------------------------------------
# H. Numerical tangent test at sample points (independent of the norms)
# ---------------------------------------------------------------------------
print("\nH. numerical tangent test on J0, J1 and on one rejected factor")
CC_ = ComplexField(200)


def numeric_test(F, groups, cl, cr, samples=3):
    """At sample points of F = 0, evaluate both relation forms on the tangent for
    all sign choices of the ordinates; report the minimal |value| per relation."""
    x = PolynomialRing(CC_, "x").gen()
    res = []
    for r0 in (CC_(0.37, 0.11), CC_(1.9, -0.4), CC_(-2.3, 0.7))[:samples]:
        poly = PolynomialRing(CC_, "x")(F(r0, x))
        t0 = poly.roots(multiplicities=False)[0]
        Ft = F.derivative(A2.gen(1))(r0, t0)
        Fr = F.derivative(A2.gen(0))(r0, t0)
        dr, dt = Ft, -Fr
        vals = []
        for group, coeffs in ((groups[0], cl), (groups[1], cr)):
            best = None
            for signs in iproduct((1, -1), repeat=3):
                s = 0
                for (a, ph), k, sg in zip(coeffs, group, signs):
                    i_or_j = idx[k % 3]
                    if k < 3:
                        X = r0 + i_or_j * t0
                        dX = dr + i_or_j * dt
                    else:
                        X = (r0 + i_or_j) / t0
                        dX = dr / t0 - (r0 + i_or_j) * dt / t0**2
                    Y = sg * (X**3 - X).sqrt()
                    s += a * (CC_.gen() if ph else 1) * dX / Y
                best = abs(s) if best is None else min(best, abs(s))
            vals.append(best)
        res.append(vals)
    return res


for name, F, ph in (("J0", J0a, (0, 0, 0)), ("J1", J1a, (1, 0, 1))):
    cl = [(1, p) for p in ph]
    print("   %s with phases %s/%s:" % (name, ph, ph), numeric_test(F, (row_g, col_g), cl, cl))
N, out = classify((row_g, col_g), [(1, 0)] * 3, [(1, 0)] * 3)
big = [f for f, e in A2(N).factor() if f.degree() > 4][0]
print("   rejected factor of degree %d, phases 1,1,1:" % big.degree(),
      [[float(v) for v in vv] for vv in numeric_test(big, (row_g, col_g), [(1, 0)] * 3, [(1, 0)] * 3, samples=2)])
print("\nall assertions passed")
