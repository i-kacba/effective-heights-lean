"""Referee checks for the claim s0 = 2 for the six-mark surface T in E^6 (squares problem).

Run with a passagemath/Sage Python (needs sage.all__sagemath_singular and __pari):
    nice -n 19 python -I check_index.py

Checks, all in exact arithmetic:
  A. the board normal form and the axis dictionary (normalized abscissae and radicands);
  B. the six (and, as a remark, eight) radicands are independent modulo squares in C(r,t),
     so the cover is (Z/2)^6-Galois of degree 64 with independent sign characters;
  C. all 15 (resp. 28) pair Jacobians d(X_k, X_l)/d(r, t) are non-zero;
  D. the 15 pair characters eps_k * eps_l are distinct and non-trivial;
  E. an exact pointwise dominance certificate at explicit rational points (r0, t0):
     if the six radicand values are independent in Q(i)^*/Q(i)^*2, the 15 numbers
     sqrt(R_k R_l) are Q(i)-linearly independent, so for EVERY Gaussian 2x6 matrix of
     rank two the differential of (r,t) -> phi(marks) has non-zero determinant at all
     64 points above (r0, t0).  One such point already proves dominance of every phi;
  F. the boundary lines L_ij = 0 carry two constant 2-torsion coordinates, hence lie in
     the anomalous locus at index 2 (they are non-physical).
"""
from itertools import combinations, product


from sage.all__sagemath_singular import *  # noqa: F401,F403
from sage.all__sagemath_pari import *  # noqa: F401,F403
import random as pyrandom

R = PolynomialRing(QQ, ["r", "t", "m", "a", "b"])
r, t, m, a, b = R.gens()
I3 = (-1, 0, 1)

# ---------------------------------------------------------------- A. dictionary
board = matrix(R, [[m + a, m - a - b, m + b],
                   [m - a + b, m, m + a - b],
                   [m - b, m + a + b, m - a]])
lines = [list(board.row(k)) for k in range(3)] + [list(board.column(k)) for k in range(3)]
lines += [[board[k, k] for k in range(3)], [board[k, 2 - k] for k in range(3)]]
assert all(sum(L) == 3 * m for L in lines), "magic sums"
H = sorted([m + i * a + j * b for i in I3 for j in I3], key=str)
assert sorted(board.list(), key=str) == H, "entries are m + i a + j b"
# rows of H: centre M = m + i a, step b; physical curve y^2 = x^3 - b^2 x at x = M
for i in I3:
    M = m + i * a
    assert M * (M - b) * (M + b) == prod(m + i * a + j * b for j in I3)
# columns of H: centre m + j b, step a
for j in I3:
    M = m + j * b
    assert M * (M - a) * (M + a) == prod(m + i * a + j * b for i in I3)
print("A. board: 8 magic sums, entries m+ia+jb, axis radicands = products of cells: OK")

# ---------------------------------------------------------------- normalized marks
F = FractionField(PolynomialRing(QQ, ["r", "t"]))
rr, tt = F.gens()
Rpoly = F.ring()
L = {(i, j): rr + i * tt + j for i in I3 for j in I3}
rows = [rr + i * tt for i in I3]                     # (m + i a)/b with r = m/b, t = a/b
cols = [(rr + j) / tt for j in I3]                   # (m + j b)/a
diag = [rr / (tt + 1), rr / (tt - 1)]                # steps a+b and a-b (eight-mark model)
names6 = ["R-1", "R0", "R+1", "C-1", "C0", "C+1"]
X6 = rows + cols
X8 = X6 + diag
names8 = names6 + ["D+", "D-"]

# normalization check: X = x/D, Y = y/D^(3/2) maps y^2 = x^3 - D^2 x to Y^2 = X^3 - X
for i, X in zip(I3, rows):
    assert X == (rr + i * tt)  # = (m + i a)/b
for j, X in zip(I3, cols):
    assert X * tt == rr + j     # = (m + j b)/a, divided through by b
rad6 = [X**3 - X for X in X6]
for i, Rd in zip(I3, rad6[:3]):
    assert Rd == prod(L[(i, j)] for j in I3)
for j, Rd in zip(I3, rad6[3:]):
    assert Rd == prod(L[(i, j)] for i in I3) / tt**3
print("A. normalized abscissae r+it, (r+j)/t; radicands prod_j L_ij and t^-3 prod_i L_ij: OK")


# ---------------------------------------------------------------- B. square classes
def exponent_matrix(rads):
    """Rows: radicands. Columns: irreducible factors over Q. Entries: valuations."""
    facs = []
    rowsv = []
    for Rd in rads:
        num, den = Rpoly(Rd.numerator()), Rpoly(Rd.denominator())
        v = {}
        for f, e in num.factor():
            v[f] = v.get(f, 0) + e
        for f, e in den.factor():
            v[f] = v.get(f, 0) - e
        for f in v:
            if f not in facs:
                facs.append(f)
        rowsv.append(v)
    Mx = matrix(ZZ, [[v.get(f, 0) for f in facs] for v in rowsv])
    return facs, Mx


for label, X in (("six", X6), ("eight", X8)):
    rads = [Y**3 - Y for Y in X]
    facs, Mx = exponent_matrix(rads)
    assert all(f.total_degree() == 1 for f in facs), "all prime factors linear (absolutely irreducible)"
    rk = Mx.change_ring(GF(2)).rank()
    print(f"B. {label}-mark radicands: {len(facs)} distinct linear prime factors, "
          f"rank mod 2 of exponent matrix = {rk} (need {len(X)})")
    assert rk == len(X)

