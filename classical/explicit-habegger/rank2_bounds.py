"""Integer ceilings for the rank-two curve and point bounds of Part 5."""

from fractions import Fraction

M = 3**9 - 1
DV = 3**4 * 472392
FIXED = 4**9 + 3**9 - 1


def bounds(surface_degree):
    curve_height = (243 + 5*M + 20000)*surface_degree
    separation = curve_height + 10**6*surface_degree
    twist = 30*FIXED*separation + 10  # 5 log(6) < 10
    c0 = sum(Fraction(1, 2*(i+j+1)) for i in range(5) for j in range(3))
    c0 += (M-3)*Fraction(6932, 10000)
    assert c0 < 13644
    isolated = (DV*surface_degree*(243 + 225 + 13644) + 83)//3 + 7
    return separation, twist, isolated


if __name__ == "__main__":
    large = 648*4320**2
    bounded_ratio = 18*(27*97**2 - 1)
    favourable = 18*(27*29**2 - 1)
    B, twist, isolated = bounds(large)
    assert B < 2*10**16 and max(10*twist, isolated, 1440) < 2*10**24
    print("Large class: surface degree, separation, log|d|, isolated log Z")
    print(large, B, twist, isolated)
    B, twist, isolated = bounds(bounded_ratio)
    assert B < 6*10**12 and twist < 51*10**18 and isolated < 824*10**15
    print("Ratio below 97: surface degree, separation, log|d|, isolated log Z")
    print(bounded_ratio, B, twist, isolated)
    B, twist, isolated = bounds(favourable)
    # T = max(1, log|d|/6, common depth), and log Z < 36 T + 13.
    assert twist > 6*max(B, 1)
    assert max(6*twist + 13, isolated, 3613) < 3*10**19
    print("Favourable: surface degree, separation, log|d|, isolated log Z")
    print(favourable, B, twist, isolated)
