"""Independent recomputation of the 'direct explicit corollary' (1) of Viada, arXiv:1609.04615, Prop. 5.1,
with Philippon's arithmetic Bezout (Viada Thm 2.2) and Viada Prop. 2.1, on E: y^2 = x^3 + 1 (D_K = -3).

   hhat(P) <= 2T { d B + Dg (h2(V) + C0 d) } + 2 N C(E),   T = max(1, (2 A d)^(1/alpha)),  alpha = N/(m s) - 1,
   Dg = C3 |D_K|^s,  B = C5 |D_K|^s = C1 C(E) |D_K|^s,  A = C4 |D_K|^(N/2+s+2),
   C3 = 3^N N! (12^(N-1) 2)^s,  C1 = N (N-s+1) C3,  C2(m) = m^3 ((2m)!)^4 / 2^(4m-5)   [Viada's statement; the report prints m^(4m-5)],
   C4 = C1 C2 N^2 s 2^(N+2) (2 (2N)^(2N))^(2/m) / (omega_{2(N-s)} omega_{2s}),  omega_{2n} = pi^n / n!,
   C0(d1,d2,M) = sum_{i<=d1, j<=d2} 1/(2(i+j+1)) + (M - (d1+d2)/2) log 2,  M = 3^N - 1,
   C(E) = (h(Delta) + 3 h(j))/4 + (h(A) + h(B))/2 + 4 = log(432)/4 + 4.
Illustrative Chow height h2(V) = deg V, as in the report.  Run: python viada_bound.py (needs mpmath)
"""
from mpmath import mp, mpf, log, log10, pi, factorial, power

mp.dps = 40


def bound(N, m, s, k, d, h2=None, report_c2=False):
    d = mpf(d)
    h2 = d if h2 is None else mpf(h2)
    CE = log(432)/4 + 4
    DK = 3
    C3 = power(3, N)*factorial(N)*power(2*power(12, N - 1), s)
    C1 = N*(N - s + 1)*C3
    C2 = power(m, 3)*power(factorial(2*m), 4)/power(m if report_c2 else 2, 4*m - 5)
    om = lambda n: power(pi, n)/factorial(n)
    C4 = C1*C2*N**2*s*power(2, N + 2)*power(2*power(2*N, 2*N), mpf(2)/m)/(om(N - s)*om(s))
    Dg = C3*power(DK, s)
    B = C1*CE*power(DK, s)
    A = C4*power(DK, mpf(N)/2 + s + 2)
    C0 = sum(mpf(1)/(2*(i + j + 1)) for i in range(k + 1) for j in range(N - s + 1)) \
        + (power(3, N) - 1 - mpf(k + N - s)/2)*log(2)
    alpha = mpf(N)/(m*s) - 1
    assert alpha > 0, "needs m s < N"
    T = max(mpf(1), power(2*A*d, 1/alpha))
    return 2*T*(d*B + Dg*(h2 + C0*d)) + 2*N*CE


cases = [
    ("packet surface, N=3, m=1, s=2, deg 162", 3, 1, 2, 2, 162),
    ("W, N=9, m=1, s=6, deg 1e4", 9, 1, 6, 4, 10**4),
    ("W, N=9, m=1, s=6, deg 1e6", 9, 1, 6, 4, 10**6),
    ("W, N=9, m=1, s=6, deg 1e9", 9, 1, 6, 4, 10**9),
    ("W, N=9, m=1, s=6, Segre degree 3^4*472392", 9, 1, 6, 4, 81*472392),
    ("W, N=9, m=1, s=6, ceiling 3^9*9!", 9, 1, 6, 4, 3**9*362880),
    ("W, N=9, m=1, s=8, deg 1e6", 9, 1, 8, 4, 10**6),
    ("W, N=9, m=2, s=4, deg 1e6", 9, 2, 4, 4, 10**6),
]
print(f"{'case':48s} {'Viada C2':>10s} {'report C2':>10s}")
for name, N, m, s, k, d in cases:
    print(f"{name:48s} {float(log10(bound(N, m, s, k, d))):10.2f} {float(log10(bound(N, m, s, k, d, report_c2=True))):10.2f}")
print("packet surface with the Chow-height bound h2(S) < 30456 of classical/geometry: log10 =",
      round(float(log10(bound(3, 1, 2, 2, 162, 30456))), 2), "(that report prints < 2e56)")
# scaling: for fixed (N,m,s) the bound is ~ d^(1/alpha) * d = d^(ms/(N-ms)) * d (with h2 ~ d)
print("slope check, W m=1 s=6: d -> 100 d multiplies the bound by 10^%.2f (expected 10^6)" %
      float(log10(bound(9, 1, 6, 4, 10**8)/bound(9, 1, 6, 4, 10**6))))
