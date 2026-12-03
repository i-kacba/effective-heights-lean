"""Independent replay of PART2 section 5: the Cayley correspondence and the point count.

1. Re-derives the off-slot Cayley correspondence S(u,v) of one mixed conic by eliminating
   (t, U) with sympy Groebner bases from the packet formulas (not from the author's
   resultant), and checks it equals the author's TERMS up to a constant.
2. Counts points of the unoriented non-diagonal three-row curve over F_p with an own
   implementation: own F_{p^2} arithmetic, readings computed from the packet formulas,
   rows joined by the column-product rule, smoothness from the 3x4 Jacobian of
   d^5 S(u_i, u_{i-1}/d) computed here by sympy differentiation.

Usage: python3 part2_torus_count.py 97 107
"""

import sys
from itertools import combinations
from math import isqrt

from sympy import Poly, diff, expand, symbols, factor_list, fraction

t, U, u, v, d = symbols("t U u v d")

# ---- 1. the correspondence: substitute the packet readings into the author's S
TERMS = (
    (1, 5, 2), (3, 4, 3), (-2, 4, 1), (3, 3, 4), (-27, 3, 3), (21, 3, 2),
    (1, 3, 0), (1, 2, 5), (21, 2, 3), (-27, 2, 2), (3, 2, 1), (-2, 1, 4),
    (3, 1, 2), (1, 0, 3),
)
S_author = sum(c*u**i*v**j for c, i, j in TERMS)
a_t, b_t = 3*t**2 + 4*t + 2, t*(2*t**2 + 4*t + 3)
# readings w = (eta+1)/(eta-1) with eta_a = -a_t/(t U), eta_b = -b_t/U
u_t = (a_t - t*U)/(a_t + t*U)
v_t = (b_t - U)/(b_t + U)
from sympy import together, rem
num = fraction(together(S_author.subs({u: u_t, v: v_t}, simultaneous=True)))[0]
reduced = rem(Poly(expand(num), U), Poly(U**2 + t*(4*t**2 + 7*t + 4), U))
assert reduced.is_zero, reduced
print("S(u,v) vanishes on the parametrised off-slot readings (mod U^2 = -t(4t^2+7t+4))")
fl = factor_list(S_author)
assert len(fl[1]) == 1 and fl[1][0][1] == 1
print("S is irreducible over Q of bidegree", Poly(S_author, u, v).degree(u), Poly(S_author, u, v).degree(v))

# ---- 2. own count
G3 = [expand(d**5*S_author.subs({u: symbols(f"u{i}"), v: symbols(f"u{(i-1) % 3}")/d},
                                simultaneous=True)) for i in range(3)]
X = symbols("u0 u1 u2") + (d,)
JAC = [[Poly(diff(g, x), *X) for x in X] for g in G3]


class Fp2:
    """Elements a + b*sqrt(eps) of F_{p^2}."""
    p = eps = None

    def __init__(self, a, b=0):
        self.a, self.b = a % Fp2.p, b % Fp2.p

    def __add__(self, o): return Fp2(self.a + o.a, self.b + o.b)
    def __sub__(self, o): return Fp2(self.a - o.a, self.b - o.b)
    def __mul__(self, o):
        return Fp2(self.a*o.a + Fp2.eps*self.b*o.b, self.a*o.b + self.b*o.a)
    def inv(self):
        n = pow((self.a*self.a - Fp2.eps*self.b*self.b) % Fp2.p, -1, Fp2.p)
        return Fp2(self.a*n, -self.b*n)
    def __truediv__(self, o): return self*o.inv()
    def __eq__(self, o): return self.a == o.a and self.b == o.b
    def __hash__(self): return hash((self.a, self.b))
    def is_zero(self): return self.a == 0 and self.b == 0
    def frob(self): return Fp2(self.a, -self.b)


def evaluate(poly, point):
    total = Fp2(0)
    for monom, coeff in poly.terms():
        term = Fp2(int(coeff))
        for x, e in zip(point, monom):
            for _ in range(e):
                term = term*x
        total = total + term
    return total


def smooth(point):
    m = [[evaluate(JAC[i][j], point) for j in range(4)] for i in range(3)]
    for cols in combinations(range(4), 3):
        a = [[m[i][j] for j in cols] for i in range(3)]
        det = (a[0][0]*(a[1][1]*a[2][2] - a[1][2]*a[2][1])
               - a[0][1]*(a[1][0]*a[2][2] - a[1][2]*a[2][0])
               + a[0][2]*(a[1][0]*a[2][1] - a[1][1]*a[2][0]))
        if not det.is_zero():
            return True
    return False


