"""Referee recomputation of the constants of PART5 sections 1 and 3 (own code; does not import rank2_bounds.py).

Inequalities, as re-derived in REVIEW-PART5.md:
  (H)  h_2(H) <= M * (1/2) log(M + 324) for a packet hyperplane H (Zhang, dense root-of-unity points);
  (C0) Viada/Philippon constant C_0(d1, d2, m) = sum_{i<=d1, j<=d2} 1/(2(i+j+1)) + (m - (d1+d2)/2) log 2;
  (1)  h_2(C) <= d_A h_2(H) + h_2(A+tau) + C_0(M-1, 2, M) d_A,  with h_2(A+tau) <= 3 * 81 * d_A;
  (2)  B_C = h_2(C) + K * D_C with K = 2 log((M+1)(1 + M D 4^9)) + 2(M+1) log 2 + (M+1) H_M  (D = D_C <= d_A);
  (3)  F <= B_C,  log|d| <= 30 N_X B_C + 5 log 6,  N_X = 4^9 + 3^9 - 1;
  isolated points (Part 4): log Z <= [d_A D_V (243 + 225 + C_0(4,2,M)) + 81]/3 + 3 log 3 + 4 log 2.
Regimes: large class d_A <= 18*36*4320^2 and log Z <= 10 log|d|; ratio < 97: d_A <= 18(27*97^2 - 1);
Programme B sector with T >= 100: h/mu < 29, d_A <= 18(27*29^2 - 1), log Z < 36 T + 13, T = max(1, l/6, F).
All logarithms are evaluated with mpmath at 50 digits and rounded outward by a relative 1e-30.
Run: python part5_constants.py   (needs mpmath)
"""
from fractions import Fraction
from mpmath import mp, mpf, log, harmonic

mp.dps = 50
UP = mpf(1) + mpf(10)**-30
M = 3**9 - 1
NX = 4**9 + 3**9 - 1
DV = 3**4 * 472392


def c0(d1, d2, m):
    s = sum(Fraction(1, 2*(i + j + 1)) for i in range(d1 + 1) for j in range(d2 + 1))
    return (mpf(s.numerator)/s.denominator + (m - mpf(d1 + d2)/2)*log(2))*UP


def chain(dA):
    hH = M*log(M + 324)/2*UP
    hC = dA*hH + 243*dA + c0(M - 1, 2, M)*dA
    K = 2*log((M + 1)*(1 + M*mpf(dA)*4**9)) + 2*(M + 1)*log(2) + (M + 1)*harmonic(M)
    B = hC + K*UP*dA
    ell = 30*NX*B + 5*log(6)
    iso = (dA*mpf(DV)*(243 + 225 + c0(4, 2, M)) + 81)/3 + 3*log(3) + 4*log(2)
    return hH, hC, K, B, ell, iso


def show(name, dA, extra=""):
    hH, hC, K, B, ell, iso = chain(dA)
    print(f"{name}: d_A = {dA}")
    print(f"   h_2(H) < {mp.nstr(hH, 8)} (< 5M = {5*M});  h_2(C) < {mp.nstr(hC, 6)} = {mp.nstr(hC/dA, 8)} d_A")
    print(f"   separation constant per degree K < {mp.nstr(K, 8)} (< 1e6);  B_C < {mp.nstr(B, 6)}")
    print(f"   log|d| < {mp.nstr(ell, 6)};  isolated log Z < {mp.nstr(iso, 6)}" + extra)
    return B, ell, iso


print(f"M = {M}, fixed tuples N_X = {NX}, D_V = {DV}")
print(f"C_0(M-1, 2, M) < {mp.nstr(c0(M - 1, 2, M), 10)} (PART5: < 20000);  C_0(4, 2, M) < {mp.nstr(c0(4, 2, M), 10)}")
print(f"(1/2) log(M + 324) = {mp.nstr(log(M + 324)/2, 8)} (< 5);  H_M = {mp.nstr(harmonic(M), 8)} (< 11)")

large = 18*36*4320**2
assert large == 648*4320**2
B, ell, iso = show("large class (|p_ij| < 4320)", large)
assert B < 2*mpf(10)**16
print(f"   (a) log Z <= max(10 log|d|, isolated, 1440) < {mp.nstr(max(10*ell, iso, 1440), 6)}  (claim 2e24)")
assert max(10*ell, iso) < 2*mpf(10)**24

ratio97 = 18*(27*97**2 - 1)
B, ell, iso = show("ratio h/mu < 97", ratio97)
assert B < 6*mpf(10)**12 and ell < mpf("5.1e19") and iso < mpf("8.24e17")
print(f"   (c) curves: F <= B_C < 6e12, log|d| < 5.1e19; isolated < 8.24e17")

# Programme B sector: h <= 4T + 0.635, log Z <= 9h + 3 log 3 + 4 log 2 < 36T + 13
for T in (100, 1000, 10**6):
    mu = min(mpf(T)/6 - mpf("0.265"), T - mpf("0.354"))   # T = l/6 or T = F (Voutier-Yabuta / common depth)
    assert mu > mpf(T)/7 and (4*T + mpf("0.635"))/mu < 29
print("   sector, T >= 100: mu > T/7 and h/mu < 29 checked at T = 100, 1e3, 1e6 (worst case T = 100:",
      mp.nstr((4*100 + mpf("0.635"))/(mpf(100)/7), 6), ")")
fav = 18*(27*29**2 - 1)
B, ell, iso = show("sector S, rho <= T, T >= 100 (h/mu < 29)", fav)
T = max(ell/6, B, 1)
L = 36*T + 13
print(f"   (b) T <= {mp.nstr(T, 6)}, log Z < 36T + 13 < {mp.nstr(L, 6)};  T < 100 gives log Z < 3613  (claim 3e19)")
assert max(L, iso, 3613) < 3*mpf(10)**19
assert 9*mpf("0.635") + 3*log(3) + 4*log(2) < 13

# Section 1 side numbers (trivial-stabiliser subcase)
D, H = mpf(10)**11, mpf(10)**16
print(f"section 1: conjugate-intersection Bezout 2DH + 20000 D^2 = {mp.nstr(2*D*H + 20000*D**2, 4)} (< 1e28)")
dA = ratio97
hC = chain(dA)[1]
t = mpf(10)**25
hQ0 = dA*M*(log(t + 1) + 5) + hC + c0(M - 1, 1, M)*dA
m = 288*mpf(dA)**2
print(f"   ratio sector: exceptional slice values d_A + d_A^3 = {mp.nstr(dA + mpf(dA)**3, 4)} (< 1e25);"
      f" h_2(Q_0) < {mp.nstr(hQ0, 4)} (< 1e13); [F_C:Q] <= {mp.nstr(m, 4)} (< 1e16)")
halpha = 40*(log(mpf(10)**32) + mpf(10)**13) + log(40)   # at most 40 generators of height < 1e13
rd = (m - 1)*log(2) + 2*(m - 1)*(m + 1)*halpha
print(f"   h(alpha) < {mp.nstr(halpha, 4)} (< 1e15), log rd(F_C) < {mp.nstr(rd, 4)} (< 1e48);"
      f" pairs of embeddings m^2/2 = {mp.nstr(m*m/2, 4)} (< 1e32 grid side)")
assert hQ0 < mpf(10)**13 and m < mpf(10)**16 and rd < mpf(10)**48 and m*m/2 < mpf(10)**32
print("all PART5 constants confirmed")
