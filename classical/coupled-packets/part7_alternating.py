"""Programme B VII (14), in packet order."""
from fractions import Fraction
from math import gcd, prod


def alternating(primes, precision, denominator, parameter):
    """The input denominator is a prime above 100 and coprime to the modulus."""
    m = 6*prod(p**(2*precision) for p in set(primes))
    L = denominator
    assert precision >= 2 and L > 100 and gcd(L, m) == 1
    anchor = -(L//3)
    inverse = pow(m, -1, L)
    values = [(1, 0)]
    for i, sign in enumerate((-1, 0, -1, 1, 0, 0, 0), 1):
        j, k = divmod(i, 3)
        numerator = anchor + 3*((j+k) % 3) + (j-k) % 3
        x = numerator * pow(anchor, -1, L) % L
        e = sign+m*((x-sign)*inverse % L)
        e %= m*L
        d = 10**i
        values.append((e+parameter*m*L*d, parameter*m*L*d*d))
    return tuple(values+[(0, 1)])


def carry_certificate():
    """Finite exact check in the proof of the nonunit depth test."""
    for r in (1, 2):
        a, b, c = 2*r+15, 2*r+12, 18
        cuts = sorted({Fraction(j, k) for k in (a, b, c) for j in range(k+1)})
        A, B = 10*b-1000*a, 10*c-10000*a
        for low, high in zip(cuts, cuts[1:]):
            x = (low+high)/2
            q = a*(b*x//1)-b*(a*x//1)
            s = a*(c*x//1)-c*(a*x//1)
            if q % 5 == s % 5 == 0 and (q*(B//5)-s*(A//5)) % 625 == 0:
                assert q == s == 0, (r, low, high, q, s)
    m = 6*prod(p**4 for p in (5, 11, 17, 23, 29, 41, 47))
    data = alternating((5, 11, 17, 23, 29, 41, 47), 2, 101, 0)
    assert (data[3][0]+1)//m == 41


if __name__ == "__main__":
    carry_certificate()
    print("Both exact carry checks and the example passed.")
