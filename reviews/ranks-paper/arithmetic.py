"""Exact scalar and finite sign checks for the marked-ranks paper (standard library)."""
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, isqrt


def log_interval(n):
    """Use binary logarithm digits via atanh on [1,2], with an exact tail."""
    def mantissa(x):
        t = (x - 1) / (x + 1)
        low = 2 * sum(t**k / k for k in range(1, 52, 2))
        return low, low + 2 * t**53 / (53 * (1 - t*t))
    shift = n.bit_length() - 1
    log2 = mantissa(F(2))
    rest = mantissa(F(n, 2**shift))
    return tuple(shift*a+b for a, b in zip(log2, rest))


def vertex_margin(x, y, z, b):
    return x*y*z - b*b*(x+y+z+2*b)


def gram_constants():
    w, b0, x0, x1 = F(11091,10000), F(19,125), F(9,50), F(4269,10000)
    # Both sides of the step polynomial are cubic, so four values determine them.
    for e in range(4):
        assert 4*(e-1)**2*(2*e-1)-e**3 == 7*e**3-20*e**2+16*e-4
    assert {(x,y) for y in range(1,65) for x in range(y+1,65) if x*x+y*y==65**2} == {
        (63,16),(60,25),(56,33),(52,39)}
    phi = 4*(2-F(1,65))*(1-F(1,65))**2
    assert phi == F(2113536,274625) and phi > 7 and phi**50 > 2**147
    assert 65 > 2**6 and F(13,12) < w
    assert 2**13 < 6**6 < 9*7**3*2**4 and 9**4 < 2**13
    assert F(1,8)+F(13,576) == F(85,576) < b0
    assert 2**5000 < 24**1091 and 3456**750 < 46**750*47**375*2**500*24**456
    u, b = (F(3,2)-2*x0)/6, b0+x0/2
    assert u == F(19,100) and u < 2-u-w == F(7009,10000) < w
    assert u*(2-u-w)*w == F(1476999561,10**10)
    assert 2*b**2*(1+b) == F(1454729760,10**10)
    assert vertex_margin(u,2-u-w,w,b) == F(22269801,10**10)
    assert w*(2-w) == F(98809719,10**8) and x1 < 2-w < w
    def pi(x):
        sub = (b0+x/2)**2*(2+2*x+2*b0)
        assert sub == x**3/2+F(22,25)*x**2+F(6194,15625)*x+F(103968,1953125)
        return x*w*(2-w)-sub
    assert pi(x0) == F(109214991,5*10**9)
    assert pi(x1) == F(165617313,2*10**12)
    assert 4*11091**2 == 492041124 < 492057747 == 27*4269**2 and w/x1 < 4
    print("Gram margins", vertex_margin(u,2-u-w,w,b), pi(x0), pi(x1),
          "rank-two slack", 27*x1**2-4*w**2)
    assert F(6**3,2**2) == 54 < 65 and 8 < 3**2
    assert all(x*(2-x)/2 == F(4,9) for x in (F(2,3),F(4,3)))
    assert F(4,9)-F(7,12)**2 == F(5,48) and F(4,9)-F(1,2)**2 == F(7,36)
    l54, l65 = log_interval(54), log_interval(65)
    exact_low = F(4,9)-(F(1,2)+l54[1]/(12*l65[0]))**2
    exact_high = F(4,9)-(F(1,2)+l54[0]/(12*l65[1]))**2
    assert F("0.10847") < exact_low <= exact_high < F("0.10848")
    assert 4*2*4*16 < 9*65 and 19**4 < 2**17
    assert F(9,16)-F(147,400)-F(1,6) == F(17,600)
    def xi(t):
        u, w, b = F(13,75)+F(49,200)*t, 1+t/2, F(6,25)+F(17,600)*t
        assert u < 2-u-w < w
        return vertex_margin(u,2-u-w,w,b)
    bern = (F(62,140625), F(130487,20250000), F(10760929,972000000),
            F(324247609,23328000000))
    # Equality of cubics follows from agreement at four distinct rationals.
    for s in (F(0),F(1,5),F(3,4),F(1)):
        assert xi(s/6) == sum(comb(3,k)*c*s**k*(1-s)**(3-k) for k,c in enumerate(bern))
    assert min(bern) > 0 and 6500**2 < 3*3780**2
    b = F(19,125)+F(63,500)
    assert b == F(139,500)
    for shift in (F(1,200),F(109,10000)):
        u,v,w = (t-shift for t in (F(23,100),F(11,12),F(13,12)))
        assert u < v < w and u+v+w == F(223,100)-3*shift
        m = vertex_margin(u,v,w,b)
        assert m > 0 and (shift != F(1,200) or m == F(7039161,10**9))
        print("opposite-axis shift and margin", shift, m)
    l2, l1201 = log_interval(2), log_interval(1201)
    scale = 10**14
    r = isqrt(3*scale**2)
    root = (F(r,scale), F(r+1,scale))
    assert F("0.65136") < 8/(root[1]*l1201[1]) <= 8/(root[0]*l1201[0]) < F("0.65137") < F("0.652")
    assert F("0.22574") < 4*l2[0]/(root[1]*l1201[1]) <= 4*l2[1]/(root[0]*l1201[0]) < F("0.22575") < F("0.226")
    lb = 5*root[0]*l1201[0]/8-l2[1]/2
    ub = 5*root[1]*l1201[1]/8-l2[0]/2
    assert max(log_interval(1524)[1],F("7.3295")) < lb <= ub < min(log_interval(1525)[0],F("7.3296"))
    assert max(log_interval(12*10**18)[1],F("43.97")) < 25*l1201[0]/4-l2[1]/2
    assert 25*l1201[1]/4-l2[0]/2 < F("43.98")
    # The exact cutoff 1201^(25/4)/sqrt(2) lies strictly inside these integers.
    lower = 12491908613937397178
    assert 4*lower**4 < 1201**25 < 4*(lower+1)**4
    assert all(4*n*(6//gcd(n,6))**2 >= 24 for n in range(1,7))
    assert 24**2+25**2 == 1201
    print("B determinant 5/48; C rounded bounds and centre floors certified")


def profiles():
    signs = list(product((-1,1), repeat=3))
    for bound in (4,5):
        passing = set()
        for a in product(range(-bound,bound+1),repeat=3):
            shape = tuple(sorted(map(abs,a)))
            if gcd(*a) != 1 or sum(a)%2 or shape in ((0,1,1),(1,1,2)):
                continue
            if sum(a)%3 or (sum(a) == 0 and (a[2]-a[0])%3):
                continue
            for sign in signs:
                b = [v*s for v,s in zip(a,sign)]
                if sign[1] != 1 or sum(b)%4:
                    continue
                small_signs = {s for s,v in zip(sign,a) if abs(v) in (1,3)}
                if len(small_signs) <= 1:
                    passing.add(shape)
        assert bool(passing) == (bound == 5)
        print("sign tests plus excluded short shapes, bound", bound, "survivors", sorted(passing))


if __name__ == "__main__":
    gram_constants()
    profiles()
