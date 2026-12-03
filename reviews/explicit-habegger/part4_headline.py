"""Referee recomputation of PART4 section 4: the isolated rank-two bound log Z < 8.24e17 for h/mu < 97.

Chain (every constant re-derived here with rigorous rational bounds):
  sum p_ij^2 <= 27 (h/mu)^2 < 27 * 97^2 = 254,043     (Cauchy-Binet, det <= (tr/2)^2 with tr <= 9h, planar Hermite)
  d_A = deg_Segre(coset) = 9 * L^2.[B] = 9 * 2 det(A^T A) = 18 sum p_ij^2
  h_2(coset) <= (dim+1) * d_A * 9 C_E <= 3 * 81 * d_A  (Zhang; torsion points have h_2 <= 9 C_E by Viada Prop. 2.1)
  h_2(V) <= 5 * 45 * D_V                                (Zhang; root-of-unity Cayley points, Part 1, refereed)
  h_2(P) <= D_V h_2(coset) + d_A h_2(V) + C_0(4,2,3^9-1) D_V d_A     (Philippon via Viada Thm 2.2)
  3 hhat_M(P) <= h_2(P) + 9 C_E                         (Viada Prop. 2.1, Segre height = 3 x origin height)
  log Z <= hhat_M + 3 log 3 + 4 log 2                    (Part 2 (8), refereed)
Also a numerical sanity check of the Cauchy-Binet / Hermite step on random rank-two configurations.
Run: python part4_headline.py
"""
from fractions import Fraction as F
from itertools import combinations
import math
import random


def log_bounds(x, n=40):
    x = F(x)
    k = 0
    while x > 2:
        x /= 2
        k += 1
    def at(z):
        s = sum(z**(2*j + 1)/(2*j + 1) for j in range(n))
        return 2*s, 2*(s + z**(2*n + 1)/((2*n + 1)*(1 - z*z)))
    l2 = at(F(1, 3))
    lo, hi = at((x - 1)/(x + 1))
    return lo + k*l2[0], hi + k*l2[1]


L2, L3 = log_bounds(2), log_bounds(3)
CE = 4 + log_bounds(110592)[1]/4 + log_bounds(16)[1]/2
assert CE < 9
D_V = 3**4*472392
assert D_V == 38263752
ratio = 97
sum_p2 = 27*ratio**2 - 1                      # strict inequality and integrality
assert sum_p2 == 254042
d_A = 18*sum_p2
h_coset = 3*81*d_A                            # 9*C_E < 81
h_V = 225*D_V
M = 3**9 - 1
C0 = sum(F(1, 2*(i + j + 1)) for i in range(5) for j in range(3)) + (M - F(4 + 2, 2))*L2[1]
assert C0 < 13700
hP = D_V*h_coset + d_A*h_V + C0*D_V*d_A
hhat = (hP + 81)/3
logZ = hhat + 3*L3[1] + 4*L2[1]
print(f"C_E < {float(CE):.5f};  C_0(4,2,3^9-1) < {float(C0):.3f} (< 13700)")
print(f"sum p^2 <= {sum_p2};  d_A <= {d_A};  D_V = {D_V}")
print(f"h_2(P) <= {float(hP):.6e};  hhat_M <= {float(hhat):.6e};  log Z < {float(logZ):.6e}")
assert logZ < F(824, 100)*10**17
# the separate minor bound |p_ij| <= 2/sqrt(3) * h/mu < 112.01
assert (2*97)**2 < 3*113**2 and (2*97)**2 > 3*111**2
print("single minors: |p_ij| <= (2/sqrt 3)(h/mu) < 112.01, so |p_ij| <= 112")

# numerical sanity of sum p^2 = det(B^T B)/covol^2 <= 27 (h/mu)^2 on random rank-two marked lattices
random.seed(4)
worst = 0
for trial in range(2000):
    # lattice basis in R^2 and nine integer labels generating Z^2
    b1 = (random.uniform(0.5, 2), random.uniform(-1, 1))
    b2 = (random.uniform(-1, 1), random.uniform(0.5, 2))
    labels = [(1, 0), (0, 1)] + [(random.randint(-6, 6), random.randint(-6, 6)) for _ in range(7)]
    labels = [l if l != (0, 0) else (1, 1) for l in labels]
    vecs = [(a*b1[0] + b*b2[0], a*b1[1] + b*b2[1]) for a, b in labels]
    h = max(v[0]**2 + v[1]**2 for v in vecs)
    covol = abs(b1[0]*b2[1] - b1[1]*b2[0])
    # shortest vector by brute force over small coefficients
    mu = min((a*b1[0] + b*b2[0])**2 + (a*b1[1] + b*b2[1])**2
             for a in range(-12, 13) for b in range(-12, 13) if (a, b) != (0, 0))
    sp2 = sum((l1[0]*l2[1] - l1[1]*l2[0])**2 for l1, l2 in combinations(labels, 2))
    worst = max(worst, sp2/(27*(h/mu)**2))
assert worst <= 1 + 1e-12
print(f"sanity: max over 2000 random configurations of sum p^2 / (27 (h/mu)^2) = {worst:.4f} <= 1")
print("headline chain confirmed")
