"""Referee checks for classical/explicit-habegger/PART3.md (own code, independent of mixed_sections.py).

A. Packet pair formulas of PART3 section 1 and the logarithmic differential identity.
B. The selected lattice (2): Cayley exponents (3), F(1/z) = 1/F(z), the two equations (4) and their gcd over Q;
   an independent elimination in the three readings a = w(U), b = w(V'), c = w(U-V') (Singular, over Q).
C. Boundary of the identity fibre: own enumeration of E_0[6]^2 at a different good prime, own toric-closure test.
D. The 81 boundary target rows u, ||u||^2, S_* = 1908, K = 44; the Hermitian list identity sum nu^* nu = ||u||^2 I.
E. Singular values of Phi and the selection window; the monomial examples a^(6), a^(7) and their fixed frames.
F. Section 4 arithmetic: degree 52,488 ||a||^2, chord and doubling triples and their coefficient norms.
Run: python part3_checks.py   (needs sympy; Singular via env SINGULAR or on PATH)
"""
import os
import subprocess
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, comb

from sympy import (symbols, simplify, expand, together, gcd as sgcd, factor, Poly, Matrix, sqrt,
                   Rational, cancel)

SING = os.environ.get("SINGULAR", "Singular")

# ---------------- A ---------------------------------------------------------------------------
a, b, c = symbols("a b c")
xa, ya = 4*b*c, 4*(a**3 - b**3 - c**3)
xb, yb = 4*c*a, 4*(b**3 - c**3 - a**3)
S, J = a + b, a*a + a*b + b*b
lam = (yb - ya)/(xb - xa)
x3 = lam**2 - xa - xb
y3 = lam*(xa - x3) - ya
assert simplify(x3 - 4*(J**2/c**2 - c*S)) == 0
assert simplify(y3 - (8*J**3/c**3 - 8*S**3 - 4*(a**3 + b**3 - c**3))) == 0
lam_m = (-yb - ya)/(xb - xa)                       # P_a - P_b = P_a + (x_b, -y_b)
xm = lam_m**2 - xa - xb
ym = lam_m*(xa - xm) - ya
assert simplify(xm - (4*c**4/(a - b)**2 - 4*c*S)) == 0
assert simplify(ym - (2*c**2/(a - b)*(4*b*c - xm) - ya)) == 0
print("A. x(Pa+Pb), y(Pa+Pb), x(Pa-Pb), y(Pa-Pb) as displayed: ok")
x, y, w = symbols("x y w")
yw = 4*(w + 1)/(w - 1)                             # w = (y+4)/(y-4)
dy_dw = yw.diff(w)
xw3 = yw**2 - 16
# dy/(3x^2) = -(x/24) dlog w  <=>  dy/dw * w * 24 = -3 x^3  (multiply by 3 x^2 w)
assert simplify(dy_dw*w*24 + 3*xw3) == 0
print("   dy/(3x^2) = -(x/24) dlog w: ok")

# ---------------- B ---------------------------------------------------------------------------
WEIGHTS = [(2, -2), (2, -2), (2, 0), (1, -1), (0, -2), (1, 0), (0, 2), (-2, 0), (0, 1)]   # packet order
ROWS = [(0, 1, 2), (3, 4, 5), (6, 7, 8)]
COLS = [(0, 3, 6), (1, 4, 7), (2, 5, 8)]
PACKETS = ROWS + COLS
# readings: w(kZ) for Z in {U, V', U-V'}; marks are +-Z or +-2Z
def mark_type(m):
    u, v = m
    for base, k in (((1, 0), 1), ((0, 1), 1), ((1, -1), 1), ((1, 0), 2), ((0, 1), 2), ((1, -1), 2)):
        for sgn in (1, -1):
            if (sgn*k*base[0], sgn*k*base[1]) == (u, v):
                return base, k, sgn
    raise ValueError(m)
q = symbols("q")
z = symbols("z")
Fz = (2*z - 1)**3/(z*(2 - z)**3)
assert simplify(Fz.subs(z, 1/z) - 1/Fz) == 0
exps = [1, 1, -2, -4, -3, 7, 3, 2, -5]
assert all(sum(exps[i] for i in P) == 0 for P in PACKETS)
# consistency with the marks: equal marks equal exponents, opposite marks opposite exponents
for i, j in combinations(range(9), 2):
    if WEIGHTS[i] == WEIGHTS[j]:
        assert exps[i] == exps[j]
    if WEIGHTS[i] == (-WEIGHTS[j][0], -WEIGHTS[j][1]):
        assert exps[i] == -exps[j]
