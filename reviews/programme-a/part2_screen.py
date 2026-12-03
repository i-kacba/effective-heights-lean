"""Referee checks for PART2 sections 1-2: invariants, monotonicity, the A/B exclusion.

Independent of the author's scripts: every invariant is recomputed from the mark
formula x_a = 4bc, y_a = 4(a^3-b^3-c^3), D = (a^3-b^3-c^3)^2 - 4b^3c^3.
Run with a Python that has sympy:  python3 part2_screen.py
"""

from fractions import Fraction
from sympy import (Rational, cancel, diff, expand, factor, factor_list, fraction,
                   simplify, sqrt, symbols, Poly, real_roots, nroots, together)

t, u, r, p, s, q, U, T, z, v = symbols("t u r p s q U T z v")


def disc(a, b, c):
    return (a**3 - b**3 - c**3)**2 - 4*b**3*c**3


def inv(shape, slot):
    """z = x^3/(64 D) at a slot (0,1,2) of a projective packet (a,b,c)."""
    a, b, c = shape
    prod = (b*c, a*c, a*b)[slot]
    return cancel(prod**3/disc(a, b, c))


def ordinate(shape, slot):
    a, b, c = shape
    return [a**3 - b**3 - c**3, b**3 - a**3 - c**3, c**3 - a**3 - b**3][slot]


ok = []


def check(name, cond):
    assert cond, name
    ok.append(name)


# ---------------------------------------------------------------- section 1
Q = t**2 + t + 1
F4 = 4*t**2 + 7*t + 4
A_shape = (t*(t + 1), t + 1, Q)
check("A on mixed conic", expand(A_shape[2]*(A_shape[0] + A_shape[1])
      - A_shape[0]**2 - A_shape[0]*A_shape[1] - A_shape[1]**2) == 0)
check("A discriminant", expand(disc(*A_shape) + t**3*Q**2*F4) == 0)
# |y_a|^2/(16|D|) and |y_b|^2/(16|D|) as rational functions
Asq = cancel(ordinate(A_shape, 0)**2/(-disc(*A_shape)))
Bsq = cancel(ordinate(A_shape, 1)**2/(-disc(*A_shape)))
check("A(t)^2", cancel(Asq - (3*t**2 + 4*t + 2)**2/(t**3*F4)) == 0)
check("B(t)=A(1/t)", cancel(Bsq - Asq.subs(t, 1/t)) == 0)
num = fraction(cancel(diff(Asq, t)))[0]
check("sign A' numerator", factor(num).has(t**2 + 2*t + 2))
print("A'(t) numerator of (A^2)':", factor(num))
uu = cancel(A_shape[0]*A_shape[1]/(A_shape[0] + A_shape[1])**2)
check("positive slot invariant of A", cancel(4*inv(A_shape, 2)*(-1)
      - 4/((1 - uu)**2*(4 - uu))) == 0)
# x^3/(16|D|) = 4 z (with z = x^3/(64 D), D<0 gives the sign)

# circulant Latin levels: rows have the same (c,a,b) cyclically
L = (t*(t + 1), Q, t*Q)  # diagonal, forward, backward root levels
g = [[L[(c - r_) % 3] for c in range(3)] for r_ in range(3)]
for r_ in range(3):
    rows = [i for i in range(3) if i != r_]
    P = [g[rows[0]][c]*g[rows[1]][c] for c in range(3)]
    a, b, c = P[(r_ + 1) % 3], P[(r_ - 1) % 3], P[r_]
    check(f"Latin row {r_} conic", expand(c*(a + b) - a**2 - a*b - b**2) == 0)
cubes = [[expand(x**3) for x in row] for row in g]
sums = [sum(row) for row in cubes] + [sum(cubes[i][j] for i in range(3)) for j in range(3)]
check("Latin semi-magic", all(expand(x - sums[0]) == 0 for x in sums))

