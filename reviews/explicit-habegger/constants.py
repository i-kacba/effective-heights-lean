"""Exact rational re-derivation of every numerical constant in section 4 of classical/explicit-habegger.

Independent of check.py: written from the inequalities as stated in the report, with rigorous rational
bounds for the logarithms (alternating/atanh series with explicit tails).  Run: python constants.py
"""
from fractions import Fraction as F
from math import log, log10


def log_bounds(x, terms=40):
    """Rigorous rational bounds lo < log(x) < hi for rational x >= 1, via log x = 2 atanh((x-1)/(x+1))
    combined with halving: log x = k log 2 + log(x/2^k)."""
    x = F(x)
    k = 0
    while x > 2:
        x /= 2
        k += 1
    def atanh_bounds(z, n):
        s = sum(z**(2*j + 1)/(2*j + 1) for j in range(n))
        tail = z**(2*n + 1)/((2*n + 1)*(1 - z*z))
        return 2*s, 2*(s + tail)
    l2lo, l2hi = atanh_bounds(F(1, 3), terms)
    lo, hi = atanh_bounds((x - 1)/(x + 1), terms)
    return lo + k*l2lo, hi + k*l2hi


L2 = log_bounds(2)
L3 = log_bounds(3)
L17 = log_bounds(17)
assert F(2, 3) < L2[0] and L2[1] < F(6932, 10000)

# Weierstrass comparison constant (Viada Prop. 2.1) for E_0: y^2 = x^3 + 16: Delta = -16*27*256
CE_hi = 4 + log_bounds(110592)[1]/4 + log_bounds(16)[1]/2
assert CE_hi < 9
print(f"C_E < {float(CE_hi):.5f} < 9")

# heights of the dense root-of-unity points: h(y) <= log 8, h(x) <= (2 log 8 + log 17)/3, h2 <= h(x)+h(y)+log(3)/2
hy = 3*L2[1]
hx = (2*hy + L17[1])/3
h2pt = hx + hy + L3[1]/2
assert h2pt < 5
print(f"h2 of a root-of-unity lift < {float(h2pt):.4f} < 5, so mu_B(V) <= 45 and h2(V) <= 225 D")

D = 81*472392
assert D == 38263752
R = 2025
for s, delta in ((6, F(17, 4)), (7, F(23, 5))):
    assert (40 + delta)**2 <= R and (40 - delta) > 35 and delta**2 >= 3*s

muJ = (R + 1)*45 + 9*(7 + 9*R)
assert muJ == 255258
Hgr = 5*(R + 1)**4*D*muJ
assert Hgr < F(823, 100)*10**26
print(f"mu_J(X) <= {muJ};  H_gr <= {float(Hgr):.4e} < 8.23e26")

eps = F(1, 10**6)
t = eps*(R + 1)
emin = D*F(8, 81)*35**8
loss = 4*D*(t*R**3 + (42 + t)*((R + t)**3 - R**3))
assert loss < emin/32
print(f"e_min = {float(emin):.4e};  perturbation loss = {float(loss):.4e} < e_min/32;  Delta > {float(emin/32):.4e}")

theta = {6: F(4, 37), 7: F(7, 44)}
for s, delta in ((6, F(17, 4)), (7, F(23, 5))):
    a, b = 40 - delta, 40 + delta
    ratio = theta[s]*a**8/b**6
    m = 6*s
    print(f"s={s}: Siu ratio after rounding >= {float(ratio):.4f};  m/ratio = {float(m/ratio):.5f} < 15/16 = 0.9375:",
          m/ratio < F(15, 16))
    assert m/ratio < F(15, 16)

lam0 = (43*Hgr + (R + t)**4*D)/(emin/32)
lam_lo = 2*10**11*L2[0]
assert lam0 < F(1331, 10)*10**9 < lam_lo
print(f"shift threshold (6) = {float(lam0):.6e} < 1.331e11 < lambda = 2e11 log 2 (> {float(lam_lo):.6e})")
# the mixed term coefficient (1+eps)^4 (m+eps) < 43 for m <= 42
assert (1 + eps)**4*(42 + eps) < 43

for s in (6, 7):
    m = 6*s
    cap = (2*10**11*L2[1] + 9*(s + 9*m))/(3*m - 9*s)
    logZ = (3*cap + 27)/2
    print(f"s={s}: cap on hhat_M < {float(cap):.6e} (claimed 2.57e9 / 2.21e9);  log Z < {float(logZ):.6e}")
    assert cap < {6: F(257, 100)*10**9, 7: F(221, 100)*10**9}[s]
    assert logZ < {6: F(386, 100)*10**9, 7: F(332, 100)*10**9}[s]

# the minimal lambda the argument allows (instead of 2e11 log 2): cap with lambda = lam0
for s in (6, 7):
    m = 6*s
    print(f"s={s}: with the smallest admissible shift lambda = threshold, cap = {float((lam0 + 9*(s + 9*m))/(9*s)):.4e}")

# section 5 coarse geometric power
assert 32*(4*(R**4*D - 1)*R**3*D + 9) + 1 < 3*10**40
print("section 5: geometric section power bound 3e40 confirmed;  candidate box log10 sizes:",
      round(18*6*log10(93), 2), round(18*7*log10(93), 2))
# section 5, size of the unevaluated top divisor: deg_J <= n J^4 <= n (R+1)^4 D, height <= n (H_gr + lambda J^4)
J4 = (R + 1)**4*D
assert J4 < F(645, 100)*10**20 and Hgr + 2*10**11*L2[1]*J4 < F(91, 10)*10**31
print(f"section 5: deg_J Z_sigma <= {float(J4):.4e} n,  h_J(Z_sigma) <= {float(Hgr + 2*10**11*L2[1]*J4):.4e} n")
print("all section 4 constants confirmed")
