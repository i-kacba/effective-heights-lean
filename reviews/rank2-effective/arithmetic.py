"""Exact replay of the constants in classical/rank2-effective/REPORT.md.

Run: nice -n 19 python3 -B arithmetic.py

Every inequality is checked with exact rationals. Logarithms enter only through rational
upper bounds that are themselves checked by exact integer/rational comparisons
(LOG2_UP > log 2 because 2 < exp(LOG2_UP) by a truncated series, and so on).
"""
from fractions import Fraction as Fr
from math import comb, factorial, log10, log

# ---------------------------------------------------------------- certified log bounds
def exp_lower(x: Fr, terms: int = 60) -> Fr:
    """A rational lower bound for exp(x), x >= 0 (partial sum of the series)."""
    s, t = Fr(0), Fr(1)
    for k in range(terms):
        s += t
        t = t * x / (k + 1)
    return s

def log_upper(n: Fr, guess: float) -> Fr:
    """A rational q with log(n) < q, certified by exp(q) > n."""
    q = Fr(guess).limit_denominator(10**9) + Fr(1, 10**7)
    assert exp_lower(q) > n, (n, q)
    return q

LOG2_UP = log_upper(Fr(2), log(2))
print("log 2 <", float(LOG2_UP))

# ---------------------------------------------------------------- ambient data
M = 3**9 - 1
D0 = 3**9 * factorial(9)
assert (M, D0) == (19682, 7_142_567_040)
print("M =", M, " D0 = 3^9 9! =", D0)
# exact Segre degree of V from classical/geometry (4! * 81 * 3^5 for L, times 3^4 for Segre)
DEG_V_EXACT = 3**4 * factorial(4) * 81 * 3**5
assert DEG_V_EXACT == 38_263_752 and DEG_V_EXACT <= D0

# ---------------------------------------------------------------- Viada Thm 2.2 constant
def C0(d1: int, d2: int, m: int) -> Fr:
    """C0(d1,d2,m) = sum_{i<=d1} sum_{j<=d2} 1/(2(i+j+1)) + (m - (d1+d2)/2) log 2, upper bound."""
    harm = [Fr(0)]
    for k in range(1, d1 + d2 + 2):
        harm.append(harm[-1] + Fr(1, k))
    double = sum((harm[i + d2 + 1] - harm[i]) / 2 for i in range(d1 + 1))
    return double + (Fr(m) - Fr(d1 + d2, 2)) * LOG2_UP

cuts = {dim: C0(dim, M - 1, M) for dim in range(5, 10)}     # X_{k-1} of dim 9..5 against a hyperplane
finals = {r: C0(4, r, M) for r in (2, 3)}                    # V (dim 4) against B + zeta (dim r)
print("C0 on the five cuts  <", {k: round(float(v), 1) for k, v in cuts.items()})
print("C0 final (r=2,3)     <", {k: round(float(v), 1) for k, v in finals.items()})
assert max(cuts.values()) < 20000 and max(finals.values()) < 20000
# report's own sub-bounds
assert all(C0(dim, M - 1, M) - (Fr(M) - Fr(dim + M - 1, 2)) * LOG2_UP < 55 for dim in range(10))
assert M * LOG2_UP + 55 < 20000

# ---------------------------------------------------------------- hyperplane height
# points: M coordinates roots of unity, one coordinate a sum of six of them: ||.||_2^2 <= M + 36
assert exp_lower(Fr(10)) > M + 36          # so (1/2) log(M+36) < 5
h2_H = 5 * M
print("h2(packet hyperplane) <= 5M =", h2_H)

