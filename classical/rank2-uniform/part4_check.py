#!/usr/bin/env python3
"""Exact residue and leading-depth checks for the local examples in Part 4."""

from itertools import combinations, product
from fractions import Fraction as F
from math import prod


def valuations(p, n):
    assert n
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def board(rows, cols):
    s1 = sum(rows) - sum(cols)
    s2 = sum(a * b for a, b in combinations(rows, 2)) - sum(
        a * b for a, b in combinations(cols, 2)
    )
    s3 = prod(rows) - prod(cols)
    b = 16 * (s2 * s2 - 4 * s1 * s3)
    m = [[a - c for c in cols] for a in rows]
    points = []
    for i, j in product(range(3), repeat=2):
        arm = prod(m[i][k] for k in range(3) if k != j)
        leg = prod(m[k][j] for k in range(3) if k != i)
        y = 4 * (arm + leg - s1 * m[i][j])
        x3 = 64 * arm * leg
        assert y*y == x3 + b
        points.append((x3, y))
    return b, points


def add(a, b, p):
    if a is None:
        return b
    if b is None:
        return a
    x, y = a
    u, v = b
    if x == u and (y + v) % p == 0:
        return None
    slope = (3*x*x*pow(2*y, -1, p) if x == u else (v-y)*pow(u-x, -1, p)) % p
    new_x = (slope*slope - x - u) % p
    return new_x, (slope*(x-new_x) - y) % p


def mul(n, a, p):
    result = None
    for _ in range(n):
        result = add(result, a, p)
    return result