# ---------------------------------------------------------------- section 2 table
# line a=b+c, designated a
uC = symbols("uC", positive=True)
b_, c_ = symbols("b_ c_", positive=True)
line = (b_ + c_, b_, c_)
check("line invariant", simplify(16*inv(line, 0)/4
      - (4*uC/(9 - 4*uC)).subs(uC, b_*c_/(b_ + c_)**2)) == 0)
# conic c^2=a^2+ab+b^2 with a+b=1, ab=w: c=sqrt(1-w)
w = symbols("w", positive=True)
a_, bb_ = symbols("a_ bb_", positive=True)
e = (1 - w)**Rational(3, 2) - 1 + 3*w
check("conic e(u) monotone", simplify(2*w*diff(e, w) - 3*e
      - 3*(1 - w - sqrt(1 - w))) == 0)
# torsion quartic, a+b=1
F_shape = (r, 1 - r, symbols("cc"))
cc = F_shape[2]
sub = {cc**3: (1 - r + r**2)**2}
zF = [cancel(inv(F_shape, k).subs(cc, (1 - r + r**2)**Rational(2, 3))) for k in range(3)]
pp = r*(1 - r)
check("F positive invariant 4u/(1-u)^2 (r scale)", simplify(4*zF[2] - 4*pp/(1 - pp)**2) == 0)
check("F negative invariant (1-r)/r^2", simplify(zF[0] - (1 - r)/r**2) == 0)

# line negative slot, second conic negative slot, monotone decreasing
C_shape = (t + 1, t, 1)
rb = cancel(16*inv(C_shape, 1)/4)
check("line r_b", cancel(rb - 4*(t + 1)**3/(t**2*(9*t**2 + 14*t + 9))) == 0)
num = fraction(cancel(diff(rb, t)))[0]
print("line r_b' numerator:", factor(num))
D_shape = (2*t - 1, 1 - t**2, t**2 - t + 1)
check("D shape on conic", expand(D_shape[2]**2 - D_shape[0]**2 - D_shape[0]*D_shape[1]
      - D_shape[1]**2) == 0)
ra = cancel(16*inv(D_shape, 0)/4)
check("conic r_a", cancel(ra - 4*(1 - t)*(1 + t)**3/((2*t - 1)**2*(t**2 + 3*t + 5))) == 0)
num = fraction(cancel(diff(ra, t)))[0]
print("conic r_a' numerator:", factor(num))
# involution a<->b on the D parametrisation: fixed point a=b
print("D: a=b at", [x for x in real_roots(Poly(expand(D_shape[0] - D_shape[1]), t))])

# ---------------------------------------------------------------- C, D, E, F tables (z)
K = 9*t**2 + 14*t + 9
QD, HD = t**2 - t + 1, t**2 + 3*t + 5
check("C pos t/K", cancel(inv(C_shape, 0) - t/K) == 0)
check("C neg", cancel(inv(C_shape, 1) - (t + 1)**3/(t**2*K)) == 0)
check("D pos", cancel(inv(D_shape, 2) - (1 - t)*(t + 1)**3*(2*t - 1)/(QD**3*HD)) == 0)
check("D neg", cancel(inv(D_shape, 0) - (1 - t)*(t + 1)**3/((2*t - 1)**2*HD)) == 0)
E_shape = (q + 1, 2*symbols("tt"), q - 1)  # q = tt^3
tt = symbols("tt")
E_shape = (tt**3 + 1, 2*tt, tt**3 - 1)
check("E on torsion cubic", expand(E_shape[1]**3 - (E_shape[0] - E_shape[2])**2
      * (E_shape[0] + E_shape[2])) == 0)
zE = [cancel(inv(E_shape, k).subs(tt**3, q)) for k in range(3)]
zE = [cancel(x.subs(tt, q**Rational(1, 3))) for x in zE]
check("E invariants", all(simplify(a - b) == 0 for a, b in zip(
    zE, (2*q*(q - 1)/(q + 1)**2, (q**2 - 1)/4, 2*q*(q + 1)/(q - 1)**2))))

