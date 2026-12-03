"""Symbolic checks of the algebraic identities used in stage0/gap-index/REPORT.md.

Independent of the report's scripts. Run with any Python that has passagemath
(the singular component), for example `sage -python check_identities.py`.
"""

from itertools import combinations, product
import random

from sage.all__sagemath_singular import QQ, PolynomialRing

R = PolynomialRing(QQ, 'P0,P1,P2,Q0,Q1,Q2,T')
P0, P1, P2, Q0, Q1, Q2, T = R.gens()
P, Q = (P0, P1, P2), (Q0, Q1, Q2)
M = {(i, j): P[i] - Q[j] for i in range(3) for j in range(3)}

# 1. h(T) and its coefficients.
h = (T - Q0) * (T - Q1) * (T - Q2) - (T - P0) * (T - P1) * (T - P2)
S = sum(P) - sum(Q)
E2 = (P0 * P1 + P0 * P2 + P1 * P2) - (Q0 * Q1 + Q0 * Q2 + Q1 * Q2)
E3 = P0 * P1 * P2 - Q0 * Q1 * Q2
assert h == S * T**2 - E2 * T + E3
D = E2**2 - 4 * S * E3


def hv(x):
    return h.subs(T=x)


# 2. Claim 3, for an arbitrary quadratic h (generic coefficients).
G = PolynomialRing(QQ, 's,e2,e3,a,b')
s, e2, e3, a, b = G.gens()
hq = lambda x: s * x**2 - e2 * x + e3  # noqa: E731
Lg = hq(a) + hq(b) - s * (a - b)**2
assert Lg**2 - 4 * hq(a) * hq(b) == (e2**2 - 4 * s * e3) * (a - b)**2
print('claim-3 identity (generic quadratic): ok')

# 3. h at the labels is the row / column product of cells.
for i in range(3):
    assert hv(P[i]) == M[i, 0] * M[i, 1] * M[i, 2]
for j in range(3):
    assert hv(Q[j]) == M[0, j] * M[1, j] * M[2, j]
print('h(P_i) = row product, h(Q_j) = column product: ok')

# 4. Opposite axes: L = M_ij * L_ij and L_ij^2 - 4 b e = D.
for i, j in product(range(3), repeat=2):
    G_ = P[i] - Q[j]
    L = hv(P[i]) + hv(Q[j]) - S * G_**2
    bij = M[i, (j + 1) % 3] * M[i, (j + 2) % 3]
    eij = M[(i + 1) % 3, j] * M[(i + 2) % 3, j]
    Lij = bij + eij - S * M[i, j]
    assert L == M[i, j] * Lij
    assert Lij**2 - 4 * bij * eij == D
    # 8. restriction of D to the cell line M_ij = 0 is (b - e)^2
    sub = {P[i]: Q[j]}
    assert D.subs(sub) == ((bij - eij)**2).subs(sub)
print('cell ordinates L_ij, Heron identity L_ij^2-4be=D, contact (b-e)^2: ok')

# 5. Same axis: L^2 - 4 h(a) h(b) = D G^2 and h(a)h(b) = product of the six incident cells.
for labels in (P, Q):
    for x, y in combinations(labels, 2):
        G_ = x - y
        L = hv(x) + hv(y) - S * G_**2
        assert L**2 - 4 * hv(x) * hv(y) == D * G_**2
print('mixed marks: L^2 - 4 h(a) h(b) = D G^2 on all six gaps: ok')

# 6. D agrees with the transversal discriminant (a^3-b^3-c^3)^2 - 4 b^3 c^3 for products of two cells.
cells = list(M)
pairs = [(u, v) for u, v in combinations(cells, 2)]
pt = {g: QQ(random.randint(-50, 50)) for g in (P0, P1, P2, Q0, Q1, Q2)}
Dv = D.subs(pt)
val = {c: M[c].subs(pt) for c in cells}
hits = []
for x, y, z in product(pairs, repeat=3):
    for sx, sy, sz in product((1, -1), repeat=3):
        A3 = sx * val[x[0]] * val[x[1]]
        B3 = sy * val[y[0]] * val[y[1]]
        C3 = sz * val[z[0]] * val[z[1]]
        if (A3 - B3 - C3)**2 - 4 * B3 * C3 == Dv:
            hits.append(((x, sx), (y, sy), (z, sz)))
confirmed = []
for (x, sx), (y, sy), (z, sz) in hits:
    A3 = sx * M[x[0]] * M[x[1]]
    B3 = sy * M[y[0]] * M[y[1]]
    C3 = sz * M[z[0]] * M[z[1]]
    if (A3 - B3 - C3)**2 - 4 * B3 * C3 == D:
        confirmed.append(((x, sx), (y, sy), (z, sz)))
