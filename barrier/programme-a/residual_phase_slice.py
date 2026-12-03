"""Count simple phase-branch places in the nonexceptional (1,1) row slices."""

from resource import RUSAGE_SELF, getrusage
from time import monotonic

from sympy import CRootOf, Poly, QQ, cancel, diff, expand, factor_list, rem, resultant, symbols

from cayley_intersection import TERMS


def row_pairs_direct(p):
    """Enumerate the normalization of a packet over a small prime field."""
    pairs = set()
    for t in range(p):
        for root in range(p):
            if (root**2 + t*(4*t*t+7*t+4)) % p:
                continue
            a, b = 3*t*t+4*t+2, t*(2*t*t+4*t+3)
            if (a*a-(t*root)**2)*(b*b-root**2) % p:
                pairs.add(((a-t*root)*pow(a+t*root, -1, p) % p,
                           (b-root)*pow(b+root, -1, p) % p))
    return {(x, z) for x, z in pairs
            if z not in (0, 1, p-1) and (pow(x*z, -1, p), z) in pairs}


def compact_model_identities():
    t, y = symbols("t y")
    f = 4*t*t+7*t+4
    a, b = 3*t*t+4*t+2, t*(2*t*t+4*t+3)
    factor = 4*(t+1)**3*(t*t+t+1)
    assert expand(a*a+t**3*f-factor) == 0
    assert expand(b*b+t*f-t*factor) == 0
    u, v = (a-t*y)/(a+t*y), (b-y)/(b+y)

    def logarithmic_derivative(g):
        return cancel((diff(g,t)-diff(g,y)*diff(t*f,t)/(2*y))/g)

    ratio = -t*(t*t+2*t+2)/(2*t*t+2*t+1)
    num = cancel(logarithmic_derivative(u)-ratio*logarithmic_derivative(v)).as_numer_denom()[0]
    assert rem(num, y*y+t*f, y) == 0
    assert rem(a+t*b, t*t+t+1, t) == 0
    assert (9*9-61+3*192)//2 == 298
    assert (9*1251-61+3*3*6*(75-2*16-1))//2 == 6733


def main():
    start = monotonic()
    compact_model_identities()
    u, v = symbols("u v")
    s = sum(c*u**i*v**j for c, i, j in TERMS)
    reverse = sum(c*u**(5-i)*v**(5+j-i) for c, i, j in TERMS)
    jacobian = diff(s, u)*diff(reverse, v) - diff(reverse, u)*diff(s, v)
    factors = factor_list(resultant(s, reverse, u), v)[1]
    assert sorted((Poly(f, v).degree(), e) for f, e in factors) == [
        (1, 4), (1, 7), (1, 16), (8, 1), (12, 2)]
    for f, multiplicity in factors:
        degree = Poly(f, v).degree()
        if degree == 1:
            continue
        field = QQ.algebraic_field(CRootOf(f, v, 0))
        ring = field.poly_ring(u)
        x, z = ring.gens[0], field.unit

        def evaluate(expression):
            return sum(ring(c)*x**i*z**j
                       for (i, j), c in Poly(expression, u, v).terms())

        gcd = evaluate(s).gcd(evaluate(reverse))
        assert gcd.degree() == multiplicity
        assert gcd.gcd(gcd.diff(x)).degree() == 0
        assert gcd.gcd(evaluate(jacobian)).degree() == 0
        print(f"v degree {degree}, transverse points per root {multiplicity}")
    for p in (7, 11, 13, 17, 19, 23, 29, 31):
        plane = {(x, z) for x in range(1, p) for z in range(2, p-1)
                 if int(s.subs({u: x, v: z})) % p == 0
                 and int(reverse.subs({u: x, v: z})) % p == 0}
        assert plane == row_pairs_direct(p), (p, plane, row_pairs_direct(p))
        print(f"prime {p}: {len(plane)} plane pairs agree with direct packet normalization")
    print(f"elapsed {monotonic()-start:.3f}s, peak RSS {getrusage(RUSAGE_SELF).ru_maxrss} KiB")


if __name__ == "__main__":
    main()
