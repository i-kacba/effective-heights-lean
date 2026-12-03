"""Checks the polynomial part of the construction using SymPy."""

from itertools import permutations
from sympy import Matrix, expand, eye, symbols

m, r, s, u, v, z = symbols('m r s u v z')
p = (m, m + r, m + s)
q = (0, -u, -v)
value = {(i, j): p[i] - q[j] for i in range(3) for j in range(3)}
cells = tuple(value)

def elementary_two(a):
    return a[0]*a[1] + a[0]*a[2] + a[1]*a[2]


def product_three(a):
    return a[0]*a[1]*a[2]


magic_sum = sum(p) - sum(q)
e2 = elementary_two(p) - elementary_two(q)
e3 = product_three(p) - product_three(q)
discriminant = e2**2 - 4*magic_sum*e3

p_centered = [a - (2*sum(p) - sum(q))/3 for a in p]
q_centered = [a + (sum(p) - 2*sum(q))/3 for a in q]
centered = p_centered + q_centered
assert expand(sum(centered)) == 0
assert expand(discriminant - sum(a**4 for a in centered) + sum(a**2 for a in centered)**2/4) == 0

trace = {}
for i, j in cells:
    row_arms = [value[i, k] for k in range(3) if k != j]
    column_arms = [value[k, j] for k in range(3) if k != i]
    b = row_arms[0]*row_arms[1]
    e = column_arms[0]*column_arms[1]
    ell = b + e - magic_sum*value[i, j]
    trace[i, j] = ell
    cross = (2*magic_sum*p[i]-e2-z)*(2*magic_sum*q[j]-e2+z)
    assert expand(cross - 2*magic_sum*value[i, j]*(ell+z) - discriminant + z**2) == 0
    assert expand(ell**2 - 4*b*e - discriminant) == 0

for perm in permutations(range(3)):
    l0, l1, l2 = [trace[i, perm[i]] for i in range(3)]
    assert expand(l0*l1 + l0*l2 + l1*l2 + discriminant) == 0
    for i in range(3):
        j, k = [j for j in range(3) if j != i]
        off_diagonal_product = value[j, perm[k]]*value[k, perm[j]]
        assert expand(2*off_diagonal_product + trace[j, perm[j]] + trace[k, perm[k]]) == 0

arm_matrix = Matrix([[int((i == k) != (j == l)) for k, l in cells] for i, j in cells])
assert all(entry % 3 == 0 for entry in (arm_matrix - eye(9))**3)
assert arm_matrix.det() % 3 == 1
print('grid identities, all six packets, and the nine-phase inverse verified')

# Split the pair-fibre coefficient test into the four ordinate charts.
y1, y2, y3 = symbols('y1 y2 y3')
charts = ((y1, 1, y2, 1), (1, 0, y2, 1), (y1, 1, 1, 0), (1, 0, 1, 0))
coefficients = [(a1*b2 + b1*a2, a1*a2 + 16*b1*b2) for a1, b1, a2, b2 in charts]
assert coefficients == [(y1 + y2, y1*y2 + 16), (1, y2), (1, y1), (0, 1)]
assert expand(coefficients[0][1].subs(y2, -y1) - (4-y1)*(4+y1)) == 0

for yi, yj, yk in ((y1, y2, y3), (y2, y1, y3), (y3, y1, y2)):
    assert expand((yi+yj)*(yi+yk) - (yi**2-16) - (yi*yj+yi*yk+yj*yk+16)) == 0

# The positive rank-two family has P_a + P_b = P_c.
a, b, c = symbols('a b c')
conic_value = (a*a+a*b+b*b)/(a+b)
secant_slope = -2*(a+b)
x_a, y_a = 4*b*c, 4*(a**3-b**3-c**3)
x_b, y_b = 4*a*c, 4*(b**3-a**3-c**3)
x_c, y_c = 4*a*b, 4*(c**3-a**3-b**3)
assert (y_b-y_a-secant_slope*(x_b-x_a)).subs(c, conic_value).cancel() == 0
assert (secant_slope**2-x_a-x_b-x_c).subs(c, conic_value).cancel() == 0
assert (secant_slope*(x_a-x_c)-y_a-y_c).subs(c, conic_value).cancel() == 0
packet_discriminant = (a**3-b**3-c**3)**2 - 4*b**3*c**3
reading = ((a*b)**3/packet_discriminant).subs(c, conic_value).subs(b, 1)
first_reading, second_reading = [reading.subs(a, parameter) for parameter in (1, 2)]
assert first_reading.is_Rational and second_reading.is_Rational
assert first_reading != second_reading
print('packet pair fibres and the rank-two conic identity verified')
