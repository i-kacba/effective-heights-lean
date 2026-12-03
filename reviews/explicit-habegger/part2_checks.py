"""Referee checks for classical/explicit-habegger/PART2.md (own code).

A. Section identities: g_j = (Y_p Z_q + Z_p Y_q)/Z_j and its two other expressions on the packet; zero set.
B. Cayley doubling map (5) and the comparison (6): resultant, local bounds, numerical test of
   h(r) - c_- <= 3 hhat_O <= h(r) + c_+ on points over number fields (via PARI, see part2_heights.gp).
C. The decoder inequality and the orbit bounds (7)-(8); arms identity; the meaning of 'selected':
   the rounding inequality forces H_I <= (3s/1600) H, while the decoder forces H_I >= (H - c)/2.
D. Boundary supports: bridgeless edge sets of K_{3,3} (50), and the forest / non-forest split for the matchings.
E. Improved first-layer caps (Q = 75 complex frames, Q = 65 real frames).
F. Squares-surface orbit arithmetic.
Run: python part2_checks.py   (needs sympy)
"""
from fractions import Fraction as F
from itertools import combinations
from math import ceil, comb
import cmath
import random

from sympy import symbols, simplify, factor, resultant, expand, Rational, together

random.seed(11)

# ---------------- A ---------------------------------------------------------------------------
yp, yq, yj, r_, t, U, V = symbols("yp yq yj r t U V")
# packet relation y_p y_q + y_p y_j + y_q y_j + 16 = 0  solved for y_j
yj_sol = -(yp*yq + 16)/(yp + yq)
g1 = yp + yq                               # (Y_p Z_q + Z_p Y_q)/(Z_p Z_q) in the affine chart, divided by 1/Z_j = 1
g2 = -(yp*yq + 16)/yj_sol                  # -(Y_p Y_q + 16 Z_p Z_q)/Y_j  (affine, Z_j = 1)
g3 = -(yp + 4)*(yq + 4)/(yj_sol - 4)       # -(Y_p + 4Z_p)(Y_q + 4Z_q)/(Y_j - 4Z_j)
assert simplify(g1 - g2) == 0 and simplify(g1 - g3) == 0
cay = lambda y: (y + 4)/(y - 4)
assert simplify(cay(yj_sol)*cay(yp)*cay(yq) - 1) == 0
print("A. on the packet: (y_p+y_q) = -(y_p y_q+16)/y_j = -(y_p+4)(y_q+4)/(y_j-4), and r_j r_p r_q = 1")
# zero set on the affine chart: y_p + y_q = 0 together with the packet forces y_p y_q = -16
print("   zero set of y_p + y_q on the packet (affine): y_p y_q = -16 and y_p = -y_q  =>  (y_p, y_q) =",
      sorted({(s, -s) for s in (4, -4)}), "i.e. (P_p, P_q) = (T,-T) or (-T,T)")

# ---------------- B ---------------------------------------------------------------------------
x, y = symbols("x y")
lam = 3*x**2/(2*y)
x2 = lam**2 - 2*x
y2 = lam*(x - x2) - y
# eliminate x via x^3 = y^2 - 16, using the Cayley parameter y = 4 (r+1)/(r-1)
y2_expr = simplify(expand(y2*8*y**3))      # 8 y^3 y(2P) is a polynomial in x^3 and y
y2_poly = expand(y2_expr).subs(x**6, (y**2 - 16)**2).subs(x**3, y**2 - 16)
y2r = simplify((y2_poly/(8*y**3)).subs(y, 4*(r_ + 1)/(r_ - 1)))
r2 = simplify(cay(y2r))
claimed = (1*(2*r_ - 1)**3)/(r_*(2*1 - r_)**3)   # [U:V] = [r:1] -> [V(2U-V)^3 : U(2V-U)^3]
assert simplify(r2 - claimed) == 0
print("B. doubling on the Cayley reading: r(2P) = (2r-1)^3 / (r (2-r)^3), i.e. [U:V] -> [V(2U-V)^3 : U(2V-U)^3]")
f1, f2 = (2*t - 1)**3, t*(2 - t)**3                # dehomogenised at U = 1, V = t  (components swapped)
res = resultant(expand(V*(2*U - V)**3).subs(U, 1), expand(U*(2*V - U)**3).subs(U, 1), V)
print("   resultant of the two quartic forms (U=1):", factor(res), " -> good reduction away from 3")
# archimedean: for |t| <= 1 complex, 1/2 < max(|2t-1|^3, |t (2-t)^3|) <= 27
lo, hi = 10.0, 0.0
for k in range(200000):
    rad = random.random()**0.5
    z = rad*cmath.exp(2j*cmath.pi*random.random())
    m = max(abs(2*z - 1)**3, abs(z*(2 - z)**3))
    lo, hi = min(lo, m), max(hi, m)
