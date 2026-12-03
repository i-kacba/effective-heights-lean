"""Exact witnesses and constant comparisons for Programme B, Part V."""
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod

P = 5


def valuation(x):
    x = Fraction(x)
    assert x
    n, d = abs(x.numerator), x.denominator
    e = 0
    while n % P == 0:
        n //= P
        e += 1
    while d % P == 0:
        d //= P
        e -= 1
    return e


def symmetric(values):
    return sum(values), sum(a * b for a, b in combinations(values, 2)), (
        values[0] * values[1] * values[2]
    )


def local_board(n, kind):
    """Compute each mark directly from its four arm values and its raw ordinate."""
    unit_scale = P ** (3 * n)
    t = P ** ((9 if kind == "triple" else 6) * n)
    cols = (0, 3, 4)
    if kind == "resonance":
        k = 1 + 2 * unit_scale
        rows = (t, (t - 4) * k, (t - 3) * k)
    elif kind == "double":
        assert (t - 4) % 3 == 0
        rows = (t, 4*t - 9, t + (t - 4)//3)
    else:
        rows = (t, 1 + unit_scale + P * t, 12 + 2 * P * t)
    values = [[r - c for c in cols] for r in rows]
    flat = sum(values, [])
    assert len(set(flat)) == 9 and min(flat) > 0
    assert all(valuation(a - b) == 0
               for axis in (rows, cols) for a, b in combinations(axis, 2))
    s1, s2, s3 = (x-y for x, y in zip(symmetric(rows), symmetric(cols)))
    disc = s2**2 - 4 * s1 * s3
    assert valuation(disc) == 6 * n
    for v in flat:
        e = valuation(v)
        modulus = P ** (6*n + 1)
        unit = v // P**e
        root = pow(unit, pow(3, -1, 4*(modulus//5)), modulus)
        assert e % 3 == 0 and pow(root, 3, modulus) == unit % modulus

    ordinates = []
    abscissa_cubes = []
    for i, row in enumerate(values):
        ys = []
        cubes = []
        for j, v in enumerate(row):
            a, b = [row[k] for k in range(3) if k != j]
            c, d = [values[k][j] for k in range(3) if k != i]
            x3 = Fraction(64 * a*b*c*d, P**(6*n))
            y = Fraction(4 * (a*b + c*d - s1*v), unit_scale)
            assert y*y == x3 + 16 * (disc // P**(6*n))
            cross = (i == 0) != (j == 0)
            if not cross:
                assert valuation(x3) == -6*n
            elif kind == "resonance":
                assert x3.denominator == y.denominator == 1
                assert x3 % 5 == 3 and y*y % 5 == 4
            elif kind == "double":
                assert valuation(x3) == 0 and valuation(y) >= n
            else:
                assert valuation(x3) == 3*n and valuation(y) == 0
            ys.append(y)
            cubes.append(x3)
        ordinates.append(ys)
        abscissa_cubes.append(cubes)
    if kind == "resonance":
        assert disc // P**(6*n) % 5 == 1
        assert abscissa_cubes[1][1] == abscissa_cubes[2][2]
        assert ordinates[1][1] == ordinates[2][2]
        assert Fraction(values[1][0], values[0][2]) == k
        assert Fraction(values[2][0], values[0][1]) == k
        assert rows[2] - rows[1] == k*(cols[2] - cols[1])
        assert valuation(ordinates[0][1] - ordinates[0][2]) == 3*n
    elif kind == "double":
        assert abscissa_cubes[0][1] == abscissa_cubes[0][2]
        assert ordinates[0][1] == -ordinates[0][2]
        assert valuation(ordinates[0][1]) == 3*n
        assert Fraction(values[2][2], values[1][1]) == Fraction(values[0][2], rows[1]-t)


def conic():
    a, b, c = 117, 52, 133
    d, s = -176890, 12
    assert (a**3-b**3-c**3)**2 - 4*(b*c)**3 == d*s**6
    roots = (b*c, a*c, a*b)
    assert tuple(r // gcd(*roots) for r in roots) == (532, 1197, 468)
    points = [(Fraction(4*y*z, s*s), Fraction(4*(x**3-y**3-z**3), s**3))
              for x, y, z in ((a,b,c), (b,c,a), (c,a,b))]
    assert all(y*y == x**3+16*d for x, y in points)
    (x, y), (xx, yy), (xxx, yyy) = points
    slope = (yy-y)/(xx-x)
    assert slope*slope-x-xx == xxx and slope*(x-xxx)-y == yyy
    assert [isqrt(x.denominator) for x, _ in points] == [3, 2, 1]
    assert -d == 2*5*7**2*19**2 and 12**6 > -d
    j, step = 9705, 30*7**5
    k = j+2
    coeff = j**4 + j*j*k*k + k**4
    assert j % 30 == 15 and coeff % 7**4 == 0 and coeff % 7**5 != 0
    assert step % 30 == step % 7**5 == 0
    assert 21**2*96 < 7**12


def four_reads():
    # Archive no. 1. Its two covered rows and the seventh root are rational.
    # Only rectangle arithmetic is used at the eighth and ninth positions.
    lower, upper = (72, 165, 618), (115, 178, 619)
    contents = [gcd(a, b) for a, b in zip(lower, upper)]
    gap = upper[0]**3 - lower[0]**3
    assert all(b**3 - a**3 == gap for a, b in zip(lower, upper))
    # The ratio of the v_j equals the inverse ratio of the pair contents.
    common = lcm(*contents)
    denominators = [common // k for k in contents]
    v = lcm(*denominators)
    strip = [(a//k*(v//w), b//k*(v//w)) for a, b, k, w in
             zip(lower, upper, contents, denominators)]
    a4, b4 = 17, 24  # fourth ratio 51:72
    anchor = strip[0][0]
    roots = [r*b4 for pair in strip for r in pair] + [a4*anchor]
    seven = [r//gcd(*roots) for r in roots]
    assert seven == [72, 115, 165, 178, 618, 619, 51]
    missing = [seven[-1]**3 + x**3 - lower[0]**3 for x in lower[1:]]
    assert missing == [162**3, 235788435]
    product = b4*prod(b//k for b, k in zip(upper, contents))
    assert max(seven) <= product and max(missing) <= 2*product**3


def constants():
    f = Fraction
    assert 330 + (10*f(336,100)+f(635,1000))/f(74,1000) < 800
    # e > 27/10 from its Taylor polynomial through degree 5.
    assert sum(f(1, k) for k in [1, 1, 2, 6, 24, 120]) > f(27,10)
    assert f(27,10)**4 > 48 and f(27,10)**7 > 800
    real = f(30,7)*(1+(4+f(522,1000)+f(104,100)+7)/f(74,1000))+f(635,74)
    assert real < 800 and f(30,7) < 800*f(74,1000)
    assert isqrt((4*800**2)//3) == 923
    # The degree-six Taylor sum for e exceeds 2.715.
    assert sum(f(1,k) for k in [1, 1, 2, 6, 24, 120, 720]) > f(2715,1000)
    assert f(2715,1000)**10 > f(6,5)*18000
    assert 70 + (f(20075,1000)+120*10)/f(74,1000) < 18000
    assert 790 + (f(27155,1000)+120*10)/f(74,1000) < 18000
    assert 120 < 18000*f(74,1000)
    assert isqrt((4*18000**2)//3) == 20784


if __name__ == "__main__":
    for depth in (1, 2, 5, 8):
        for profile in ("double", "triple", "resonance"):
            local_board(depth, profile)
    conic()
    four_reads()
    constants()
    print("12 local grids, conic and progression, four-read gluing, ratio and basis bounds verified")
