#!/usr/bin/env python3
"""Replay the edge factorization, torsion values and split-prime tests."""

from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def multiply_gaussian(left, right):
    a, b = left
    c, d = right
    return a*c - b*d, a*d + b*c


def norm(z):
    a, b = z
    return a*a + b*b


def check_integral_edges():
    pairs = [(a, b) for a, b in product(range(1, 13), repeat=2)
             if gcd(a, b) == 1 and (a+b) % 2]
    samples = 0
    for A, B in product(pairs, repeat=2):
        u, v = norm(A), norm(B)
        if gcd(u, v) != 1:
            continue
        samples += 1
        first, second = multiply_gaussian(A, B), multiply_gaussian(A, (B[0], -B[1]))
        # Independent construction from the two diagonal Pythagorean triples.
        xy, zw = multiply_gaussian(first, first), multiply_gaussian(second, second)
        diag_sum, diag_difference = 2*xy[0]*xy[1], 2*zw[0]*zw[1]
        D, S = (diag_sum-diag_difference)//2, (diag_sum+diag_difference)//2
        m = (u*v)**2
        assert gcd(m, gcd(D, S)) == 1
        for X, Y, step, other in ((A, B, D, S), (B, A, S, D)):
            U, V = multiply_gaussian(X, X)
            W, Z = multiply_gaussian(Y, Y)
            for sign in (-1, 1):
                real = U*(W+sign*Z)
                imaginary = V*(W-sign*Z)
                common = gcd(real, imaginary)
                assert norm((real, imaginary)) == m+sign*step
                assert common == gcd(U, W-sign*Z)*gcd(V, W+sign*Z)
                assert common**2 == gcd(m+sign*step, other)
                assert norm((real+imaginary, real-imaginary)) == 2*(m+sign*step)
                assert (real+imaginary)**2 == m+sign*step+other
                assert (real-imaginary)**2 == m+sign*step-other
    return samples


def x_coordinates_by_chords():
    # On y^2=x^3-x write y=Y*sqrt(6).
    def add(left, right):
        x, y = left
        u, v = right
        slope = (3*x*x-1)/(12*y) if left == right else (y-v)/(x-u)
        new_x = 6*slope*slope-x-u
        return new_x, slope*(x-new_x)-y

    point = Fraction(2), Fraction(1)
    multiples = {1: point}
    for n in range(2, 6):
        multiples[n] = add(multiples[n-1], point)
    return {n: multiples[n][0] for n in (2, 3, 5)}


def x_coordinates_by_division():
    x, y_squared = 2, 6
    psi_3 = 3*x**4-6*x*x-1
    psi_4_over_y = 4*(x**6-5*x**4-5*x*x+1)
    psi_5 = 8*psi_4_over_y*y_squared**2-psi_3**3
    psi_6_over_y = psi_3*(4*psi_5-psi_4_over_y**2)//2
    return {
        2: x-Fraction(psi_3, 4*y_squared),
        3: x-Fraction(2*psi_4_over_y*y_squared, psi_3**2),
        5: x-Fraction(psi_4_over_y*psi_6_over_y*y_squared, psi_5**2),
    }


def check_crossing():
    x = x_coordinates_by_chords()
    assert x == x_coordinates_by_division()
    assert x[2]+1 == Fraction(7**2, 24)
    assert x[3]-1 == Fraction(47**2, 23**2)
    assert x[5]-1 == Fraction((97*239)**2, 52487**2)
    for candidate in (7, 47, 97, 239):
        assert all(candidate % d for d in range(2, isqrt(candidate)+1))
    assert 7 % 4 == 47 % 4 == 239 % 4 == 3

    p, imaginary, sqrt_three = 97, 22, 10
    squares = {n*n % p for n in range(p)}
    assert (imaginary**2+1) % p == (sqrt_three**2-3) % p == 0
    assert imaginary in squares
    value = (1+imaginary)*(1+sqrt_three)*pow(2, -1, p) % p
    assert value == 78 and value not in squares
    # Independent from the corner test. Enumerate the parameter torus itself.
    angles = [(t*t+pow(t, -2, p), (t*t-pow(t, -2, p))*pow(imaginary, -1, p))
              for t in range(1, p)]
    assert all(a*d%p != 4 or b*c%p != 4 for (a, b), (c, d) in product(angles, repeat=2))


def check_local_charts():
    p, i = 13, 5
    squares = {n*n % p for n in range(p)}
    # Check the E_2 hub used for both words.
    P, P2, P3 = (1, 6), (12, 9), (12, 4)
    tangent = (3*P[0]**2-4)*pow(2*P[1], -1, p) % p
    secant = (P2[1]-P[1])*pow(P2[0]-P[0], -1, p) % p
    for other, slope, result in ((P, tangent, P2), (P2, secant, P3)):
        x = (slope*slope-P[0]-other[0]) % p
        assert result == (x, (slope*(P[0]-x)-P[1]) % p)
    l, r = 5, -4
    first = ((1-i)*l+(1+i)*r)*pow(2, -1, p) % p
    second = ((1-i)*r+(1+i)*l)*pow(2, -1, p) % p
    assert first*second % p == 1 and i not in squares
    flipped = ((i-1)*l+(1+i)*r)*pow(2, -1, p) % p
    assert flipped*second % p not in squares
    for word, parameters, step in (
            ((2, 3, -5), (-41, 29, 1), -840),
            ((2, -5, 3), (-7, -13, -17), 120)):
        assert sum(a*b for a, b in zip(word, parameters)) == 0
        a, b, c = parameters
        assert b*b-a*a == c*c-b*b == step


if __name__ == "__main__":
    print(f"{check_integral_edges()} coprime synthetic parameter pairs")
    check_crossing()
    check_local_charts()
    print("Chord and division computations, the 97 crossing, and local charts agree")
