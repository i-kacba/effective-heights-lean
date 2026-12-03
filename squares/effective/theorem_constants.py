#!/usr/bin/env python3
"""Check the rational estimates used in squares/THEOREM.md."""

from fractions import Fraction as Q
from math import comb

from one_axis_constants import multiply


def atanh_log_bounds(w):
    n = 12
    partial = 2 * sum(w**(2*j+1) / (2*j+1) for j in range(n))
    return partial, partial + 2*w**(2*n+1) / ((2*n+1)*(1-w*w))


def log_bounds(n):
    k = n.bit_length() - 1
    lo, hi = atanh_log_bounds(Q(1, 3))
    a, b = atanh_log_bounds(Q(n-2**k, n+2**k))
    return a+k*lo, b+k*hi


def height_and_pair_bounds(e):
    lo, hi = log_bounds(e)
    l2, u2 = log_bounds(2)
    l6, u6 = log_bounds(6)
    la, ua = log_bounds(e-1)
    lb, ub = log_bounds(2*e-1)
    # beta = 1/2 + (log(6)/4 - 5 log(2)/12 - log(e-1)/4
    #               - log(2e-1)/8) / log(e).
    a = l6/4-5*u2/12-ua/4-ub/8
    b = u6/4-5*l2/12-la/4-lb/8
    assert b < 0
    return (1+l2/(2*hi), 1+u2/(2*lo)), (Q(1, 2)+a/lo, Q(1, 2)+b/hi)


def depth_polynomial(x, height, beta):
    return x*height*(2-height) - (beta+x/2)**2*(2+2*x+2*beta)


def main():
    height, beta = height_and_pair_bounds(24)
    H, B = Q(11091, 10000), Q(19, 125)
    assert height[1] < H and beta[1] < B
    x0, target = Q(9, 50), Q(4269, 10000)
    u = (Q(3, 2)-2*x0)/6
    b = B + x0/2
    start = u*H*(2-u-H)-2*b*b*(1+b)
    assert 0 < u < 2-u-H < H and start > 0
    assert x0 < target < 2-H < H
    assert depth_polynomial(x0, H, B) > 0
    assert depth_polynomial(target, H, B) > 0
    assert 4*H*H < 27*target*target
    print("e >= 24: start and two concavity endpoints",
          start, depth_polynomial(x0, H, B), depth_polynomial(target, H, B))

    height, beta = height_and_pair_bounds(23)
    H, B, x = Q(2221, 2000), Q(15253, 100000), Q(2137, 5000)
    assert height[0] > H and beta[0] > B
    assert 4*H*H > 27*x*x and x > 2*B
    margin = depth_polynomial(x, H, B)
    assert margin < 0
    print("e = 23: upper bound for the threshold test has negative numerator", margin)

    assert (4*(2-Q(1, 65))*(1-Q(1, 65))**2)**50 > 2**147
    assert Q(8, 65) < Q(3, 8)**2  # 2 sqrt(2/65) < 3/8
    assert 19**4 < 2**17
    U, H, B = (Q(13, 75), Q(49, 200)), (Q(1), Q(1, 2)), (Q(6, 25), Q(17, 600))
    V = (2-U[0]-H[0], -U[1]-H[1])
    for t in (0, Q(1, 6)):
        u, v, h = (a+m*t for a, m in (U, V, H))
        assert 0 < u < v < h
    pos = multiply(U, V, H)
    neg = multiply(B, B, (1+B[0], B[1]))
    power = [(a-2*b)/6**j for j, (a, b) in enumerate(zip(pos, neg))]
    bernstein = [sum(power[j]*Q(comb(i, j), comb(3, j)) for j in range(i+1)) for i in range(4)]
    assert all(c > 0 for c in bernstein)
    print("0.23 L: Bernstein coefficients", *bernstein)


if __name__ == "__main__":
    main()
