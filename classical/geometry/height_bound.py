"""Packet height bound using the constants printed in Viada, Proposition 5.1.

Referee repair: C2(1)=32, the middle factor is s*2**(N+2), and the last
factor has exponent 2/m. The Chow-height bound uses exact rational estimates.
"""

from fractions import Fraction as Q
from math import factorial


def log_upper(x, terms=24):
    z = (x - 1) / (x + 1)
    partial_sum = sum(z**(2*k+1) / (2*k+1) for k in range(terms))
    remainder = z**(2*terms+1) / ((2*terms+1)*(1-z*z))
    return 2 * (partial_sum + remainder)


log2 = Q(69315, 100000)
log35 = Q(35554, 10000)
log432 = Q(60685, 10000)
assert log_upper(Q(2)) < log2
assert 5*log_upper(Q(2)) + log_upper(Q(35, 32)) < log35
assert 4*log_upper(Q(2)) + 3*log_upper(Q(3)) < log432

pi_lower = Q(314159, 100000)
sqrt3_upper = Q(17321, 10000)
# Machin's identity, with an even alternating partial sum for arctan(1/5).
assert 16*sum(Q((-1)**k, (2*k+1)*5**(2*k+1)) for k in range(6)) - Q(4, 239) > pi_lower
assert sqrt3_upper**2 > 3


def bezout(d1, d2, ambient):
    return sum(Q(1, 2*(i+j+1)) for i in range(d1+1) for j in range(d2+1)) + (
        ambient-Q(d1+d2, 2)
    )*log2


N, s = 3, 2
DEGREE = 3**N * factorial(N)
CE = 4 + log432/4
CHOW_HEIGHT = DEGREE*(12*CE + 13*log35 + bezout(3, 25, 26))

c3 = 3**N * factorial(N) * (2*12**(N-1))**s
c1 = N * (N-s+1) * c3
translate_degree = c3 * 3**s
translate_constant = c1 * CE * 3**s
omega_product = pi_lower**3 / 2
c4 = c1 * 32 * N**2 * s * 2**(N+2) * (2*(2*N)**(2*N))**2 / omega_product
translate_height = c4 * 3**5 * sqrt3_upper
parameter = max(1, (2 * translate_height * DEGREE)**2)
height_bound = 2 * parameter * (
    DEGREE * translate_constant + translate_degree * (CHOW_HEIGHT + bezout(2, 1, 26)*DEGREE)
) + 2*N*CE

assert CHOW_HEIGHT < 20476
assert height_bound < 92*10**63 < 10**65
print('Chow height upper bound < 20476')
print('Packet rank-one height upper bound < 9.2e64 < 1e65 (Viada normalisation)')
