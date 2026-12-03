"""Independent recomputation of the constants in classical/rank3-effective/REPORT.md.

Run from the repository root:  nice -n 19 python3 -B reviews/rank3-effective/chain_check.py

Python 3 standard library only. Every bound is an exact integer or rational upper bound built
from the inequality it rests on (not copied from the author's bounds.py); logarithms enter only
through generous integer ceilings. log10 values are printed for reading.
"""
from fractions import Fraction as Fr
from math import comb, factorial, isqrt, log, log10, ceil

M = 3**9 - 1                     # Segre ambient dimension (product of nine plane cubics)
D0 = 3**9 * factorial(9)         # Segre degree of E^9
assert (M, D0) == (19682, 7_142_567_040)

# Viada, Theorem 2.2: C0(d1, d2, m) = sum_{i<=d1} sum_{j<=d2} 1/(2(i+j+1)) + (m - (d1+d2)/2) log 2
LOG2_UP = Fr(6931472, 10**7)     # > log 2
def C0(d1, d2, m):
    s = sum(Fr(1, 2 * (i + j + 1)) for i in range(d1 + 1) for j in range(d2 + 1)) \
        if d1 * d2 < 50 else None
    if s is None:                # harmonic form for large d2: sum_i (H_{i+d2+1} - H_i)/2 <= sum_i (log((i+d2+1)/i)+1)/2
        s = sum(Fr(ceil(log((i + d2 + 1) / max(i, 1)) * 10**6) + 10**6, 2 * 10**6) for i in range(d1 + 1))
    return s + (Fr(m) - Fr(d1 + d2, 2)) * LOG2_UP

C0_cut = max(C0(d, M - 1, M) for d in range(1, 10))     # a variety of dim <= 9 against a hyperplane
C0_pts = max(C0(4, r, M) for r in (1, 2, 3))             # V against a translate of dim <= 3
C0_cc = C0(1, 1, M)                                       # curve against curve
print(f"C0: hyperplane cuts < {float(C0_cut):.1f}, V vs translate < {float(C0_pts):.1f},"
      f" curve vs curve < {float(C0_cc):.1f}")
assert max(C0_cut, C0_pts, C0_cc) < 20000

# --------------------------------------------------------------------------- claim (a)
coef3 = factorial(3) * 3**3 * comb(9, 3)                  # deg B_P <= 3! 3^3 sum det(U_I)^2
assert coef3 == 13608
# L >= 1440, l >= L/10:  mu > l/36 - 2 >= L/360 - 2 >= L/720 ;  h <= 2L+2 <= 3L ;  gamma_3 = 2^(1/3) < 2
assert Fr(1440, 360) - 2 >= Fr(1440, 720)
ratio = 2 * 3 * 720                                       # gamma_3 h / mu < 4320
assert ratio == 4320
pl = isqrt(ratio**3)                                      # |primitive Pluecker| < 4320^(3/2)
assert pl == 283_939 and pl**2 < ratio**3 < (pl + 1)**2
degB = coef3 * ratio**3                                   # 84 minors, each det^2 < 4320^3
assert degB == 1_097_098_297_344_000
h2V = 270 * D0 + 5 * (5 * M + 20000) * D0                 # report's chain (torsion h2 <= 3 per F-factor)
assert h2V < 600000 * D0
L_iso = Fr(600000 * D0 * degB + D0 * 108 * degB + 20000 * D0 * degB, 2)   # Bezout, then L <= h2(P)/2
assert L_iso == 2_429_613_572_156_771_388_138_455_040_000
assert L_iso < Fr(2430, 1) * 10**27 and L_iso > 2429 * 10**27
print(f"(a) deg B_P <= {degB:.4e};  L < {float(L_iso):.6e}  (report 2.430e30)")
# variant: published torsion bound on F (<= 10.52 per factor, rank-two review) and exact C0
tors_F = Fr(1052, 100)
h2V_pub = (10 * 9 * tors_F + 5 * (5 * M + C0_cut)) * D0
L_pub = (h2V_pub * degB + D0 * 4 * 9 * tors_F * degB + C0_pts * D0 * degB) / 2
print(f"(a) with published torsion input and exact C0:  L < {float(L_pub):.4e}")
assert L_pub < L_iso
# variant: the same argument with gamma_3^3 = 2, h <= 2.0014 L, mu > L/360 - 0.27 (VY, uniform)
sharp = Fr(L_iso) / ratio**3 * 2 * (Fr(20014, 10000) / (Fr(1, 360) - Fr(27, 100 * 1440)))**3
print(f"(a) optional sharpening (gamma_3^3 = 2, h <= 2.0014L, mu > L/360 - 0.27): L < {float(sharp):.3e}")

