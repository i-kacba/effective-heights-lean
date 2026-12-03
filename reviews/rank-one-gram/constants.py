"""Exact rational certificate for the assembly of the rank-one Gram constants.

Every logarithm is enclosed by rational bounds from log x = 2 atanh((x-1)/(x+1)) with an explicit
tail bound, and sqrt(8) by integer square roots. The script proves, in exact arithmetic,

  rho_lo := -log 3 - (L_+ + 2 U_0) - (1/6) log(65536*20*J^2)                  >= -4.488378
  rho_hi := (2/3) log 2 + (U_0 + 2 L_+) + (1/6) log(4*5324)                    <=  2.752168
  xi_lo  := -(1/4) log 3 - L_+                                                 >= -0.521588
  xi_hi  := (1/3) log 2 + U_0                                                  <=  0.366205

with L_+ = (log 2 + (1/2) log(11/10))/3, U_0 = log(3/2)/3, J = 2 + sqrt 8, and then the two
projected constants 0.521588 + 2.752168/2 = 1.897672 and 0.521588 + 4.488378 = 5.009966.
Run: python3 -B constants.py
"""
from fractions import Fraction as Q
from math import isqrt

TERMS = 60


def atanh_log(x):
    """Rational (lo, hi) enclosing log x for rational 1 <= x <= 2, via 2 atanh((x-1)/(x+1))."""
    z = (x - 1) / (x + 1)
    s = sum(2 * z ** (2 * k + 1) / (2 * k + 1) for k in range(TERMS))
    tail = 2 * z ** (2 * TERMS + 1) / ((2 * TERMS + 1) * (1 - z * z))
    return s, s + tail


def log_bounds(x):
    """Rational (lo, hi) with lo <= log x <= hi for rational x > 0 (range-reduced by powers of 2)."""
    x = Q(x)
    if x < 1:
        lo, hi = log_bounds(1 / x)
        return -hi, -lo
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    l2 = atanh_log(Q(2))
    y = atanh_log(x)
    return k * l2[0] + y[0], k * l2[1] + y[1]


def sqrt_bounds(n, digits=40):
    r = isqrt(n * 10 ** (2 * digits))
    return Q(r, 10 ** digits), Q(r + 1, 10 ** digits)


def add(*iv):
    return sum(a for a, _ in iv), sum(b for _, b in iv)


def scale(c, iv):
    a, b = c * iv[0], c * iv[1]
    return (a, b) if c >= 0 else (b, a)


log2, log3 = log_bounds(2), log_bounds(3)
Lp = scale(Q(1, 3), add(log2, scale(Q(1, 2), log_bounds(Q(11, 10)))))
U0 = scale(Q(1, 3), log_bounds(Q(3, 2)))
s8 = sqrt_bounds(8)
J = (2 + s8[0], 2 + s8[1])
logJ = (log_bounds(J[0])[0], log_bounds(J[1])[1])
d_lo = scale(Q(-1, 6), add(log_bounds(65536 * 20), scale(2, logJ)))      # (1/6) log(65536*20*J^2), negated
d_hi = scale(Q(1, 6), log_bounds(4 * 5324))
dxi_lo = scale(-1, add(Lp, scale(2, U0)))
dxi_hi = add(U0, scale(2, Lp))
R2 = (Q(0), Q(0)), scale(Q(2, 3), log2)          # lemma 1 endpoints
R3 = scale(-1, log3), (Q(0), Q(0))               # lemma 2 endpoints

rho_lo = add(R2[0], R3[0], dxi_lo, d_lo)
rho_hi = add(R2[1], R3[1], dxi_hi, d_hi)
xi_lo = add(scale(Q(-1, 4), log3), scale(-1, Lp))
xi_hi = add(scale(Q(1, 3), log2), U0)


def show(name, iv):
    w = iv[1] - iv[0]
    print(f"{name}: [{float(iv[0]):.12f}, {float(iv[1]):.12f}]  (enclosure width {float(w):.1e})")


for name, iv in [("delta_inf lower endpoint", d_lo), ("delta_inf upper endpoint", d_hi),
                 ("DXi_inf lower endpoint", dxi_lo), ("DXi_inf upper endpoint", dxi_hi),
                 ("rho lower endpoint", rho_lo), ("rho upper endpoint", rho_hi),
                 ("xi lower endpoint", xi_lo), ("xi upper endpoint", xi_hi)]:
    show(name, iv)

claims = [
    ("rho lower endpoint >= -4.488378", rho_lo[0] >= Q(-4488378, 10 ** 6), rho_lo[0] - Q(-4488378, 10 ** 6)),
    ("rho upper endpoint <= 2.752168", rho_hi[1] <= Q(2752168, 10 ** 6), Q(2752168, 10 ** 6) - rho_hi[1]),
    ("xi lower endpoint >= -0.521588", xi_lo[0] >= Q(-521588, 10 ** 6), xi_lo[0] - Q(-521588, 10 ** 6)),
    ("xi upper endpoint <= 0.366205", xi_hi[1] <= Q(366205, 10 ** 6), Q(366205, 10 ** 6) - xi_hi[1]),
    ("0.521588 + 2.752168/2 == 1.897672", Q(521588, 10 ** 6) + Q(2752168, 2 * 10 ** 6) == Q(1897672, 10 ** 6), 0),
    ("0.521588 + 4.488378 == 5.009966", Q(521588, 10 ** 6) + Q(4488378, 10 ** 6) == Q(5009966, 10 ** 6), 0),
    # numerical facts used in the written proof of the real estimate
    ("(7/8)z^2 - sqrt5 z + 1 > 0 at z = 2, i.e. 81 > 80", Q(9, 2) ** 2 > 20, 0),
    ("2*5^(2/3) + 5 <= 11, i.e. 25 <= 27", 25 <= 27, 0),
    ("4/(J-4) = J, i.e. J^2 - 4J - 4 = 0 for J = 2+sqrt 8", (2 + s8[0]) ** 2 - 4 * (2 + s8[0]) - 4 < 0 < (2 + s8[1]) ** 2 - 4 * (2 + s8[1]) - 4, 0),
]
ok = True
for text, holds, margin in claims:
    print(f"{'PASS' if holds else 'FAIL'}  {text}" + (f"  (margin {float(margin):.3e})" if margin else ""))
    ok &= bool(holds)
print("ALL PASS" if ok else "SOME FAIL")
