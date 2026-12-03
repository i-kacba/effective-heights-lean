"""Compute explicit counting constants and check the coefficient and reconstruction formulas."""
from fractions import Fraction as Q
from math import isqrt, prod

def cube_cutoff(eta):
    j = 0
    while 10 * (129 + 12 * j) > 9 * eta * 2**j:
        j += 1
    return j

def packing_constant_power(scale, degree, slack):
    """Least h with 1 + scale * sqrt(degree / (2 * slack)) <= 2**h."""
    h = 0
    while 2 * slack * (2**h - 1)**2 < scale**2 * degree:
        h += 1
    return h


def exception_constants(eta):
    """Exponents of two in the effective cube and square prefactors."""
    j = cube_cutoff(eta)
    cube_slack = eta - Q(129 + 12*j, 2**j)
    cube_h = packing_constant_power(49, 64, cube_slack)
    delta = eta / 2
    s = 1
    while (s - 1)**2 * delta < 16:
        s += 1
    prime_cutoff = s**5
    degree = 8 + 4*((prime_cutoff + 1)//2)
    square_slack = eta - 9*delta/5
    square_h = packing_constant_power(4, degree, square_slack)
    return 12 + 64*cube_h, 5 + degree*square_h


def exponential_interval(x, terms=24):
    """Bound exp(x) by its Taylor sum and a geometric bound for the tail."""
    term = total = Q(1)
    for k in range(1, terms + 1):
        term *= x / k
        total += term
    first_omitted = term * x / (terms + 1)
    assert 0 < x < terms + 2
    return total, total + first_omitted / (1 - x / (terms + 2))


def theta_estimates():
    # 3.14 < pi < 22/7 and sqrt(3) > 1.73 on the two reduced CM periods.
    assert Q(173, 100)**2 < 3
    assert exponential_interval(Q(314, 100)*Q(173, 100))[0] > 200
    assert exponential_interval(Q(44, 7))[1] < 600
    assert Q(99, 100)**24 > Q(1, 2)
    assert exponential_interval(Q(278, 100))[0] > 16
    assert Q(1, 2) + 96*Q(278, 100) < 268
    assert 3*268 < 1024 and 2**34 * 1024 * 4608 < 2**57


def hermite_bound(r, ratio):
    # gamma_r^r for 1 <= r <= 8
    powers = (1, Q(4, 3), 2, 4, 8, Q(64, 3), 64, 256)
    squared = powers[r - 1] * Q(ratio)**r
    return isqrt(squared.numerator // squared.denominator)

def cube_inverse(c):
    cells = range(3)
    v = [[prod(c[i][k] * c[k][j] for k in cells) // c[i][j]**2
          for j in cells] for i in cells]
    def inverse_array(t):
        return [[prod(t[i]) * prod(t[k][j] for k in cells) / t[i][j]
                 for j in cells] for i in cells]
    invariants = [[Q(4 * u**3, -23) for u in row] for row in v]
    a = inverse_array(invariants)
    assert all(a[i][j] / a[0][0] == Q(c[i][j], c[0][0])**6
               for i in cells for j in cells)

def square_inverses(r, t):
    rows = {i: r + i*t for i in (-1, 0, 1)}
    cols = {j: (r+j)/t for j in (-1, 0, 1)}
    diag = {s: r/(t+s) for s in (-1, 1)}
    checked = 0
    for i, x in rows.items():
        for k, y in rows.items():
            if k > i:
                assert (y-x)/(k-i) == t and x-i*t == r
                checked += 1
        for j, y in cols.items():
            assert (x+j)/(y+i) == t and x-i*t == r
            checked += 1
    for j, x in cols.items():
        for k, y in cols.items():
            if k > j:
                assert (k-j)/(y-x) == t and x*t-j == r
                checked += 1
    for s, u in diag.items():
        for i, x in rows.items():
            assert (x-s*u)/(u+i) == t and u*(t+s) == r
            checked += 1
        for j, y in cols.items():
            assert (s*u+j)/(y-u) == t and u*(t+s) == r
            checked += 1
    assert (diag[-1]+diag[1])/(diag[-1]-diag[1]) == t
    assert checked + 1 == 28

if __name__ == "__main__":
    cube_inverse([[2, 3, 5], [7, 11, 13], [17, 19, 23]])
    for r, t in [(Q(25, 4), Q(3, 2)), (Q(19), Q(7)), (Q(10), Q(2))]:
        square_inverses(r, t)
    # Both bounds for the full rational cube lattice at their crossover.
    x = 36*(Q(74, 1000) + Q(265, 1000))
    assert 2*x + Q(635, 1000) < 339*Q(74, 1000)
    assert 1+x < 200*Q(74, 1000)
    for eta in (Q(1), Q(1, 10), Q(1, 100)):
        j = cube_cutoff(eta)
        print(f"eta={eta}, cube delta=1/{2**j}, cube B4={hermite_bound(4, 339*2**j):,}")
    for eta in (Q(1, 10), Q(1, 100)):
        cube, square = exception_constants(eta)
        print(f"eta={eta}: cube C=2^{cube:,}, square C=2^{square:,}")
    theta_estimates()
    pb = [hermite_bound(r, 97) for r in (4, 5, 6)]
    assert pb == [18818, 262104, 4215456]
    print("Programme B box", pb)
    assert Q(4,41)**2 / 3 < Q(564,10000)**2
    print("Cube inverse and 28 square-coordinate pairs passed.")