# --------------------------------------------------------------------------- Voutier-Yabuta floor
# Thm 1.2 (arXiv 1305.6560v4), b sixth-power-free, P non-torsion: hhat(P) > s log|b| - c in the
# eight (case, sign) branches below. Claim: hhat(P) > log|b|/36 - 0.2262 in every branch. Where the
# right side is <= 0 this follows from hhat > 0; beyond that point every branch is at least as strong.
l2, l3 = log(2), log(3)
vy = {"a<0": (1/6, l2 + l3/2), "a>0": (1/6, 2*l2/3 + 3*l3/4 + 0.006),
      "b<0": (1/24, l2/4 + 5*l3/48), "b>0": (1/24, l2/6 + l3/6 + 0.002),
      "c<0": (1/18, 2*l2/9 + l3/4 + 0.004), "c>0": (1/18, l2/3 + l3/6 + 0.004),
      "d<0": (1/36, 0.2247), "d>0": (1/36, 0.2262)}
cross = 36 * 0.2262                                       # log|b| where the target becomes positive
for key, (s, c) in vy.items():
    assert s >= 1/36 and s * cross - c >= cross / 36 - 0.2262 - 1e-12, key
print(f"VY: hhat > log|b|/36 - 0.2262 in all branches (worst constant {max(c for _, c in vy.values()):.4f});"
      f" with |b| >= |d|/4: mu > l/36 - {0.2262 + log(4)/36:.4f}")

# --------------------------------------------------------------------------- the curve catalogue
dirs = comb(9, 3) * pl * (2 * pl + 1)**18                 # pivot, its value, 18 free Pluecker entries
off = 3 * 6**6 - 3 * 3**6 + 3**6 + (3 * 3**6 - 3 + 1) - 1  # class 4 menu + class -27 menu - common zero
assert off == 140_694 and 3**6 + 3 * (2**6 - 1) == 918
entries = dirs * off * degB
print(f"catalogue entries (direction, offset, component) < 10^{log10(entries):.2f}")
assert entries < 10**132