# uniqueness: the exponent pattern forced by the equal/opposite pairs and the six packets, normalised by e0 = 1
E = symbols("e0:9")
eqs = [sum(E[i] for i in P) for P in PACKETS]
for i, j in combinations(range(9), 2):
    if WEIGHTS[i] == WEIGHTS[j]:
        eqs.append(E[i] - E[j])
    if WEIGHTS[i] == (-WEIGHTS[j][0], -WEIGHTS[j][1]):
        eqs.append(E[i] + E[j])
eqs.append(E[0] - 1)
from sympy import linsolve
sol = linsolve(eqs, E)
assert list(sol) == [tuple(exps)], sol
print("B. readings forced by packets and the equal/opposite pattern: w =", ["q^%d" % e for e in exps])
f4 = expand((2*q**4 - 1)**3 - q**3*(2 - q**4)**3)
f7 = expand((2*q**7 - 1)**3 - q**5*(2 - q**7)**3)
# the equations F(q^4) = q^-1 (from 2(U-V') with w(U-V') = q^-4 and F(1/z) = 1/F(z)) and F(q^7) = q^-2
assert simplify((Fz.subs(z, q**4) - 1/q)*q**4*(2 - q**4)**3 - f4) == 0
assert simplify((Fz.subs(z, q**7) - q**-2)*q**7*(2 - q**7)**3 - f7) == 0
assert Poly(f4, q).LC() == 1 and Poly(f7, q).LC() == 1
print("   (4): monic of degrees", Poly(f4, q).degree(), Poly(f7, q).degree(), "; gcd over Q =", factor(sgcd(f4, f7)))
assert expand(sgcd(f4, f7) - (q - 1)) == 0

singular_script = """
ring r = 0,(a,b,c,A,B,C),dp;
ideal I =
  A*a*(2-a)^3 - (2*a-1)^3, B*b*(2-b)^3 - (2*b-1)^3, C*c*(2-c)^3 - (2*c-1)^3,
  C^2*A - 1,        // row 0: w0 w1 w2 = F(c) F(c) F(a)
  c*a - B,          // row 1: w3 w4 w5 = c * F(b)^-1 * a
  B*b - A,          // row 2: w6 w7 w8 = F(b) * F(a)^-1 * b
  C*c*B - 1,        // col 0: w0 w3 w6 = F(c) c F(b)
  C - B*A,          // col 1: w1 w4 w7 = F(c) F(b)^-1 F(a)^-1
  A*a*b - 1;        // col 2: w2 w5 w8 = F(a) a b
LIB "elim.lib";
I = sat(I, a*b*c*A*B*C);
ideal R = radical(I);
R = std(R);
print("DIM " + string(dim(R)) + " VDIM " + string(vdim(R)));
print(R);
quit;
"""
LIBPRIM = 'LIB "primdec.lib";\n'
out = subprocess.run([SING, "-q"], input=LIBPRIM + singular_script, capture_output=True, text=True, timeout=1200).stdout
print("   independent elimination in (w(U), w(V'), w(U-V')) on the torus chart (Singular, radical):")
print("   " + " ".join(l.strip() for l in out.splitlines() if l.strip() and not l.startswith("//")))
assert "DIM 0 VDIM 1" in out

# ---------------- C ---------------------------------------------------------------------------
def ec_points(p):
    pts = [None]
    sq = {}
    for yy in range(p):
        sq.setdefault(yy*yy % p, []).append(yy)
    for xx in range(p):
        for yy in sq.get((xx**3 + 16) % p, []):
            pts.append((xx, yy))
    return pts
def ec_add(P, Q, p):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if x1 == x2: l = 3*x1*x1*pow(2*y1, -1, p) % p
    else: l = (y2 - y1)*pow(x2 - x1, -1, p) % p
    x3_ = (l*l - x1 - x2) % p
    return (x3_, (l*(x1 - x3_) - y1) % p)
def ec_mul(k, P, p):
    if k < 0:
        k, P = -k, (None if P is None else (P[0], -P[1] % p))
    R = None
    for _ in range(k): R = ec_add(R, P, p)
    return R
def reading(P, p):
    if P is None: return "one"
    if P[1] == 4 % p: return "inf"
    if P[1] == (-4) % p: return "zero"
    return (P[1] + 4)*pow(P[1] - 4, -1, p) % p
