"""Referee checks of the local expansions and finite lemmas in PART5 section 2 (fixed-tuple exclusion).

On E: y^2 = x^3 + 16 with invariant log z (dz = dx/(2y), so x' = 2y, y' = 3x^2, x'' = 6x^2) and r = (y+4)/(y-4):
 1. d log r / dz = -24/x, and at O: log r = -8 z^3 + O(z^9);
 2. at a 2-torsion point T2 = (x_T, 0): log(-r(T2+z)) = -(24/x_T) z + 24 z^3 + O(z^5), and y(T2 + z) is odd in z with
    linear coefficient 3 x_T^2 (so the phase-adjusted ordinate sum has the order of the phase-adjusted log sum);
 3. at the flex T3 = (0, 4): r(T3 + z) = (1/8) z^-3 (1 + 4 z^3 + O(z^6));
 4. for odd f = a1 z + a3 z^3 + ...: f(u) + f(S-u) - f(v) - f(S-v) = S (u-v)(u+v-S) * (3 a3 + higher);
 5. the pair lemma: real (a1,a2), (b1,b2) with equal nonzero products and equal sums of cubes are equal as unordered
    pairs; over C this fails, e.g. (1,1) and the primitive cube roots of 1;
 6. combinatorics of the packet array: the six transversals are exactly the six additive lines; a row arm and a
    column arm of one cross always share an additive line; for every pole matching the two colour classes of the
    remaining six-cycle are transversals;
 7. scalar fixed points: [-1] fixes E[2] (4 points), [w] and [w^2] fix {O, (0, +-4)}, [-w] and [-w^2] fix only O;
 8. the four-root matrix (J-I) (x) (J-I) is invertible and satisfies C^2 + C = 2I + 2J;
 9. Monte Carlo sanity check of E(-log|z_0|) = H_M / 2 on the unit sphere of C^(M+1) (used for sphere versus torus);
10. the symmetric-function chord relation s2 (s2 + 9)^2 = 27 (s1 + s3)^2 used by torus_fibres.py.
Run: python part5_series.py   (needs sympy)
"""
from itertools import permutations, product
import math
import random
from sympy import (symbols, series, log, Rational, simplify, expand, Matrix, eye, ones, kronecker_product, solve,
                   sqrt, I, cbrt, Poly, factor, nsimplify)

z, u, v, S, xT = symbols("z u v S x_T")
N = 12


def ode_series(x0, x1, order):
    """Power series of x(z) with x'' = 6 x^2, x(0) = x0, x'(0) = x1 (true for x(P + z) on y^2 = x^3 + 16)."""
    c = [x0, x1]
    for k in range(order - 1):
        # coefficient of z^k in 6 x^2 equals (k+2)(k+1) c[k+2]
        s = sum(c[i]*c[k - i] for i in range(k + 1))
        c.append(Rational(6, (k + 2)*(k + 1))*s)
    return sum(ci*z**i for i, ci in enumerate(c))


# 1. at O: Laurent series of the Weierstrass function with g2 = 0, g3 = -64 (x = p, y = p'/2)
# solve x'' = 6x^2 with a Laurent ansatz instead (self-contained)
coef = symbols("a4 a10 a16")
X = z**-2 + coef[0]*z**4 + coef[1]*z**10 + coef[2]*z**16
Y = X.diff(z)/2
eq = expand((Y**2 - X**3 - 16)*z**6)
sol = solve([eq.coeff(z, k) for k in (6, 12, 18)], coef, dict=True)[0]
X, Y = X.subs(sol), Y.subs(sol)
assert simplify(series(Y**2 - X**3 - 16, z, 0, 14).removeO()) == 0
r = (Y + 4)/(Y - 4)
lr = series(log(r), z, 0, 10).removeO()
assert expand(lr - (-8*z**3)).coeff(z, 3) == 0 and all(expand(lr).coeff(z, k) == 0 for k in range(4, 9))
assert simplify(series(log(r).diff(z) + 24/X, z, 0, 12).removeO()) == 0
print("1. at O: log r =", series(log(r), z, 0, 10), "; d log r/dz = -24/x  ok")

# 2. at T2
XT = ode_series(xT, 0, N)
YT = XT.diff(z)/2
f = expand(series(log(-(YT + 4)/(YT - 4)), z, 0, 6).removeO())
lin, cub = f.coeff(z, 1), f.coeff(z, 3)
roots = [r_ for r_ in solve(xT**3 + 16, xT)]
assert len(roots) == 3
for r_ in roots:   # every 2-torsion abscissa
    assert abs(complex((lin + 24/xT).subs(xT, r_).evalf(30))) < 1e-25, lin
    assert abs(complex((cub - 24).subs(xT, r_).evalf(30))) < 1e-25, cub
yser = expand(series(YT, z, 0, 8).removeO())
assert all(yser.coeff(z, k) == 0 for k in (0, 2, 4, 6)) and yser.coeff(z, 1) == 3*xT**2
print("2. at T2: log(-r) = (-24/x_T) z + 24 z^3 + O(z^5); y odd with linear coefficient 3 x_T^2  ok")

