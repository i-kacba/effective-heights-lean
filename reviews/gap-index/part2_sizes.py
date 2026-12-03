"""Orders of magnitude in PART2 section 3 (plain Python).

A_n: Segre degree of a first cut; B_n = A_n^((n^2 2^n + 1)^2): Remond degree bound;
h! B_n^h with h = n - 8: largest coefficient bound used in the prescription Z_{n,10}.
"""
from math import factorial, log10

for n, A in ((18, 18**3 * 15 * 3**10), (27, 72**3 * 25 * 6 * 3**10)):
    e = (n * n * 2**n + 1) ** 2
    log_B = e * log10(A)
    h = n - 8
    print(f'n={n}: A_n={A}, exponent={e:.4e}, log10 B_n={log_B:.4e}, '
          f'log10(h! B_n^h) at h={h}: {log10(factorial(h)) + h * log_B:.4e}')