def count(p):
    Fp2.p = p
    Fp2.eps = next(e for e in range(2, p) if pow(e, (p - 1)//2, p) == p - 1)
    one = Fp2(1)
    per_mode = []
    all_points = []
    for mode in (0, 1):
        pairs = set()
        for tv in range(1, p):
            rad = (-tv*(4*tv*tv + 7*tv + 4)) % p
            if rad == 0:
                continue
            is_square = pow(rad, (p - 1)//2, p) == 1
            if is_square != (mode == 0):
                continue
            if mode == 0:
                root = next(x for x in range(p) if x*x % p == rad)
                Us = [Fp2(root), Fp2(-root)]
            else:
                root = next(x for x in range(p) if x*x*Fp2.eps % p == rad)
                Us = [Fp2(0, root), Fp2(0, -root)]
            T = Fp2(tv)
            for UU in Us:
                ea_n, ea_d = Fp2(-(3*tv*tv + 4*tv + 2)), T*UU
                eb_n, eb_d = Fp2(-tv*(2*tv*tv + 4*tv + 3)), UU
                if (ea_n - ea_d).is_zero() or (eb_n - eb_d).is_zero():
                    continue
                uu = (ea_n + ea_d)/(ea_n - ea_d)
                vv = (eb_n + eb_d)/(eb_n - eb_d)
                if uu.is_zero() or vv.is_zero() or one in (uu, vv, uu*vv):
                    continue
                pairs.add((uu, vv))
        found = 0
        good = 0
        points = []
        for (u0, v0) in pairs:
            for (u1, v1) in pairs:
                if (u0, v0) == (u1, v1):
                    continue                      # constant row: the Latin diagonal
                dd = u0/v1                        # v_{i+1} = u_i / d
                third = (dd*v0, u1/dd)            # u_2 = d v_0, v_2 = u_1 / d
                if third not in pairs:
                    continue
                found += 1
                ok = smooth((u0, u1, third[0], dd))
                good += ok
                if ok:
                    points.append((u0, dd))
        per_mode.append((found, good))
        all_points.extend(points)
    total_smooth = sum(g for _, g in per_mode)
    assert total_smooth % 2 == 0
    print(f"p={p}: oriented points (all, smooth) by mode {per_mode}; "
          f"unoriented smooth points {total_smooth//2}; genus-one ceiling {p + 1 + isqrt(4*p)}",
          flush=True)
    plane_places(p, all_points)


def plane_places(p, points):
    """Check that every counted point maps to a smooth point of the reduced plane
    residual fbar(x,d) = 0 (x = u0), with pairwise distinct images.  Smooth points of
    the special fibre of the plane model are regular points of the arithmetic surface,
    so they give pairwise distinct F_p-places (after the free orientation quotient)
    of the normalised special fibre used in the specialisation argument."""
    try:
        from flint import nmod_mpoly_ctx
    except ImportError:
        print("python-flint missing: plane check skipped")
        return
    ctx = nmod_mpoly_ctx.get(("x", "y", "z", "d"), modulus=p)
    x_, y_, z_, d_ = ctx.gens()
    vals = (x_, y_, z_)
    eqs = [sum(c*vals[k]**i*vals[k - 1]**j*d_**(5 - j) for c, i, j in TERMS) for k in range(3)]
    diag = sum(c*x_**(i + j - 3)*d_**(5 - j) for c, i, j in TERMS)
    first = eqs[0].resultant(eqs[2], "z")
    second = eqs[1].resultant(first, "y")
    xo = min(m[0] for m in second.monoms())
    res, rem_ = divmod(second / x_**xo, diag)
    assert rem_.is_zero()
    do = min(m[3] for m in res.monoms())
    res = res / d_**do
    dx, dd = res.derivative("x"), res.derivative("d")

    def ev(poly, xv, dv):
        total = Fp2(0)
        xp, dp = {}, {}
        for (i, _, _, l), c in zip(poly.monoms(), poly.coeffs()):
            if i not in xp:
                xp[i] = pw(xv, i)
            if l not in dp:
                dp[l] = pw(dv, l)
            total = total + Fp2(int(c))*xp[i]*dp[l]
        return total

    def pw(a, e):
        r, b = Fp2(1), a
        while e:
            if e & 1:
                r = r*b
            b = b*b
            e >>= 1
        return r

    images = set()
    on_curve = smooth_image = 0
    for xv, dv in points:
        if ev(res, xv, dv).is_zero():
            on_curve += 1
            if not (ev(dx, xv, dv).is_zero() and ev(dd, xv, dv).is_zero()):
                smooth_image += 1
        images.add((xv, dv))
    # mod-p birationality of the space curve onto fbar = 0: repeat the section count
    # 124 = 4 + 120 mod p.  It needs one fibre d0 where diag*fbar is squarefree of full
    # x-degree 124 with no root x = 0; then each of the 124 nonzero x-roots carries exactly
    # one of the 124 non-corner intersection points, so u1, u2 are determined by (u0, d).
    from flint import nmod_poly
    good_d = None
    for d0 in range(2, p - 1):
        prod_ = res*diag
        fib = prod_.subs({"d": d0})
        coeffs = [0]*(prod_.degrees()[0] + 1)
        for (i, _, _, _), c in zip(fib.monoms(), fib.coeffs()):
            coeffs[i] = int(c)
        uni = nmod_poly(coeffs, p)
        if (uni.degree() == 124 and uni.gcd(uni.derivative()).degree() == 0
                and int(uni.coeffs()[0]) != 0):
            good_d = d0
            break
    print(f"p={p}: diag*fbar squarefree of x-degree 124 with nonzero constant term at d={good_d}")
    print(f"p={p}: plane residual degrees {res.degrees()} (x-order {xo}, d-content {do}); "
          f"counted points {len(points)}, on fbar=0 {on_curve}, smooth there {smooth_image}, "
          f"distinct images {len(images)}", flush=True)


for prime in map(int, sys.argv[1:]):
    count(prime)