for rad in [k/1000 for k in range(1001)]:
    for ang in [2*cmath.pi*k/720 for k in range(720)]:
        z = rad*cmath.exp(1j*ang)
        m = max(abs(2*z - 1)**3, abs(z*(2 - z)**3))
        lo, hi = min(lo, m), max(hi, m)
assert lo > 0.5 and hi <= 27 + 1e-9
print(f"   archimedean sup-norm of the image of a unit vector: sampled range [{lo:.4f}, {hi:.4f}] within [1/2, 27]")
# 3-adic: for a 3-adic unit t, (2t-1) + 2(2-t) = 3
assert expand((2*t - 1) + 2*(2 - t)) == 3
print("   3-adic: (2t-1) + 2(2-t) = 3, so the image norm is >= |3|^3; hence -c_- <= 3 hhat_O - h(r) <= c_+")

# ---------------- C ---------------------------------------------------------------------------
LOG2 = F(6932, 10000); LOG3 = F(10987, 10000)        # upper bounds; c's enter only positively
cm = LOG3 + LOG2/3; cp = LOG3
arms = [[int((i // 3 == j // 3 or i % 3 == j % 3) and i != j) for j in range(9)] for i in range(9)]
for i in range(9):
    for j in range(9):
        assert sum(arms[i][k]*arms[k][j] for k in range(9)) + arms[i][j] == 2 + 2*(i == j)
# projective identity [c_i^2] = [prod_{j in N[i]} w_j] with w_j = s * prod_{arms} c, on random roots
from fractions import Fraction
cs = [random.randint(2, 50) for _ in range(9)]
w = [Fraction(7, 3)*eval("*".join(str(cs[l]) for l in range(9) if arms[j][l])) for j in range(9)]
vec = []
for i in range(9):
    p = Fraction(1)
    for j in range(9):
        if arms[i][j] or i == j:
            p *= w[j]
    vec.append(p)
assert len({vec[i]/cs[i]**2 for i in range(9)}) == 1
print("C. arms identity C^2 + C = 2I + 2J and the projective identity [c_i^2] = [prod_{N[i]} w_j]: ok")
for s, J in ((6, 3), (7, 2)):
    eps_sel = F(3*s, 1600)                          # rounding inequality for Phi = 40 pi_I: H_I <= eps H
    Hcap = J*(2*cm + cp)/(3*(1 - 2*eps_sel))       # from H <= 2 H_I + J(2c_- + c_+)/3
    root = 2*Hcap + 6*cm + 6*LOG2
    print(f"   s={s}: selected points satisfy H_I <= {float(eps_sel):.5f} H, but every chart point has "
          f"H <= 2 H_I + {float(J*(2*cm+cp)/3):.3f}; hence H < {float(Hcap):.4f}, 2 log Z < {float(root):.3f}")
    assert Hcap < (F(385, 100) if s == 6 else F(258, 100)) and root < (20 if s == 6 else F(173, 10))
# the same contradiction without any rank hypothesis: the fraction of height on the retained marks
print("   note: H <= 2 H_I + c means the retained marks carry at least (H - c)/2 of the height on the whole chart,")
print("         while selection by 40 pi_I requires at most 3s/1600 < 1.4 %: no rank, relation or arithmetic input is used.")

# ---------------- D ---------------------------------------------------------------------------
EDGES = [(a, 3 + b) for a in range(3) for b in range(3)]
def comps(edges, verts=range(6)):
    par = {v: v for v in verts}
    def f(u):
        while par[u] != u:
            u = par[u]
        return u
    for k in edges:
        a, b = f(EDGES[k][0]), f(EDGES[k][1])
        par[a] = b
    return {v: f(v) for v in verts}
def cycle_rank(edges):
    c = comps(edges)
    return len(edges) - 6 + len(set(c.values()))
def bridgeless(B):
    return all(cycle_rank(B - {e}) < cycle_rank(B) for e in B)
supports = [set(B) for k in range(10) for B in combinations(range(9), k) if bridgeless(set(B))]
print(f"D. bridgeless edge sets of K_3,3 (possible flex supports, incl. empty): {len(supports)}")
assert len(supports) == 50
for s, Jm in ((6, {0, 4, 8}), (7, {0, 4})):
    nonforest = 0
    for B in supports:
        c = comps(B)
        moving = Jm - B
        # J cap K in the contracted multigraph: a cycle exists iff cycle rank > 0
        par = {}
        def f(u):
            while par.setdefault(u, u) != u:
                u = par[u]
            return u
        has_cycle = False
        for k in moving:
            a, b = f(c[EDGES[k][0]]), f(c[EDGES[k][1]])
            if a == b:
                has_cycle = True
            par[a] = b
        nonforest += has_cycle
    print(f"   s={s}, omitted matching {sorted(Jm)}: non-forest supports {nonforest} (report: {16 if s == 6 else 12})")
    assert nonforest == (16 if s == 6 else 12)

# ---------------- E ---------------------------------------------------------------------------
L2lo = F(2, 3)
def first_layer(s, delta, theta, umin, Q, m, herr):
    a, b = Q - delta, Q + delta
    R = b*b
    eps = F(1, 10**6)
    D = 38263752
    t_ = eps*(R + 1)
    rho = theta*a**8/b**6
    assert m < rho and m > herr
    Delta = D*F(umin, 81)*a**8*(1 - m/rho) - 4*D*(t_*R**3 + (m + t_)*((R + t_)**3 - R**3))
    assert Delta > 0
    Hgr = 5*(R + 1)**4*D*((R + 1)*45 + 9*(s + 9*R))
    lam0 = ((1 + eps)**4*(m + eps)*Hgr + (R + t_)**4*D)/Delta
    k = ceil(lam0/L2lo) + 1                     # lambda = k log 2 > lam0
    return (k*LOG2 + 9*(s + 9*m))/(3*(m - herr))
for s, dc, dr, th, um, mc, mr in ((6, F(17, 4), F(15, 4), F(4, 37), 8, 70, 52),
                                 (7, F(23, 5), F(4), F(7, 44), 21, 89, 67)):
    assert dr**2 >= F(9*s, 4) and dc**2 >= 3*s
    cc = first_layer(s, dc, th, um, 75, mc, 3*s)
    cr = first_layer(s, dr, th, um, 65, mr, F(9*s, 4))
    print(f"E. s={s}: first-layer caps  Q=75 complex frames: {float(cc):.4e}   Q=65 real frames: {float(cr):.4e}")

# ---------------- F ---------------------------------------------------------------------------
Hsq = F(16, 3)*LOG2/(1 - F(15, 64))
two_log_e = 2*F(3, 64)*Hsq + LOG2
assert F(1, 10)*13**4/19**2 > 7 and Hsq < F(484, 100) and two_log_e < F(115, 100)
print(f"F. squares orbit: Siu margin (1/10) 13^4/19^2 = {float(F(1,10)*13**4/19**2):.3f} > 7; "
      f"H < {float(Hsq):.4f}; 2 log e < {float(two_log_e):.4f} < 2 log 2")
print("all PART2 checks passed")