def scaled(p, t, rows, cols):
    b, points = board(rows, cols)
    assert b % t**2 == 0 and b // t**2 % p
    assert valuations(p, points[8][0]) == 0
    assert all(x % t**2 == y % t == 0 for x, y in points[:8])
    out = [
        (next(a for a in range(p) if (a**3 - x // t**2) % p == 0), y // t % p)
        for x, y in points[:8]
    ]
    return b // t**2 % p, out + [None], points


def check_equal_depth():
    p = 29
    for n in (1, 2, 4):
        t = p**(3*n)
        b, red, coords = scaled(p, t, (t, t*(1+2*p**n), 1), (0, -t*p**n, -1))
        assert b == -64 % p
        assert all(red[i] == (4, 0) for i in (0, 1, 3, 4))
        assert valuations(p, (coords[1][1] - coords[0][1]) // t) == n
        assert valuations(p, (coords[3][1] - coords[0][1]) // t) == n
        assert valuations(p, (coords[1][0] - coords[0][0]) // t**2) == 2*n
        assert mul(12, red[2], p) is not None
    print("Coherent 22 record has incident depths n,n and abscissa contact 2n.")


def check_flex_identity():
    p = 11

    def log(w):
        # Integral of (1-w^3)^(-2/3), omitting its common unit u/2.
        coeff = F(1)
        total = F(0)
        for k in range(12):
            total += coeff * w**(3*k+1) / (3*k+1)
            coeff *= (F(2, 3) + k) / (k + 1)
        return total

    def v(z):
        return valuations(p, z.numerator) - valuations(p, z.denominator)

    for (n,i,j) in ((1,4,5),(2,1,3),(3,2,1)):
        a = p**n
        b, c = a*(1+p**i), a*(1+p**j)
        d = b*c//a
        A, C = log(b)-log(a), log(c)-log(a)
        V = log(a)-log(b)-log(c)+log(d)
        assert (v(A),v(C),v(V)) == (n+i,n+j,n+i+j)
    print("Flex rectangle depth checked from its invariant differential.")


def neg(a, p):
    return None if a is None else (a[0], -a[1] % p)


def formal_rectangles(pts, p):
    rects = []
    for (i,k),(j,l) in product(combinations(range(3),2),repeat=2):
        a, b, c, d = (pts[3*i+j],pts[3*i+l],pts[3*k+j],pts[3*k+l])
        if add(a,d,p) == add(b,c,p):
            rects.append((i,k,j,l))
    return rects


def check_separated_and_flex():
    p = 89
    n = 2
    t = p**(3*n)
    m = p**(6*n+3)
    b0 = 2197 * pow(137, -1, m) % m
    b, pts, _ = scaled(p, t, (t, t*b0, 4), (0, -9*t, -1))
    assert b == 15
    ratio_68 = b * pow(16*68, -1, p) % p
    assert pow(ratio_68, 44, p) == p-1
    assert pts == [(20, 70), (45, 87), (11, 79), (45, 2), (20, 19),
                   (10, 83), (68, 59), (57, 55), None]
    assert all(x*y for x,y in pts[:8])
    assert len(set(pts[:8])) == 8
    inverse = {(i,j) for i,j in combinations(range(8),2) if pts[i] == neg(pts[j],p)}
    assert inverse == {(0,4),(1,3)}
    assert formal_rectangles(pts,p) == [(0,1,0,1)]
    assert mul(12, pts[2], p) is not None
    assert (10*b0*pow(b0+9,-1,p) - pow(13*pow(7,-1,p),3,p)) % p == 0
    assert 90*13*7*(13-7)*(b0+9) % p

    b1 = 72 * pow(19, -1, m) % m
    b, pts, coords = scaled(p, t, (t, t*t*b1, 4), (0, -9*t*t, -1))
    assert b == 256 % p
    ratio_68 = b * pow(16*68, -1, p) % p
    assert pow(ratio_68, 44, p) == 1
    assert 13 % 9 != 7 % 9 and 2 % 9 != 3 % 9
    assert pts == [(0,73),(0,73),(84,65),(0,16),(0,16),
                   (0,16),(0,73),(0,73),None]
    assert mul(45, pts[2], p) is None and mul(15, pts[2], p) is not None
    assert mul(9, pts[2], p) is not None
    assert mul(12, pts[2], p) is not None
    assert [valuations(p, x//t**2)//3 for x,_ in coords[:8]] == [n,n,0,n,n,2*n,n,n]
    assert pow(2*pow(3,-1,p),3,p) == b1*pow(b1+9,-1,p) % p
    # The unique ordinary coherent rectangle is rows 0,2 and columns 0,1.
    # Both ratios of the leading flex parameters differ from 1.
    ratio = 2*pow(3,-1,p) % p
    s = next(x for x in range(p) if (x**3-5) % p == 0)
    assert len({1, ratio, s, ratio*s % p}) == 4
    units = ((1,0),(0,1),(-1,-1))
    for (x,y),(u,v),(w,z) in product(units,repeat=3):
        coeff = ((ratio-x-u*s*ratio+w*s) % p, (-y-v*s*ratio+z*s) % p)
        assert coeff != (0,0)
    print("The separated and two-flex-pair 22 records at 89 match the stated residue tables.")


def check_22_plus_11():
    p = 107
    for n in (1, 2):
        t = p**(3*n)
        b0 = 2197 * pow(137,-1,p**(6*n+3)) % p**(6*n+3)
        b, pts, coords = scaled(p,t,(t,t*b0,4),(0,-9*t,4-t))
        assert b == 99
        assert pts == [(5,63),(85,30),(0,62),(85,77),(5,44),
                       (0,62),(0,45),(0,45),None]
        assert [valuations(p,x//t**2)//3 for x,_ in coords[:8]] == [0,0,n,0,0,n,n,n]
        assert formal_rectangles(pts,p) == [(0,1,0,1)]
        assert mul(12,pts[0],p) is not None
        assert pow(b*pow(16*68,-1,p) % p, (p-1)//2, p) == p-1
        assert (10*b0*pow(b0+9,-1,p) - pow(13*pow(7,-1,p),3,p)) % p == 0
    print("The 22+11 record at 107 matches the stated residue and flex depths.")


def check_refined_23():
    p = 89
    for n in (1, 2):
        t = p**(3*n)
        b0 = pow(15,-1,p**(6*n+3))
        coefficient, coords = board((0,t*t,1),(-b0*t*t,-t*t,-t))
        assert valuations(p,coefficient) == 12*n and coefficient//t**4 % p == 16
        assert valuations(p,coords[8][0]) == 6*n
        assert all(x % t**4 == y % t**2 == 0 for x,y in coords[:8])
        pts = [(next(a for a in range(p) if (a**3 - x//t**4) % p == 0),y//t**2 % p)
               for x,y in coords[:8]] + [None]
        assert pts == [(0,4),(0,4),(0,4),(0,85),(0,85),(0,85),
                       (17,37),(64,77),None]
        assert all(valuations(p,x//t**4)==3*n for x,_ in coords[:6])
        assert formal_rectangles(pts,p) == [(0,1,0,1),(0,1,0,2),(0,1,1,2)]
        assert mul(12,pts[6],p) is not None
        assert pow(16*pow(16*68,-1,p) % p, (p-1)//2, p) == 1
        assert (1+b0)*pow(2*b0,-1,p) % p == 8
    print("The refined 23 record at 89 matches all residue and depth assertions.")


def check_uniform_23():
    p = 89
    for n in (1, 2):
        scale = p**(3*n)
        t = scale*scale
        coefficient, coords = board((0,t*scale,1),(-t,-2*t,-3*t))
        assert valuations(p,coefficient) == 18*n
        assert all(valuations(p,x)==18*n for x,_ in coords[:6])
        assert all(valuations(p,x)==12*n for x,_ in coords[6:])
        for i in (0,3):
            for a,b in combinations(coords[i:i+3],2):
                assert valuations(p,a[1]-b[1]) >= 12*n
                assert valuations(p,a[0]-b[0]) >= 21*n
    print("The uniform 23 record has pole depth n and within-row contact at least 3n.")


def check_three_adic_pair():
    assert 10 % 9 == 1 and F(10,8)-1 == F(1,4)
    assert 2*pow(1,-1,3) % 3 == pow(2,-1,3)
    assert 2 % 3 != 1
    print("The 3-adic two-pair example has distinct abscissa residues and unit Jacobian.")


def check_small_fields():
    def field(p, quadratic_constant):
        pts = list(product(range(p), repeat=2))

        def plus(a,b):
            return (a[0]+b[0])%p, (a[1]+b[1])%p

        def times(a,b):
            return ((a[0]*b[0]+quadratic_constant*a[1]*b[1])%p,
                    (a[0]*b[1]+a[1]*b[0]+(a[1]*b[1] if p==2 else 0))%p)
        return pts, plus, times

    for p, k, count in ((2,1,9),(3,-1,16)):
        base, plus, times = field(p,k)
        curve = []
        for x,y in product(base,repeat=2):
            x3=times(times(x,x),x)
            y2=times(y,y)
            if (plus(y2,y)==x3 if p==2 else y2==plus(x3,x)):
                curve.append((x,y))
        assert len(curve)+1==count
        if p==2:
            assert all(times(times(x,x),times(x,x))==x for x,_ in curve)
        else:
            def double(x,y):
                if y==(0,0):
                    return None
                divider=plus(y,y)
                slope=next(u for u in base if times(u,divider)==(1,0))
                minus=lambda a:(-a[0]%p,-a[1]%p)
                new_x=plus(times(slope,slope),minus(plus(x,x)))
                return new_x,plus(times(slope,plus(x,minus(new_x))),minus(y))
            assert all(double(x,y) is None or double(x,y)[1]==(0,0) for x,y in curve)
    orders = [1+sum((y*y-x**3-b)%7==0 for x,y in product(range(7),repeat=2))
              for b in range(1,7)]
    assert max(orders) == 13
    assert 12**2+36**2+6**2+42**2==3240
    print("Small-field reduction bounds checked.")


def check_constants():
    def exp_lower(x):
        term = total = F(1)
        for n in range(1, 200):
            term *= F(x, n)
            total += term
        return total

    def logarithms_at(q):
        g = F(7, 6)
        return (4*(g*q)**2, g*q, 112*q, 9*(2*g*q)**6, 8*g*q, 32*g*q, 4*g*q)

    assert 4 < 3*F(7,6)**2
    log_2, log_3, log_7 = map(F, (".694", "1.099", "1.946"))
    assert exp_lower(log_2) > 2
    assert exp_lower(log_3) > 3
    assert exp_lower(log_7) > 7
    assert 8*F(".677") + 3*log_2 + 2*log_3 + log_7/3 < F("10.35")
    assert F("10.35") + 2*F(".677") < F("11.71")
    for q, cutoff, bounds, weights in (
        (10**7, 6_600_000, (35,17,21,105,19,20,18), (3240,120,180,3240,540,20,180)),
        (2*10**7, 16_000_000, (36,17,22,109,20,21,19), (3240,120,180,3240,29160,20,3240)),
    ):
        assert all(exp_lower(b) > v for b,v in zip(bounds,logarithms_at(q),strict=True))
        numerator = F("282.595") + sum(w*b for w,b in zip(weights,bounds,strict=True))
        assert 135810 + numerator / F(".074") < cutoff
        degree_sum = sum(w*d for w,d in zip(weights,(2,1,1,6,1,1,1),strict=True))
        assert F(degree_sum,cutoff) < F(".074")
    assert exp_lower(30) > logarithms_at(1_100_000)[0]
    assert 129670 + (F("227.075")+2160*30)/F(".074") < 1_100_000
    assert F(4320,1_100_000) < F(".074")
    assert 3 + F(".677") / F(".074") < F("12.15")
    print("Both augmented ratio cutoffs and the small/bad sector cutoff checked exactly.")


if __name__ == "__main__":
    check_equal_depth()
    check_flex_identity()
    check_separated_and_flex()
    check_22_plus_11()
    check_refined_23()
    check_uniform_23()
    check_three_adic_pair()
    check_small_fields()
    check_constants()
