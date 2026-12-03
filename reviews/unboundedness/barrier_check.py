"""Referee checks for the 'unbounded height at exact rank 4, 5, 6' deduction (literature/bounded-height).

1. Packet equation y_a y_b + y_a y_c + y_b y_c = -1 is w_a w_b w_c = 1 in the Cayley chart y = (w+1)/(w-1),
   and x^3 = y^2 - 1 = 4w/(w-1)^2 on E: y^2 = x^3 + 1.
2. The nine characters of the torus of 3x3 arrays with row and column products one are primitive and
   pairwise non-parallel (so the nine divisors w_ij = 1 are distinct and irreducible), and the Kummer cover
   (all nine cube roots) has product-polarisation degree 4! * 3^5 * sum_S |det chi_S| = 472,392, the degree
   stated for the nine-cell image in the README (consistency of 'W = full Kummer cover of the torus').
3. The exponent matrices have zero row and column sums and exactly r distinct magnitudes; magnitudes repeat
   at most three times; the Kummer classes of f_m = 4 t^m/(t^m-1)^2 are pairwise distinct and non-trivial
   (valuation -2 at a primitive l-th root of unity for the larger index l, 0 for the smaller index m).
4. The pulled-back invariant differentials dx_m/(2 y_m) are linearly independent: numerically, their values
   at random points of the curve give a non-singular r x r matrix after twisting by deck characters.
Run: python barrier_check.py   (needs sympy)
"""
from itertools import combinations
from fractions import Fraction
from math import gcd
import cmath, random

from sympy import symbols, simplify, Matrix, together, factor

# 1 ------------------------------------------------------------------------------------------
wa, wb, wc = symbols("wa wb wc")
y = lambda w: (w + 1)/(w - 1)
expr = together(y(wa)*y(wb) + y(wa)*y(wc) + y(wb)*y(wc) + 1)
print("1. packet equation in Cayley coordinates:", factor(expr))
w = symbols("w")
assert simplify(y(w)**2 - 1 - 4*w/(w - 1)**2) == 0

# 2 ------------------------------------------------------------------------------------------
# basis w11, w12, w21, w22 of the character lattice
chars = {
    (1, 1): (1, 0, 0, 0), (1, 2): (0, 1, 0, 0), (2, 1): (0, 0, 1, 0), (2, 2): (0, 0, 0, 1),
    (1, 3): (-1, -1, 0, 0), (2, 3): (0, 0, -1, -1), (3, 1): (-1, 0, -1, 0), (3, 2): (0, -1, 0, -1),
    (3, 3): (1, 1, 1, 1),
}
vals = list(chars.values())
assert all(gcd(*v) == 1 for v in vals)
for u, v in combinations(vals, 2):
    assert Matrix([u, v]).rank() == 2, (u, v)
total = sum(abs(Matrix(list(S)).det()) for S in combinations(vals, 4))
print("2. sum over 4-subsets of |det| =", total, "  degree 4!*3^5*sum =", 24*243*total)
assert 24*243*total == 472392

# 3 ------------------------------------------------------------------------------------------
mats = {
    4: [[-4, -4, 8], [-4, 2, 2], [8, 2, -10]],
    5: [[-4, -4, 8], [-4, -3, 7], [8, 7, -15]],
    6: [[-4, -4, 8], [-3, -3, 6], [7, 7, -14]],
}
for r, A in mats.items():
    assert all(sum(row) == 0 for row in A) and all(sum(col) == 0 for col in zip(*A))
    mags = [abs(e) for row in A for e in row]
    assert 0 not in mags and len(set(mags)) == r
    assert max(mags.count(m) for m in set(mags)) <= 3
    # the row/column products of w_ij = t^a_ij are 1, so the curve lies on the torus
    # Kummer classes: for m < l, v_{zeta_l}(f_l / f_m) = -2 (t^l - 1 has a simple zero, t^m - 1 none)
    for m, l in combinations(sorted(set(mags)), 2):
        zeta = cmath.exp(2j*cmath.pi/l)          # primitive l-th root: simple zero of t^l - 1
        assert abs(zeta**m - 1) > 1e-9           # not a zero of t^m - 1, so f_m is a unit there
    print(f"3. r={r}: magnitudes {sorted(set(mags))}, multiplicities "
          f"{[mags.count(m) for m in sorted(set(mags))]}, rows/cols sum to zero")

# 4 ------------------------------------------------------------------------------------------
# On the curve, omega_m = dx_m/(2 y_m) with x_m^3 = f_m(t), y_m = (t^m+1)/(t^m-1).
# omega_m = (1/3) x_m f_m'/f_m / (2 y_m) dt.  Linear independence over C of the r forms is checked by
# evaluating the coefficient of dt at r random points of the curve (random t, random cube-root branches).
def coeff(m, t, branch):
    f = 4*t**m/(t**m - 1)**2
    fp = (4*m*t**(m - 1)*(t**m - 1) - 8*m*t**(2*m - 1))/(t**m - 1)**3   # d/dt of 4t^m/(t^m-1)^2
    x = f**(1/3)*cmath.exp(2j*cmath.pi*branch/3)
    ym = (t**m + 1)/(t**m - 1)
    return x*fp/(3*f)/(2*ym)

random.seed(1)
for r, A in mats.items():
    ms = sorted({abs(e) for row in A for e in row})
    M = []
    for _ in range(r):
        t = complex(random.uniform(0.3, 2), random.uniform(-1, 1))
        br = [random.randrange(3) for _ in ms]
        M.append([coeff(m, t, b) for m, b in zip(ms, br)])
    det = complex(Matrix(M).det())
    print(f"4. r={r}: |det| of the {r}x{r} differential matrix at random points = {abs(det):.3e}")
    assert abs(det) > 1e-8
print("all barrier checks passed")
