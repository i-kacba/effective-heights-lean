"""Referee check 5: the rank-one packet height bound from Viada, arXiv:1609.04615.

Constants as printed in Proposition 5.1 (p. 14) and in the last display of its
proof (p. 18) of the arXiv version:
  C3(N,s)   = 3^N N! (12^(N-1) 2)^s
  C1(N,s)   = N (N-s+1) C3(N,s)
  C2(m)     = m^3 (2m!)^4 / 2^(4m-5)                       [C2(1) = 32]
  C4(N,s,m) = C1 C2 N^2 s 2^(N+2) (2 (2N)^(2N))^(2/m) / (omega_{2(N-s)} omega_{2s})
  omega_2n  = pi^n / n!
  deg(H+P) <= C3 |D_K|^s T,
  h2(H+P)  <= C4 |D_K|^(N/2+s+2) T^(1-N/(ms)) hhat(P) + C1 C(E) |D_K|^s T.
Arithmetic Bezout (Thm 2.2) constant:
  C0(d1,d2,m) = sum_{i<=d1, j<=d2} 1/(2(i+j+1)) + (m - (d1+d2)/2) log 2.
Height comparison (Prop. 2.1): |h2(P) - hhat(P)| <= N C(E).
Zhang (Thm 2.3): h2(X)/deg X <= (1 + dim X) mu2(X).

The script computes rigorous rational UPPER bounds (pi > 314159/100000,
sqrt(3) < 17321/10000, log 2 < 69315/100000, log 35 < 3.5554, log 432 < 6.0685)
for the bound of the geometry report's section 6, once with the constants as
printed by Viada and once with the constants used in classical/geometry/height_bound.py.
"""

from fractions import Fraction as F
from math import factorial, log, log10

PI_LOW = F(314159, 100000)
SQRT3_UP = F(17321, 10000)
LOG2_UP = F(69315, 100000)
LOG35_UP = F(35554, 10000)
LOG432_UP = F(60685, 10000)

assert float(PI_LOW) < 3.141592653589793 and float(SQRT3_UP) > 3 ** 0.5
assert float(LOG2_UP) > log(2) and float(LOG35_UP) > log(35) and float(LOG432_UP) > log(432)

N, s, m, DK = 3, 2, 1, 3
delta = 3 ** N * factorial(N)              # Segre degree of E^3 and of the packet divisor S
assert delta == 162


def C0(d1, d2, mm):
    return sum(F(1, 2 * (i + j + 1)) for i in range(d1 + 1) for j in range(d2 + 1)) \
        + (mm - F(d1 + d2, 2)) * LOG2_UP


def bound(C2, s_factor, last_power, CE, c0_big, c0_small):
    C3 = 3 ** N * factorial(N) * (12 ** (N - 1) * 2) ** s
    C1 = N * (N - s + 1) * C3
    omega_product_low = PI_LOW ** 3 / 2      # omega_2 * omega_4 = pi * pi^2/2
    C4_up = C1 * C2 * N ** 2 * s_factor * last_power / omega_product_low
    A_up = C4_up * DK ** 5 * SQRT3_UP        # |D_K|^(N/2+s+2) = 3^5.5
    B0 = C1 * CE * DK ** s
    D0 = C3 * DK ** s
    h2S = delta * (12 * CE + 13 * LOG35_UP + c0_big)
    t = max(F(1), (2 * A_up * delta) ** 2)
    hb = 2 * t * (delta * B0 + D0 * (h2S + c0_small * delta)) + 2 * N * CE
    return dict(C3=C3, C1=C1, A=A_up, B0=B0, D0=D0, h2S=h2S, t=t, bound=hb)


def log10_fraction(x):
    return log10(x.numerator) - log10(x.denominator)


if __name__ == '__main__':
    CE = 4 + LOG432_UP / 4                   # h_W(Delta) = log 432, j = 0, A = 0, B = 1
    c0_big, c0_small = C0(3, 25, 26), C0(2, 1, 26)
    print(f'C(E) < {float(CE):.5f};  C0(3,25,26) < {float(c0_big):.4f};  C0(2,1,26) < {float(c0_small):.4f}')

    viada = bound(C2=32, s_factor=s * 2 ** (N + 2), last_power=(2 * (2 * N) ** (2 * N)) ** 2,
                  CE=CE, c0_big=c0_big, c0_small=c0_small)
    print(f'h2(S) < {float(viada["h2S"]):.1f}')
    print(f'Viada constants as printed:  A < 10^{log10_fraction(viada["A"]):.3f},  '
          f't < 10^{log10_fraction(viada["t"]):.3f},  hhat(P) < 10^{log10_fraction(viada["bound"]):.3f}')

    # the constants used in classical/geometry/height_bound.py (C2 = 16, s^(2N+2),
    # exponent 1/m, C(E) < 6, C0 bounds 64 and 28, log 35 < 4)
    report = bound(C2=16, s_factor=s ** (2 * N + 2), last_power=2 * (2 * N) ** (2 * N),
                   CE=F(6), c0_big=F(64), c0_small=F(28))
    print(f'report constants:            A < 10^{log10_fraction(report["A"]):.3f},  '
          f't < 10^{log10_fraction(report["t"]):.3f},  hhat(P) < 10^{log10_fraction(report["bound"]):.3f}')
    print(f'ratio of the A constants (printed / report): {float(viada["A"] / report["A"]):.1f}'
          f'  (= 6^6 = {6 ** 6} up to the different rational bounds for pi and sqrt 3)')

    corrected = viada['bound']
    assert 10 ** 64 < corrected < 10 ** 65
    print('corrected rigorous upper bound: hhat(P) < 10^65 (Viada normalisation)')
    # with the report's own coarse roundings (pi > 3, sqrt 3 < 2, C(E) < 6, ...)
    coarse = bound(C2=32, s_factor=s * 2 ** (N + 2), last_power=(2 * (2 * N) ** (2 * N)) ** 2,
                   CE=F(6), c0_big=F(64), c0_small=F(28))
    print(f'  (same with the report-level coarse constants except pi, sqrt 3: '
          f'10^{log10_fraction(coarse["bound"]):.3f})')
    # the report's 2*10^56 cannot be obtained from the printed constants
    assert corrected > 2 * 10 ** 56
    print('all assertions passed')