# 3. at T3
X3 = ode_series(0, 8, N)
Y3 = X3.diff(z)/2
g = series((Y3 + 4)/(Y3 - 4)*8*z**3, z, 0, 6).removeO()
assert expand(g) == 1 + 4*z**3, g
print("3. at T3: r(T3+z) = (1/8) z^-3 (1 + 4z^3 + O(z^6))  ok")

# 4. symmetric divided difference
a1, a3, a5 = symbols("a1 a3 a5")
F = lambda t: a1*t + a3*t**3 + a5*t**5
Phi = expand(F(u) + F(S - u) - F(v) - F(S - v))
q, rem = Poly(Phi, u).div(Poly(expand(S*(u - v)*(u + v - S)), u))
assert rem.is_zero
quot = expand(q.as_expr())
assert expand(quot.subs({u: 0, v: 0, S: 0})) == 3*a3
print("4. f(u)+f(S-u)-f(v)-f(S-v) = S(u-v)(u+v-S)(3a3 + ...)  ok")

# 5. pair lemma
rng = random.Random(1)
R = range(-30, 31)
for a in product(R, repeat=2):        # exhaustive on a box
    for b0 in R:
        if b0 == 0 or a[0]*a[1] == 0 or (a[0]*a[1]) % b0:
            continue
        b = (b0, a[0]*a[1]//b0)
        if a[0]**3 + a[1]**3 == b[0]**3 + b[1]**3:
            assert sorted(a) == sorted(b)
w = Rational(-1, 2) + sqrt(3)*I/2
assert simplify(w*w.conjugate() - 1) == 0 and simplify(expand(w**3 + w.conjugate()**3) - 2) == 0
print("5. pair lemma: real pairs agree (integer search + proof in the report); complex counterexample (1,1) vs (w, w^2)")

# 6. combinatorics
ADD = {(i, j): ((i + j) % 3, (i - j) % 3) for i in range(3) for j in range(3)}
transversals = [frozenset((i, s[i]) for i in range(3)) for s in permutations(range(3))]
lines = [frozenset(c for c in ADD if ADD[c][a] == k) for a in (0, 1) for k in range(3)]
assert set(transversals) == set(lines) and len(set(lines)) == 6
for (a, b) in ADD:                 # cross centred at (a, b)
    for j in range(3):
        for i in range(3):
            if j != b and i != a:
                R, C = ADD[(a, j)], ADD[(i, b)]
                assert R[0] == C[0] or R[1] == C[1]
for s in permutations(range(3)):
    rest = [(i, j) for i in range(3) for j in range(3) if j != s[i]]
    # two-colour the six-cycle: neighbours share a row or a column
    col = {rest[0]: 0}
    while len(col) < 6:
        for c in rest:
            for d in list(col):
                if c not in col and (c[0] == d[0] or c[1] == d[1]):
                    col[c] = 1 - col[d]
    for k in (0, 1):
        assert frozenset(c for c in rest if col[c] == k) in lines
print("6. transversals = additive lines; cross arms share an additive line; colour classes are additive lines  ok")

# 7. fixed points of scalars on y^2 = x^3 + 16 (affine part)
xs, ys = symbols("xs ys")
om = Rational(-1, 2) + sqrt(3)*I/2
for name, (fx, fy) in {"-1": (1, -1), "w": (om, 1), "-w": (om, -1)}.items():
    pts = solve([ys**2 - xs**3 - 16, expand(fx*xs - xs), expand(fy*ys - ys)], [xs, ys], dict=True)
    print(f"7. [{name}] fixes O and {len(pts)} affine points")

# 8. four-root matrix
J3 = ones(3, 3)
Cm = kronecker_product(J3 - eye(3), J3 - eye(3))
assert Cm.det() != 0 and Cm**2 + Cm == 2*eye(9) + 2*ones(9, 9)
print("8. (J-I)(x)(J-I) invertible, det =", Cm.det(), "; C^2 + C = 2I + 2J  ok")

# 9. sphere expectation
Mm = 5
tot, n = 0.0, 200000
for _ in range(n):
    sq = [rng.gauss(0, 1)**2 + rng.gauss(0, 1)**2 for _ in range(Mm + 1)]
    tot += -0.5*math.log(sq[0]/sum(sq))
est = tot/n
H = sum(1/k for k in range(1, Mm + 1))
print(f"9. E(-log|z_0|) on S^{2*Mm+1}: Monte Carlo {est:.4f} vs H_M/2 = {H/2:.4f}")
assert abs(est - H/2) < 0.01

# 10. the triple relation of torus_fibres.py: ordinates of the three points of y = m x + b on y^2 = x^3 + 1
m_, b_, Y_ = symbols("m b Y")
cubic = Poly(expand((Y_ - b_)**3 - m_**3*(Y_**2 - 1)), Y_)
c3, c2, c1, c0 = cubic.all_coeffs()
s1, s2, s3 = -c2/c3, c1/c3, -c0/c3
assert expand(s2*(s2 + 9)**2 - 27*(s1 + s3)**2) == 0
print("10. chord ordinates satisfy s2 (s2 + 9)^2 = 27 (s1 + s3)^2 (torus_fibres.py)  ok")
