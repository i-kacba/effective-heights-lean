#!/usr/bin/env python3
"""Referee: the arithmetic of PART3 §5 (rates, conic families, the 1/N constants)."""

from math import gcd, isqrt, log, pi, sqrt


def sq(n):
    return n >= 0 and isqrt(n) ** 2 == n


def main():
    N = 500
    unordered = sum(1 for b in range(3, N + 1, 2) for a in range(1, b, 2) if gcd(a, b) == 1)
    print(f"odd coprime a < b <= {N}: {unordered}; placed = 3x = {3*unordered}; 3N^2/pi^2 = {3*N*N/pi**2:.0f}")
    print(f"rates: 260/76050 = {260/76050:.5%}, 233/76050 = {233/76050:.5%}, 210/25350 = {210/25350:.5%}")
    # direct and reversed square-boundary placed pairs of norm <= N, all of them
    direct = rev = 0
    for b in range(3, N + 1, 2):
        for a in range(1, b, 2):
            if gcd(a, b) != 1:
                continue
            for (x, y) in ((a, b), (b, a)):          # adjacent (outside x, centre y)
                D0, D1 = 2 * y * y - x * x, 2 * x * x - y * y
                direct += sq(D0)
                rev += (not sq(D0)) and sq(D1)
            direct += sq((a * a + b * b) // 2)       # endpoints
    A = 1 / (2 * pi)
    B = sqrt(2) * log(1 + sqrt(2)) / pi ** 2
    print(f"direct square-boundary placed pairs of norm <= {N}: {direct} (asymptotic (A+2B)N = {(A+2*B)*N:.1f})")
    print(f"reversed-only adjacent pairs (before the dyadic test): {rev}; asymptotic bound after halving (A+B)N/2 = {(A+B)*N/2:.1f}")
    lo = pi ** 2 * (A + 2 * B) / (3 * N)
    hi = pi ** 2 * (A + 2 * B + (A + B) / 2) / (3 * N)
    print(f"conditional proportion at N = {N}: between {lo:.5%} and {hi:.5%}")
    # the area of {r > s > 0, r^2 - s^2 + 2rs <= N}
    from math import cos, sin
    steps = 200000
    h = (pi / 4) / steps
    integral = sum(h / (cos(2 * (k + 0.5) * h) + sin(2 * (k + 0.5) * h)) for k in range(steps))
    print(f"integral_0^(pi/4) dtheta/(cos 2theta + sin 2theta) = {integral:.8f}; log(1+sqrt2)/sqrt2 = {log(1+sqrt(2))/sqrt(2):.8f}")


if __name__ == "__main__":
    main()