EDGE = [(i // 3, 3 + i % 3) for i in range(9)]            # packet row vertex, packet column vertex
def in_closure(rd, p):
    flex = [i for i in range(9) if rd[i] in ("zero", "inf")]
    # orient: zero edges row->col, inf edges col->row; each flex edge must lie on a directed cycle in the flex graph
    adj = {v: [] for v in range(6)}
    for i in flex:
        r_, c_ = EDGE[i]
        if rd[i] == "zero": adj[r_].append(c_)
        else: adj[c_].append(r_)
    def reach(s):
        seen, st = {s}, [s]
        while st:
            u = st.pop()
            for v in adj[u]:
                if v not in seen: seen.add(v); st.append(v)
        return seen
    for i in flex:
        r_, c_ = EDGE[i]
        u, v = (r_, c_) if rd[i] == "zero" else (c_, r_)
        if u not in reach(v): return False
    # contracted vertex equations for the finite nonzero readings
    comp = list(range(6))
    def f(u):
        while comp[u] != u: u = comp[u]
        return u
    for i in flex:
        r_, c_ = EDGE[i]; comp[f(r_)] = f(c_)
    tot = {}
    for i in range(9):
        if i in flex: continue
        val = 1 if rd[i] == "one" else rd[i]
        r_, c_ = EDGE[i]
        tot[f(r_)] = tot.get(f(r_), 1)*val % p
        tot[f(c_)] = tot.get(f(c_), 1)*pow(val, -1, p) % p
    return all(v == 1 for v in tot.values())
chosen = None
for p in range(37, 400):
    if all(p % d for d in range(2, isqrt(p) + 1)) and p % 3 == 1 and p != 31:
        tors = [P for P in ec_points(p) if ec_mul(6, P, p) is None]
        if len(tors) == 36:
            chosen = (p, tors)
            break
p, tors = chosen
surv = []
for U_, V_ in product(tors, repeat=2):
    marks = [ec_add(ec_mul(m1, U_, p), ec_mul(m2, V_, p), p) for m1, m2 in WEIGHTS]
    rd = [reading(P, p) for P in marks]
    if in_closure(rd, p):
        surv.append((U_, V_))
print(f"C. E_0[6] is rational over F_{p} (36 points killed by 6); pairs (U,V') passing the toric closure test:")
print("  ", surv)
T = (0, 4 % p); mT = (0, (-4) % p)
assert sorted(surv, key=str) == sorted([(None, None), (T, mT), (mT, T)], key=str)

# ---------------- D ---------------------------------------------------------------------------
# Eisenstein integers as (re, om) pairs
def emul(x_, y_): return (x_[0]*y_[0] - x_[1]*y_[1], x_[0]*y_[1] + x_[1]*y_[0] - x_[1]*y_[1])
def eadd(x_, y_): return (x_[0] + y_[0], x_[1] + y_[1])
def eneg(x_): return (-x_[0], -x_[1])
def econj(x_): return (x_[0] - x_[1], -x_[1])
def enorm(x_): return x_[0]**2 - x_[0]*x_[1] + x_[1]**2
Z0, ONE = (0, 0), (1, 0)
UNITS3 = [(1, 0), (0, 1), (-1, -1)]
RELSLOTS = [0, 1, 2, 3, 4, 6, 7]
def restrict(row):
    out = [Z0, Z0]
    for coef, (m1, m2) in zip(row, WEIGHTS):
        out[0] = eadd(out[0], emul(coef, (m1, 0)))
        out[1] = eadd(out[1], emul(coef, (m2, 0)))
    return out
def edet2(r1, r2): return eadd(emul(r1[0], r2[1]), eneg(emul(r1[1], r2[0])))
norms = []
for i in range(9):
    pairs = [tuple(j for j in P if j != i) for P in PACKETS if i in P]
    assert len(pairs) == 2
    for ph1, ph2 in product(UNITS3, repeat=2):
        r0 = [Z0]*9; r0[i] = ONE
        r1 = [Z0]*9; r1[pairs[0][0]] = ph1; r1[pairs[0][1]] = ONE
        r2 = [Z0]*9; r2[pairs[1][0]] = ph2; r2[pairs[1][1]] = ONE
        A_, B_, C_ = restrict(r0), restrict(r1), restrict(r2)
        k0, k1, k2 = edet2(B_, C_), eneg(edet2(A_, C_)), edet2(A_, B_)
        row = [eadd(eadd(emul(k0, r0[j]), emul(k1, r1[j])), emul(k2, r2[j])) for j in range(9)]
        assert any(e != Z0 for e in row)
        g = 0
        for e in row: g = gcd(g, gcd(e[0], e[1]))
        row = [(e[0]//g, e[1]//g) for e in row]
        assert restrict(row) == [Z0, Z0]          # in the row space of Phi, i.e. vanishes on the exact fibre
        u = [row[j] for j in RELSLOTS]            # coordinates in the basis e_j - m_j1 e_5 - m_j2 e_8
        norms.append(sum(enorm(e) for e in u))
        # Hermitian list identity: u^* u + sum_{j<k} v_jk^* v_jk = ||u||^2 I
        n = len(u)
        M_ = [[Z0]*n for _ in range(n)]
        vecs = [u]
        for j_, k_ in combinations(range(n), 2):
            v = [Z0]*n; v[j_] = econj(u[k_]); v[k_] = eneg(econj(u[j_]))
            if any(e != Z0 for e in v): vecs.append(v)
        for v in vecs:
            for r_ in range(n):
                for s_ in range(n):
                    M_[r_][s_] = eadd(M_[r_][s_], emul(econj(v[r_]), v[s_]))
        nn = norms[-1]
        assert all(M_[r_][s_] == ((nn, 0) if r_ == s_ else Z0) for r_ in range(n) for s_ in range(n))
Sstar = sum(norms)
K = isqrt(Sstar - 1) + 1
print(f"D. 81 origin components: max ||u||^2 = {max(norms)}, S_* = {Sstar}, K = {K}, K^2 - S_* = {K*K - Sstar};"
      " Hermitian list identity holds for every u")
assert (len(norms), max(norms), Sstar, K, K*K - Sstar) == (81, 131, 1908, 44, 28)

# ---------------- E ---------------------------------------------------------------------------
Cm = Matrix([list(WEIGHTS[j]) for j in RELSLOTS])
G2 = Cm.T*Cm
assert G2 == Matrix([[17, -9], [-9, 17]])
eig = sorted([1 + ev for ev in G2.eigenvals(multiple=True)] + [1]*5)
print("E. Phi = [I_7 | -C]: C^T C =", G2.tolist(), "; squared singular values of Phi:", eig)
assert eig == [1, 1, 1, 1, 1, 9, 27]
sv44 = [44*sqrt(e) for e in eig]
lo, hi = 40 - sqrt(21), 40 + sqrt(21)
print(f"   44 Phi singular values {[float(s) for s in sv44]} vs window [{float(lo):.3f}, {float(hi):.3f}]:",
      "outside" if any(s < lo or s > hi for s in sv44) else "inside")
assert any(s < lo or s > hi for s in sv44) and sqrt(27) > hi/lo
import math
for name, A_mat, s_idx in (("a^(6)", [[1, 1, -2], [1, 1, -2], [-2, -2, 4]], 6),
                            ("a^(7)", [[-2, 1, 1], [1, -2, 1], [1, 1, -2]], 7)):
    flat = [A_mat[r][c_] for r in range(3) for c_ in range(3)]
    assert all(sum(row) == 0 for row in A_mat) and all(sum(col) == 0 for col in zip(*A_mat))
    mags = sorted(set(abs(e) for e in flat))
    # frame: for each magnitude block, an orthonormal basis of the complement of the sign vector
    frame = []
    for m_ in mags:
        slots = [i for i in range(9) if abs(flat[i]) == m_]
        sg = [1 if flat[i] > 0 else -1 for i in slots]
        for j in range(1, len(slots)):
            row = [0.0]*9
            for k in range(j):
                row[slots[k]] = sg[k]/math.sqrt(j*(j + 1))
            row[slots[j]] = -j*sg[j]/math.sqrt(j*(j + 1))
            frame.append(row)
    assert len(frame) == s_idx
    for r1_ in frame:
        for r2_ in frame:
            ip = sum(x_*y_ for x_, y_ in zip(r1_, r2_))
            assert abs(ip - (1.0 if r1_ is r2_ else 0.0)) < 1e-12
    Psi = [[round(40*e) for e in r_] for r_ in frame]       # real frame, integers are Eisenstein integers
    import mpmath
    Gm = mpmath.matrix([[sum(Psi[r][k]*Psi[t][k] for k in range(9)) for t in range(len(Psi))] for r in range(len(Psi))])
    sv = sorted(float(mpmath.sqrt(v)) for v in mpmath.eigsy(Gm)[0])
    # equal readings on two slots sharing no packet (hence sharing an additive axis)
    eq_pairs = [(i, j) for i, j in combinations(range(9), 2) if flat[i] == flat[j]
                and not any(i in P and j in P for P in PACKETS)]
    print(f"   {name}: magnitudes {mags}, annihilator frame of size {len(frame)} = s, rounded Psi singular values "
          f"in [{min(sv):.3f}, {max(sv):.3f}] (window [{float(lo):.3f}, {float(hi):.3f}]); equal readings on "
          f"packet-disjoint slots e.g. {eq_pairs[:2]}")
    assert lo <= min(sv) and max(sv) <= hi and eq_pairs

# ---------------- F ---------------------------------------------------------------------------
cot = [B for B in combinations(range(9), 4)]
def spanning(es):
    par = list(range(6))
    def f(u):
        while par[u] != u: u = par[u]
        return u
    for k in es:
        u_, v_ = f(EDGE[k][0]), f(EDGE[k][1])
        if u_ == v_: return False
        par[u_] = v_
    return True
cot = [B for B in cot if spanning(set(range(9)) - set(B))]
assert len(cot) == 81 and all(sum(i in B for B in cot) == 36 for i in range(9))
assert 6*36*243 == 52488
print("F. each coordinate lies in 36 of the 81 cotrees: (f^*(O).M^3) = 3! * 36 * 3^5 ||a||^2 = 52488 ||a||^2")
X1, Y1, Z1, X2, Y2, Z2 = symbols("X1 Y1 Z1 X2 Y2 Z2")
D_ = X2*Z1 - X1*Z2; N_ = Y2*Z1 - Y1*Z2; A_ = N_**2*Z1*Z2 - D_**2*(X1*Z2 + X2*Z1)
trip = [expand(D_*A_), expand(N_*(X1*D_**2*Z2 - A_) - Y1*D_**3*Z2), expand(D_**3*Z1*Z2)]
l1 = [sum(abs(cf) for cf in Poly(t_, X1, Y1, Z1, X2, Y2, Z2).coeffs()) for t_ in trip]
# check it is the chord law on affine points
x1_, y1_, x2_, y2_ = symbols("x1 y1 x2 y2")
sub = {X1: x1_, Y1: y1_, Z1: 1, X2: x2_, Y2: y2_, Z2: 1}
l_ = (y2_ - y1_)/(x2_ - x1_)
xs = l_**2 - x1_ - x2_
assert simplify(trip[0].subs(sub)/trip[2].subs(sub) - xs) == 0
assert simplify(trip[1].subs(sub)/trip[2].subs(sub) - (l_*(x1_ - xs) - y1_)) == 0
X, Y, Zs = symbols("X Y Z")
Dd, Nd = 2*Y*Zs, 3*X**2
Ad = Nd**2*Zs - 2*X*Dd**2
dtrip = [expand(Dd*Ad), expand(Nd*(X*Dd**2 - Ad) - Y*Dd**3), expand(Dd**3*Zs)]
dl1 = [sum(abs(cf) for cf in Poly(t_, X, Y, Zs).coeffs()) for t_ in dtrip]
print(f"   chord triple coefficient l1 norms {l1} (claimed <= 40); doubling triple {dl1} (claimed <= 71)")
assert max(l1) <= 40 and max(dl1) <= 71
# ---------------- G: PART2 (working tree) small-tail screen ----------------------------------
from fractions import Fraction as Fr
L2u, L3u = Fr(6932, 10000), Fr(10987, 10000)
cm_, cp_ = L3u + L2u/3, L3u
for s_ in (6, 7):
    Cs = (9 - s_)*(2*cm_ + cp_)/3
    bound = 4*Cs + 6*L3u + 8*L2u          # 2 log Z <= 2H + 6 log 3 + 8 log 2 with H <= 2 C_s (rho <= 1/2)
    print(f"G. small tail, s={s_}: C_s < {float(Cs):.4f}; rho_I <= 1/2 gives 2 log Z < {float(bound):.4f} < 2 log(10^6) = 27.6310")
    assert bound < Fr(276310, 10000)
print("all PART3 checks passed")