# keep only all-positive-sign presentations, up to swapping b and c
positive = {(x, frozenset((y, z))) for (x, sx), (y, sy), (z, sz) in confirmed if sx == sy == sz == 1}
print('transversal presentations of D with positive cell products:', len(positive))
for x, yz in sorted(positive, key=str):
    print('   a^3 =', x, ' {b^3, c^3} =', sorted(yz))

# 7. Trace-zero quartic formula.
sP, sQ = sum(P), sum(Q)
ys = [p - (2 * sP - sQ) / 3 for p in P] + [q + (sP - 2 * sQ) / 3 for q in Q]
assert sum(ys) == 0
p2 = sum(v**2 for v in ys)
quartic = sum(v**4 for v in ys) - p2**2 / 4
ratio = D / quartic
print('D / (sum y^4 - (sum y^2)^2/4) =', ratio)

# 9-10. Fermat pencil to E: Y^2 = X^3 + 16.
F = PolynomialRing(QQ, 'x,y,A,B')
x, y, A, B = F.gens()
X, Y = -4 * x * y, 4 * (x**3 - y**3)
rel = F.ideal(x**3 + y**3 - 1)  # principal ideal: its generator is a Groebner basis
assert rel.reduce(Y**2 - X**3 - 16) == 0
# pullback of dX/(2Y) along the curve: dy = -x^2/y^2 dx
dX_dx = X.derivative(x) + X.derivative(y) * (-x**2 / y**2)
pull = dX_dx / (2 * Y)  # coefficient of dx
num = (pull * y**2 - QQ(1) / 2).numerator()  # compare with dx/y^2
assert rel.reduce(num) == 0
print('Fermat -> E map lies on Y^2 = X^3+16 and pulls dX/(2Y) back to (1/2) dx/y^2: ok')
C = A + B
Xr, Yr = -4 * A * B, 4 * A * B * (A - B)
assert Yr**2 == Xr**3 + 16 * (A * B * C)**2
print('pencil rational point (-4AB, 4AB(A-B)) on Y^2 = X^3 + 16(ABC)^2: ok')

# 11. Plucker relation for quartets.
for a_, b_, c_, d_ in combinations((P0, P1, P2, Q0, Q1, Q2), 4):
    assert (a_ - b_) * (c_ - d_) + (a_ - d_) * (b_ - c_) == (a_ - c_) * (b_ - d_)
print('Plucker relation T_ab T_cd + T_ad T_bc = T_ac T_bd: ok')

# 13. Transpose-symmetric surface Q_j = c - P_j: the Q-side triangle (P_i, Q_j, Q_j') has
#     (A, B, C) = (C', -A', B') for the P-side triangle (P_j, P_j', Q_i), so its Fermat point is
#     the image of the P-side point under (U, V, W) -> (W, -U, V) (up to cube roots of unity),
#     an automorphism of U^3 + V^3 = W^3.
Rs =PolynomialRing(QQ, 'p0,p1,p2,cc')
p0, p1, p2, cc = Rs.gens()
Ps = (p0, p1, p2)
Qs = tuple(cc - v for v in Ps)
for i in range(3):
    for j, j2 in combinations(range(3), 2):
        A_, B_, C_ = Ps[i] - Qs[j], Qs[j] - Qs[j2], Ps[i] - Qs[j2]
        A1, B1, C1 = Ps[j] - Ps[j2], Ps[j2] - Qs[i], Ps[j] - Qs[i]
        assert (A_, B_, C_) == (C1, -A1, B1)
Uu, Vv, Ww = PolynomialRing(QQ, 'U,V,W').gens()
assert (Ww**3 + (-Uu)**3 - Vv**3) == -(Uu**3 + Vv**3 - Ww**3)
print('transpose-symmetric surface: Q-side gap marks are automorphic images of P-side ones: ok')

# 12. Differential of a Heron-type mark (4u/tau^2, 4L/tau^3), u^3 = U, tau^6 = Bd, U = (L^2-Bd)/4.
H = PolynomialRing(QQ, 'u,tau,L,Bd,dL,dB')
u, tau, Lh, Bd, dL, dB = H.gens()
U = (Lh**2 - Bd) / 4
dU = (2 * Lh * dL - dB) / 4
du = u * dU / (3 * U)
dtau = tau * dB / (6 * Bd)
Xh, Yh = 4 * u / tau**2, 4 * Lh / tau**3
dXh = 4 * du / tau**2 - 8 * u * dtau / tau**3
form = dXh / (2 * Yh)
expected = u * tau / (24 * U * Bd) * (2 * Bd * dL - Lh * dB)
assert (form - expected).numerator() == 0
print('Heron-type pullback dX/(2Y) = u*tau/(24 U B) * (2B dL - L dB): ok')
