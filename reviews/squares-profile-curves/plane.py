"""Referee's independent derivation of the full-support plane equations.

Written from the definitions, sharing no code with squares/: multiples on
y^2 = x^3 - x are computed by the chord-and-tangent law over Q(X), the
three-point condition is checked against the group law before use, and the
3-adic exclusion is tested by a Newton-polygon criterion on every monomial.

Usage: python3 -B plane.py            (needs python-flint)
       python3 -B plane.py --compare  (also compares with squares/effective/curves.py)
"""

import sys
from pathlib import Path

from flint import fmpq_poly, fmpz_mpoly_ctx

X = fmpq_poly([0, 1])
F = X**3 - X                      # y^2 = F(X); points are (x, Y*w) with Y^2 = F


class RF:
    """Reduced rational function num/den in Q(X)."""

    def __init__(self, num, den=None):
        den = fmpq_poly([1]) if den is None else den
        g = num.gcd(den)
        num, den = num // g, den // g
        lc = den.coeffs()[-1]
        self.num, self.den = num / lc, den / lc

    def __add__(self, o): return RF(self.num*o.den + o.num*self.den, self.den*o.den)
    def __sub__(self, o): return RF(self.num*o.den - o.num*self.den, self.den*o.den)
    def __mul__(self, o): return RF(self.num*o.num, self.den*o.den)
    def __truediv__(self, o): return RF(self.num*o.den, self.den*o.num)
    def __eq__(self, o): return self.num == o.num and self.den == o.den


def c(v):
    return RF(fmpq_poly([v]))


FX = RF(F)


def add(P, Q):
    (x1, w1), (x2, w2) = P, Q
    if x1 == x2:
        mu = (c(3)*x1*x1 - c(1)) / (c(2)*FX*w1)      # tangent slope / Y
        x3 = FX*mu*mu - c(2)*x1
    else:
        mu = (w2 - w1) / (x2 - x1)                    # chord slope / Y
        x3 = FX*mu*mu - x1 - x2
    return x3, mu*(x1 - x3) - w1


def multiples(n_max):
    P = (RF(X), c(1))
    out = {1: P}
    Q = P
    for n in range(2, n_max + 1):
        Q = add(Q, P) if n > 2 else add(P, P)
        out[n] = Q
    return out


def kummer(u1, u2, u3):
    pairs = u1*u2 + u1*u3 + u2*u3 + c(1)
    return pairs*pairs - c(4)*(u1 + u2 + u3)*u1*u2*u3


def check_group_law(mult):
    x = {n: mult[n][0] for n in mult}
    two = RF((X*X + 1)**2, 4*F)
    assert x[2] == two, "duplication formula"
    for a, b in ((1, 1), (1, 2), (1, 3), (2, 3), (1, 4), (2, 2)):
        assert kummer(x[a], x[b], x[a + b]).num == 0, (a, b)
    # Odd multiples fix the 2-torsion abscissae 0, 1, -1 and keep x odd.
    for n in (3, 5):
        assert all(x[n].num(t) == t*x[n].den(t) for t in (0, 1, -1))


CTX = fmpz_mpoly_ctx.get(("d", "s"))
d, s = CTX.gens()


def homogenize(poly, i, degree):
    """poly(X) at X=(1+i s)/d, times d^degree; poly must have integral coefficients."""
    total = CTX.constant(0)
    for k, q in enumerate(poly.coeffs()):
        assert q.q == 1
        if q:
            total += int(q.p)*(1 + i*s)**k*d**(degree - k)
    return total


def integral_pair(x):
    """Scale numerator and denominator of x by one common integer."""
    from math import lcm
    m = lcm(int(x.num.denom()), int(x.den.denom()))
    return x.num*m, x.den*m


def plane(profile, mult):
    nums, dens = [], []
    for i, n in zip((-1, 0, 1), profile):
        if n == 0:
            nums.append(CTX.constant(1)); dens.append(CTX.constant(0))   # u = infinity
            continue
        x = mult[n][0]
        deg = n*n
        assert x.num.degree() == deg and x.den.degree() == deg - 1
        num, den = integral_pair(x)
        nums.append(homogenize(num, i, deg))
        dens.append(homogenize(den, i, deg))
    a, b, cc = nums
    A, B, C = dens
    pairs = a*b*C + a*B*cc + A*b*cc + A*B*C
    total = a*B*C + A*b*C + A*B*cc
    return pairs**2 - 4*total*a*b*cc


def v3(n):
    n = abs(int(n))
    if n == 0:
        return 10**9
    k = 0
    while n % 3 == 0:
        n //= 3; k += 1
    return k


def three_adic_free(f):
    """True if f has no zero with d,s in 3Z_3: every nonconstant monomial
    has v_3(coefficient)+degree > v_3(constant term)."""
    terms = dict(((int(i), int(j)), int(v)) for (i, j), v in f.terms())
    c0 = terms.get((0, 0), 0)
    if c0 == 0:
        return False
    return all(v3(v) + i + j > v3(c0) for (i, j), v in terms.items() if (i, j) != (0, 0))


def main():
    mult = multiples(5)
    check_group_law(mult)
    print("group law: duplication and five three-point identities verified")
    results = {}
    for profile in ((1, 4, 5), (5, 4, 1), (2, 3, 5), (2, 5, 3), (5, 3, 2), (3, 5, 2)):
        raw = plane(profile, mult)
        content, factors = raw.factor()
        big = [(g, e) for g, e in factors if g.total_degree() > 1]
        small = sorted((str(g), int(e)) for g, e in factors if g.total_degree() <= 1)
        assert len(big) == 1 and big[0][1] == 1
        g = big[0][0]
        terms = dict(((int(i), int(j)), int(v)) for (i, j), v in g.terms())
        const, lin_d, lin_s = terms.get((0, 0)), terms.get((1, 0), 0), terms.get((0, 1), 0)
        even = all(i % 2 == 0 for i, j in terms)
        free = three_adic_free(g)
        print(profile, "content", content, "linear factors", small,
              "big factor degree", g.total_degree(), "even in d", even,
              "F(0,0), F_d, F_s =", const, lin_d, lin_s,
              "F(0,0) mod 9 =", const % 9, "no zero on (3Z_3)^2:", free, flush=True)
        results[profile] = g
    # The exclusion holds for 145 in both endpoint orders; it fails (as it must) for 235/253.
    assert three_adic_free(results[(1, 4, 5)]) and three_adic_free(results[(5, 4, 1)])
    assert not three_adic_free(results[(2, 3, 5)]) and not three_adic_free(results[(2, 5, 3)])
    # (5,4,1) is (1,4,5) with s -> -s
    swapped = CTX.from_dict({(int(i), int(j)): int(v)*(-1)**int(j)
                             for (i, j), v in results[(1, 4, 5)].terms()})
    assert swapped == results[(5, 4, 1)] or swapped == -results[(5, 4, 1)]
    if "--compare" in sys.argv:
        root = Path(__file__).resolve().parents[2]
        sys.path.insert(0, str(root/"squares/effective"))
        from curves import components
        for profile in ((1, 4, 5), (2, 3, 5), (2, 5, 3)):
            theirs, = [f for f, k in components(profile) if f.total_degree() > 1]
            mine = results[profile]
            same = str(theirs) == str(mine) or str(-theirs) == str(mine)
            print(profile, "identical to squares/effective/curves.py factor:", same)
            assert same
    return results


if __name__ == "__main__":
    main()