def chain(D, tors, label):
    """Bounds of sections 2-3 for a curve-degree bound D and torsion height tors per short-model factor."""
    out = {}
    h2B = 4 * 9 * tors * D                                # Zhang on the torsion threefold, dim 3
    H = h2B + 2 * D * (5 * M + 20000)                     # two proper packet cuts, h2(H) <= 5M
    out["h2(C)"] = H
    t_max = 10**50
    assert D + D**3 + 16 * D**2 + 2 < t_max               # L0-exceptions, conjugate avoidance, samples
    h_slice = M * (ceil(log(t_max + 1)) + 5)
    S = H + D * (h_slice + 20000)
    out["sample point h2"] = S
    m = 288 * D * D                                       # [F_C:Q] <= [F0:Q] * D * deg C
    coef = m * m                                          # primitive-element grid beyond all embedding pairs
    h_alpha = (M + 75) * (S + ceil(log(coef)) + 2) + ceil(log(M + 75))
    log_rd = m + 2 * (m - 1) * (m + 1) * h_alpha          # Vandermonde on a*alpha, log a <= m h(alpha)
    out["log rd(F_C)"] = log_rd
    # (c) trivial stabiliser: Q(mu6, d^(1/6)) inside F_C, so l <= 6 log rd(F_C), L <= 10 l
    out["(c) L, trivial stabiliser"] = 60 * log_rd
    h2_cc = 2 * D * H + 20000 * D * D                     # points of C cap [eta]C (scalar preserves h2)
    out["L at C cap eta C"] = h2_cc // 2 + 7
    # (b) free action: plane models of bidegree <= (D, 3D)
    h_x = 3 * ceil(log(t_max))
    h_y = 6 * S + 300
    cols = (D + 1) * (3 * D + 1)
    row = D * h_x + 3 * D * h_y
    h_f = (cols - 1) * row + cols * ceil(log(cols))
    out["plane model h_p"] = h_f
    n = 3 * D
    h_root = 2 * n * (h_f + 3 * ceil(log(10 * D))) + 2
    h2_exc = H + D * (M * (h_root // 3 + 6) + 20000)
    out["L at branch/singular x"] = h2_exc // 2 + 7
    mm = mt = D
    nn = nt = 3 * D
    Om = mm * nn**2 * (h_f + 2 * mm + 2 * nn)
    Omt = mt * nt**2 * (h_f + 2 * mt + 2 * nt)
    Ups = 2 * nt * (mt * h_f + mm * h_f)
    W = 400 * (Om + Omt) + 2 * Ups + 6 * mm * nt**2
    out["W (BSS Thm 1.3)"] = W
    out["(b) log|d|"] = 6 * (log_rd + W)
    out["(b) L, free action"] = 60 * (log_rd + W)
    print(f"--- {label}: D = 10^{log10(D):.3f}, torsion height per factor {tors}")
    for k, v in out.items():
        print(f"  {k:28s} < 10^{log10(v):.2f}")
    return out


rep = chain(10**16, 11, "report's degree ceiling D_* = 10^16, generous torsion 11")
assert rep["h2(C)"] < 10**22 and rep["sample point h2"] < 10**24
assert rep["log rd(F_C)"] < 10**100 and rep["(c) L, trivial stabiliser"] < 10**102
assert rep["plane model h_p"] < 10**76 and rep["W (BSS Thm 1.3)"] < 10**128
assert rep["(b) log|d|"] < 10**129 and rep["(b) L, free action"] < 10**130
assert rep["L at C cap eta C"] < 10**39 and rep["L at branch/singular x"] < 10**116
act = chain(degB, 5, "actual degree bound 13608*4320^3, computed torsion height < 4.14")

# --------------------------------------------------------------------------- section 4 branch weights
# order 2: k = 3 mod 6 at every branch point, one lift each, #Fix(-1) <= 198 (prior)
# order 3: k = 2, 4 mod 6, one lift each, #Fix(zeta3) <= 243 (prior)
# order 6: n2 points of inertia 2 (3 lifts fixed by -1), n3 of inertia 3 (2 lifts fixed by zeta3),
#          n6 of inertia 6 (1 lift fixed by all); weights <= 3, 4, 5; all-origin total <= 9 (prior)
best = max((3 * n2 + 4 * n3 + min(5 * n6, 9), n2, n3, n6)
           for n6 in range(0, 10) for n2 in range(0, 67) for n3 in range(0, 122)
           if 3 * n2 + n6 <= 198 and 2 * n3 + n6 <= 243)
print("weights:", {2: 3 * 198, 3: 4 * 243, 6: best[0]}, " maximiser (n2, n3, n6) =", best[1:])
assert (3 * 198, 4 * 243, best[0]) == (594, 972, 684) and all(b % 6 == 0 for b in (594, 972, 684))
# inertia formula e = 6 / gcd(6, k) and the residues allowed by each stabiliser
from math import gcd
for h, allowed in ((2, {0, 3}), (3, {0, 2, 4}), (6, set(range(6)))):
    assert {k % 6 for k in range(60) if h % (6 // gcd(6, k)) == 0} == allowed
print("residues k mod 6 compatible with stabiliser order 2, 3, 6: {0,3}, {0,2,4}, all")
print("all checks passed")