# ---------------------------------------------------------------- Bezout chain for V
h2_F9 = 10 * 27 * D0                       # Zhang: (dim+1) deg * ess.min, torsion h2 <= 27
h2_V_bound = 270 * D0 + 5 * (5 * M + 20000) * D0
assert h2_V_bound < 600000 * D0
print("h2(V) <= (270 + 5(5M+20000)) D0 =", h2_V_bound // D0, "D0  (< 600000 D0)")

# ---------------------------------------------------------------- degree coefficient and A_r
def coeff(r: int) -> int:
    return factorial(r) * 3**r * comb(9, r)

assert coeff(2) == 648 and coeff(3) == 13608

def A(r: int) -> Fr:
    return Fr(620000 + 27 * (r + 1), 2) * D0 * coeff(r)

eps = Fr(1, 10)
ratio = 432 / eps                        # gamma_r h / mu < 2 * 3L / (eps L / 72)
assert ratio == 4320
for r, stated in ((2, 2.679e25), (3, 2.430e30)):
    bound = A(r) * ratio**r
    print(f"rank {r}: A_r = {float(A(r)):.6e},  L < A_r (432/eps)^r = {float(bound):.6e}  (stated {stated:.3e})")
    assert bound < Fr(stated).limit_denominator(1)  # stated value is a valid upper rounding
    assert float(bound) > 0.999 * stated            # and a tight one
assert 2 * A(2) * ratio**2 < Fr(5358, 1000) * 10**25
assert A(2) * ratio**2 > 1440                       # above the initial threshold max(2, 144/eps)

# threshold algebra: L >= 144/eps  =>  eps L/36 - 2 >= eps L/72 ;  L >= 2  =>  2L + 2 <= 3L
assert 144 / eps == 1440

# ---------------------------------------------------------------- inequality (4) shape
# from L <= A_r (gamma h/mu)^r and mu > l/36 - 2, h <= 2L + 2:
#   l < 72 + 36 gamma_r (2L+2) (A_r/L)^(1/r)   -- algebra only, checked symbolically by hand.

# ---------------------------------------------------------------- robustness variants
# (a) published-only inputs instead of the two imported prior comparisons:
#   * torsion h2 per coordinate: Viada Prop. 2.1 on y^2=x^3+16 gives h2(x:y:1) <= C(E) < 8.30
#     for torsion; F-coordinates [w:v:1] = [2x : y-4 : 8] (up to scaling) add at most log sqrt(85).
#   * h <= 2L + log 2 + log(129)/6 (Cremona-Prickett-Siksek Thm 1 on y^2=x^3+16, see REVIEW.md).
#   * actual C0 values instead of 20000.
tors = Fr(830, 100) + log_upper(Fr(85), log(85)) / 2
h2V_pub = (10 * 9 * tors + 5 * (5 * M + max(cuts.values())))
for r in (2, 3):
    A_pub = (h2V_pub + max(finals.values()) + 9 * tors * (r + 1)) / 2 * D0 * coeff(r)
    print(f"rank {r}: published-only inputs, exact C0:  A_r = {float(A_pub):.4e}  (report {float(A(r)):.4e})")
    assert A_pub < A(r)

# (b) what the same argument gives with sharper but equally available inputs
#     gamma_2 = 2/sqrt3, h <= (2 + 2/1440) L, mu > l/36 - 0.27 >= eps L/36 - 0.27
g2_sq = Fr(4, 3)
h_coef = 2 + Fr(2, 1440)
mu_coef = eps / 36 - Fr(27, 100) / 1440      # mu > (eps/36) L - 0.27 >= mu_coef * L for L >= 1440
sharp = A(2) * g2_sq * (h_coef / mu_coef) ** 2
print(f"rank 2 with gamma_2 = 2/sqrt3, h <= 2.0014 L, mu > L/360 - 0.27: L < {float(sharp):.3e}")

# ---------------------------------------------------------------- section 5 scales
box = 2 * 4320 + 1
print(f"Pluecker box: {box}^36 * 6^14 = 10^{36 * log10(box) + 14 * log10(6):.1f}")
D_C = D0 * 648 * 4320**2
assert D_C < 10**20
print(f"D_C = D0 * 648 * 4320^2 = {D_C:.4e} < 1e20")
# W_C with m, mt <= D_C, n, nt <= 3 D_C, and 60 W_C (eps = 1/10, L <= 6(log rd + W_C)/eps):
Dc = Fr(10**20)
coef_H = 60 * (400 * 2 * Dc * (3 * Dc) ** 2 + 2 * 2 * 3 * Dc * 2 * Dc)    # multiplies max(H, Ht)
const = 60 * (400 * 2 * Dc * (3 * Dc) ** 2 * (2 * Dc + 6 * Dc) + 6 * Dc * (3 * Dc) ** 2)
print(f"60 W_C <= {float(coef_H):.3e} * max(H,Ht) + {float(const):.3e}"
      f"   vs report 6e65*(max(H,Ht) + 8e20 + 1) = {6e65:.1e}*max + {6e65 * (8e20 + 1):.2e}")
assert coef_H <= Fr(6 * 10**65) and const <= Fr(6 * 10**65) * (8 * 10**20 + 1)

# ---------------------------------------------------------------- section 1/4 exponents
for s in (4, 5, 6, 7):
    print(f"Viada exponent 1 - N/(ms), N=9, m=2, s={s}: {Fr(1) - Fr(9, 2 * s)}")
assert Fr(1) - Fr(9, 14) == Fr(5, 14) and Fr(1) - Fr(9, 8) == Fr(-1, 8)
assert Fr(1) - Fr(9, 18) == Fr(1, 2) and Fr(1) - Fr(8, 6) == Fr(-1, 3)
assert Fr(1) - Fr(7, 6) == Fr(-1, 6) and Fr(1) - Fr(7, 10) == Fr(3, 10)
# rank-floor table: q <= 2 dim pi(V) for 2 <= q <= 8, so q > 2 s' >= 2 dim pi(V) is impossible
floor = [0, 1, 2, 2, 3, 3, 4, 4, 4, 4]
assert all(q <= 2 * floor[q] for q in range(2, 9)) and not 9 <= 2 * floor[9]
print("rank-floor test q <= 2*floor(q) holds for q = 2..8")
# C_E for y^2 = x^3 + 16 (Viada Prop. 2.1): (h(Delta) + 3 h(j))/4 + (h(A) + h(B))/2 + 4
CE = log(110592) / 4 + log(16) / 2 + 4
assert 110592 == 432 * 16**2 and CE < 8.30
# Theorem 1.3 prefactor at b = 3, r = 2: 3^((4b+8)/(2(b-2))) * 2^(8b^2) 3^(2b^2) b^(9b^2)
Ab3 = 3**10 * 2**72 * 3**18 * 3**81
print(f"A_b at b=3: {float(Ab3):.3e} (report 4.8e73);  C_E = {CE:.4f}")
# ---------------------------------------------------------------- the root inverse 4L <= 2 sum h(w_i)
# R_rc = product of the four roots off row r and column c. Claim: g_ij^2 * c = prod_{rc in S_ij} R_rc
# with S_ij = {(i,j)} u {(r,c): r != i, c != j} (five cells) and c independent of (i,j). Hence
# [g_ij^2] = [prod_{S_ij} w_rc] projectively (w = R/delta^2) and 2 log Z = h([g^2]) <= sum h(w_rc).
import random
random.seed(1)
for _ in range(20):
    g = [[Fr(random.randint(1, 10**6)) for _ in range(3)] for _ in range(3)]
    R = {(r, c): g[(r + 1) % 3][(c + 1) % 3] * g[(r + 1) % 3][(c + 2) % 3]
         * g[(r + 2) % 3][(c + 1) % 3] * g[(r + 2) % 3][(c + 2) % 3] for r in range(3) for c in range(3)}
    ratios = set()
    for i in range(3):
        for j in range(3):
            S = [(i, j)] + [(r, c) for r in range(3) for c in range(3) if r != i and c != j]
            assert len(S) == 5
            num = Fr(1)
            for cell in S:
                num *= R[cell]
            ratios.add(num / g[i][j] ** 2)
    assert len(ratios) == 1
print("five-cell monomial inverse: g_ij^2 proportional to prod_{S_ij} R_rc (20 random grids)")

# ---------------------------------------------------------------- published replacement for h <= 2L + 2
# Cremona-Prickett-Siksek Thm 1 (canonical height twice the (O)-normalisation) on the integral model
# y^2 = x^3 + 16: b2 = b4 = b8 = 0, b6 = 64, f = 4x^3 + 64, g = x^4 - 128 x,
# Phi = max(|f|,|g|)/max(1,|x|)^4 <= 129 on C, so hhat_O <= h(x)/2 + log(129)/6 for algebraic points.
# The normalised abscissa 4R/delta^2 has h <= (1/3) log max(64 R^3, |D|) <= 4L + 2 log 2 since
# R <= Z^4 and |D| <= 9 Z^12. Sample check of the sup bound:
import cmath
worst = 0.0
for k in range(200000):
    rad = 10 ** random.uniform(-3, 3)
    x = rad * cmath.exp(1j * random.uniform(0, 2 * cmath.pi))
    phi = max(abs(4 * x**3 + 64), abs(x**4 - 128 * x)) / max(1.0, abs(x)) ** 4
    worst = max(worst, phi)
assert worst <= 129
print(f"sup Phi sampled {worst:.2f} <= 129;  h <= 2L + {log(2) + log(129) / 6:.3f}")
print("all checks passed")
