"""Exact checks for the coefficient menus and the two reconstruction formulas."""
from fractions import Fraction as Q
from math import isqrt, prod

def cube_cutoff(eta):
    j = 0
    while 10 * (129 + 12 * j) > 9 * eta * 2**j:
        j += 1
    return j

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
    pb = [hermite_bound(r, 97) for r in (4, 5, 6)]
    assert pb == [18818, 262104, 4215456]
    print("Programme B box", pb)
    assert Q(4,41)**2 / 3 < Q(564,10000)**2
    print("Cube inverse and 28 square-coordinate pairs passed.")