# ---------------------------------------------------------------- A/B crossing
pA = r*(1 - r)
A2 = (r, 1 - r, 1 - pA)
B2 = (t**3 + 2, 3*t, t**3 - 1)
check("A2 on conic", expand(A2[2]*(A2[0] + A2[1]) - A2[0]**2 - A2[0]*A2[1] - A2[1]**2) == 0)
check("B on identity cubic", expand(B2[1]**3 - (B2[0] - B2[2])**2*(B2[0] + 2*B2[2])) == 0)
check("D_A", expand(disc(*A2) + pA**3*(1 - pA)**2*(4 - pA)) == 0)
check("D_B", expand(disc(*B2) + 27*(t**3 - 1)**3*(t**3 + 3)) == 0)
M = -p**3 + 6*p**2 - 9*p + 3
shape_eq = fraction(cancel(inv(A2, 2) - inv(B2, 0)))[0]
target = expand(t**3*M.subs(p, pA) - 3)
check("A_c/B_a shape equation", cancel(shape_eq/target).is_number)
check("M(2-s)=s^3-3s+1", expand(M.subs(p, 2 - s) - (s**3 - 3*s + 1)) == 0)
Fq = U**3 - 3*U*T**2 + T**3
H = U**2 - U*T + T**2
J = U**3 - 6*U**2*T + 3*U*T**2 + T**3
check("F = t^3 M", expand(Fq.subs({U: s*t, T: t}) - t**3*(s**3 - 3*s + 1)) == 0)
check("J^2+3F^2=4H^3", expand(J**2 + 3*Fq**2 - 4*H**3) == 0)
X_, Y_ = symbols("X_ Y_")
check("Fermat map", cancel(((36 + Y_)/(6*X_))**3 + ((36 - Y_)/(6*X_))**3 - 1
      - (X_**3 - 432 - Y_**2)/X_**3*(-1)) == 0)
check("final factorisation", expand((s**2 - s + 1)**3 - 3*(s**3 - 3*s + 1)**2
      + (s - 2)*(s + 1)*(2*s - 1)*(s**3 + 3*s**2 - 6*s + 1)) == 0)
check("cubic has no rational root", all((s**3 + 3*s**2 - 6*s + 1).subs(s, x) != 0
      for x in (1, -1)))
check("M simple roots", Poly(M, p).discriminant() != 0)
check("M(1/4)=71/64", M.subs(p, Rational(1, 4)) == Rational(71, 64))
check("s^3-3s+1 no rational root", all((s**3 - 3*s + 1).subs(s, x) != 0 for x in (1, -1)))
# brute force: rational r of small height, t^3 = 3/M rational?


def is_cube(fr):
    from sympy import integer_nthroot
    if fr <= 0:
        fr = -fr
    n, d = fr.numerator, fr.denominator
    return integer_nthroot(n, 3)[1] and integer_nthroot(d, 3)[1]


hits = []
for den in range(1, 200):
    for nu in range(-400, 401):
        from math import gcd
        if gcd(nu, den) != 1:
            continue
        rr = Fraction(nu, den)
        pv = rr*(1 - rr)
        Mv = -pv**3 + 6*pv**2 - 9*pv + 3
        if Mv != 0 and is_cube(Fraction(3)/Mv):
            hits.append(rr)
check("brute force A/B rational points only r=0,1", sorted(hits) == [0, 1])

# other A/B slots: invariants f(r) and g_j(q)
fA = cancel(-inv(A2, 0))
check("f(r)", cancel(fA - (r**2 - r + 1)/(r**3*(r**2 - r + 4))) == 0)
gB = [cancel(-inv(B2, k)) for k in range(3)]
check("g_a,g_b,g_c", all(cancel(a - b.subs(q, t**3)) == 0 for a, b in zip(gB, (
    q/(q + 3), (q + 2)**3/(27*(q + 3)), q*(q + 2)**3/((q - 1)**3*(q + 3))))))
check("A slot c over s", cancel(-inv(A2, 2) - (1/(s**3 - 3*s + 2)).subs(s, 2 - pA)) == 0)

print(f"{len(ok)} checks passed")
for name in ok:
    print("  ok:", name)
