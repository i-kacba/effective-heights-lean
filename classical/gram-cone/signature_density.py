"""Exact fractions for the fraction of unexcluded ambient two-dimensional row spaces."""
from fractions import Fraction
from math import isqrt
from common_kernel import prime


def failure_bound(ell, cap, length):
    assert prime(ell)
    assert ell**4 > 2*cap**3*length**6  # dimension three
    assert ell**2 > cap*length**2      # dimension two
    radius = Fraction(256*ell,27*length)
    assert radius < Fraction(ell,2)
    half_volume = Fraction(16,945)*Fraction(22,7)**4
    incidence = Fraction(ell**2-1,ell**9-1)
    return half_volume*(radius+Fraction(3,2))**9*incidence


def main():
    for ell,cap,n in [(1000003,97,900),(100000007,2000,4200)]:
        bad = failure_bound(ell,cap,n)
        ten_billionths = -(-bad.numerator*10**10//bad.denominator)
        print(ell,cap,n,"bad fraction at most",ten_billionths,"/ 10^10")
    assert failure_bound(1000003,97,900) < Fraction(3,10**6)
    assert failure_bound(100000007,2000,4200) < Fraction(3,10**8)
    d2 = isqrt(4*97**2//3)
    d3 = isqrt(2*97**3)
    print("97-sector Pluecker lift uniqueness thresholds",2*d2**2,2*d3**2)


if __name__=="__main__":
    main()