# ---------------------------------------------------------------- C. pair Jacobians
def jac(X1, X2):
    return X1.derivative(rr) * X2.derivative(tt) - X1.derivative(tt) * X2.derivative(rr)


for label, X, nm in (("six", X6, names6), ("eight", X8, names8)):
    nz = 0
    for k, l in combinations(range(len(X)), 2):
        J = jac(X[k], X[l])
        assert J != 0, (nm[k], nm[l])
        nz += 1
        if label == "six" and (k, l) in [(0, 1), (3, 4), (0, 3), (1, 5)]:
            print(f"   J({nm[k]},{nm[l]}) = {factor(J.numerator())} / {factor(J.denominator())}")
    print(f"C. {label}-mark: all {nz} pair Jacobians non-zero")

# ---------------------------------------------------------------- D. pair characters
facs, Mx = exponent_matrix(rad6)
M2 = Mx.change_ring(GF(2))
pairs = list(combinations(range(6), 2))
vecs = {p: M2.row(p[0]) + M2.row(p[1]) for p in pairs}
assert all(v != 0 for v in vecs.values())
assert len({tuple(v) for v in vecs.values()}) == 15
print("D. the 15 pair characters eps_k*eps_l are non-trivial and pairwise distinct")


# ---------------------------------------------------------------- E. exact pointwise certificate
K = QuadraticField(-1, "i")
OK_ = K.ring_of_integers()


def gauss_class(q):
    """Class of a non-zero rational q in Q(i)^*/Q(i)^*2 as a dict prime -> parity,
    plus the parity of the unit part (generator i)."""
    q = QQ(q)
    cls = {}
    unit = K(1)
    for part, sgn in ((q.numerator(), 1), (q.denominator(), -1)):
        fa = K.ideal(part).factor()
        x = K(part)
        for P, e in fa:
            g = P.gens_reduced()[0]
            cls[g] = (cls.get(g, 0) + e) % 2
            x = x / g**e
        unit = unit * (x if sgn == 1 else 1 / x)
    # unit is a power of i; i is a non-square, -1 = i^2 is a square
    upar = 0 if unit in (K(1), K(-1)) else 1
    return cls, upar


def independent_mod_squares(vals):
    clss = [gauss_class(v) for v in vals]
    keys = sorted({g for c, _ in clss for g in c}, key=str)
    Mx = matrix(GF(2), [[c.get(g, 0) for g in keys] + [u] for c, u in clss])
    return Mx.rank() == len(vals)


def certificate(r0, t0):
    sub = {rr: r0, tt: t0}
    vals = [Rd.subs(sub) for Rd in rad6]
    if any(v == 0 for v in vals):
        return None
    Js = [jac(X6[k], X6[l]).subs(sub) for k, l in pairs]
    if any(J == 0 for J in Js):
        return None
    return independent_mod_squares(vals), vals


# sanity of the square-class map: -1 is a square in Q(i), 2 = -i(1+i)^2 is not, 2 ~ i
assert all(not any(c.values()) and u == 0 for c, u in (gauss_class(-1), gauss_class(4), gauss_class(-9 / 25)))
assert gauss_class(2)[1] == 1 and all(v == 0 for v in gauss_class(2)[0].values())
assert not independent_mod_squares([2, -8]) and independent_mod_squares([2, 3, 5, 7 * 11]) \
    and not independent_mod_squares([2, 3, 5, 6 * 5])
assert not independent_mod_squares([3, 5, 15])

pyrandom.seed(20261203)
found = []
tries = 0
while len(found) < 5 and tries < 500:
    tries += 1
    r0 = QQ(pyrandom.randint(-60, 60)) / pyrandom.randint(1, 40)
    t0 = QQ(pyrandom.randint(-60, 60)) / pyrandom.randint(1, 40)
    if t0 == 0:
        continue
    c = certificate(r0, t0)
    if c and c[0]:
        found.append((r0, t0))
print(f"E. exact certificate: {len(found)} rational points (of {tries} tried) where the six radicand values are")
print("   independent in Q(i)^*/Q(i)^*2, e.g.", ", ".join(f"(r,t)=({p},{q})" for p, q in found[:3]))
print("   => at each of the 64 points above them, det d(phi o marks)/d(r,t) =")
print("      sum_{k<l} minor_kl(phi) J_kl/(4 R_k R_l) sqrt(R_k R_l) != 0 for every rank-2 phi in M_2x6(Z[i]).")
assert found
# Contrast: the archive's example point r=5, t=3 (cells 1..9) has dependent classes
c53 = certificate(QQ(5), QQ(3))
print(f"   (r,t)=(5,3) [cells 1..9]: radicands {c53[1]}, independent mod Q(i)-squares: {c53[0]}"
      " (fails: R-1 = C+1 = 6, so this special point is not a certificate; irrelevant for genericity)")

# ---------------------------------------------------------------- F. boundary anomalous curves
two_torsion_x = {0, 1, -1}
for (i, j), Lij in L.items():
    # on L_ij = 0: r = -j - i t
    sub_r = -j - i * tt
    Xi = rows[I3.index(i)].subs({rr: sub_r})
    Xj = cols[I3.index(j)].subs({rr: sub_r})
    assert Xi in two_torsion_x and Xj in two_torsion_x, (i, j, Xi, Xj)
print("F. on each of the 9 lines L_ij = 0 (a zero cell) row i and column j are constant 2-torsion:")
print("   these curves lie in cosets of codimension 2, so they are anomalous at index 2 (non-physical).")
print("ALL CHECKS PASSED")
