"""Branch divisors of the small oriented parallel shape quotients."""

from collections import Counter
from resource import RUSAGE_SELF, getrusage
from time import monotonic

from sympy import Poly, Rational, cancel, discriminant, expand, factor_list, gcd, rem, symbols

a, b, d, t, y = symbols("a b d t y")


def correspondence(role, x):
    if role == "-":
        return (1-x)/x
    if role == "+":
        return 1/(1+x)
    assert role == "F"
    return 1-x


def shape(curve):
    """Off readings at the first, symmetric row and their common quadratic field."""
    if curve == "A":
        base = -t*(4*t*t+7*t+4)
        scale = t*(t*t+t+1)
        cubed = tuple(p**3 for p in (t*(t+1),t+1,t*t+t+1))
        off_slots = (0,1)
    elif curve in ("B+", "B-"):
        base, scale = -3*(t-1)*(t+3), 3*(t-1)
        cubed = ((t+2)**3,27*t,(t-1)**3)
        off_slots = (1,2) if curve == "B+" else (2,1)
    elif curve == "C":
        base, scale = 9*t*t+14*t+9, 3*t
        cubed = ((t+1)**3,t**3,1)
        off_slots = (1,2)
    else:
        assert curve == "D"
        base, scale = (t*t-t+1)*(t*t+3*t+5), 2*(1-t)*(2*t-1)*(t*t-t+1)
        cubed = tuple(p**3 for p in (2*t-1,1-t*t,t*t-t+1))
        off_slots = (0,1)
    total = sum(cubed)
    assert expand(2*sum(c*c for c in cubed)-total**2-scale**2*base) == 0
    off = [2*cubed[i]-total for i in off_slots]
    sample = {"A": 2, "B+": 8, "B-": 8, "C": 2, "D": Rational(3,4)}[curve]
    assert all(o.subs(t,sample) < 0 for o in off)
    return expand(base), tuple((o+scale*y, o-scale*y) for o in off)


def polynomial_pair(expression, base, off):
    """Express a rational function as two polynomials reduced modulo y^2-base."""
    num, den = cancel(expression).as_numer_denom()
    polynomials = Poly(num, a, b), Poly(den, a, b)
    degrees = [max(p.degree(z) for p in polynomials) for z in (a, b)]
    ((an, ad), (bn, bd)), (i, j) = off, degrees
    return tuple(rem(expand(sum(c*an**k*ad**(i-k)*bn**l*bd**(j-l)
                                for (k, l), c in p.terms())), y*y-base, y)
                 for p in polynomials)


def factor_orders(polynomial):
    return {Poly(f, t).monic(): m for f, m in factor_list(polynomial, t)[1]}


def valuation_vectors(base, pairs):
    """Return (number of geometric places, valuations of rational functions).

    At an unramified base place a primitive numerator can vanish on at most
    one sheet. Its norm gives the order there. At a branch of the initial
    double cover the whole norm order belongs to its one place.
    """
    branch = set(factor_orders(base))
    result = []
    for at_infinity in (False, True):
        polynomials = [p for pair in pairs for p in pair]
        if at_infinity:
            half = Poly(base, t).degree()//2
            transformed = []
            for num, den in pairs:
                shift = max(i+half*j for p in (num, den) for (i, j), _ in Poly(p, t, y).terms())
                transformed.extend(sum(c*t**(shift-i-half*j)*y**j
                                       for (i, j), c in Poly(p, t, y).terms())
                                   for p in (num, den))
            polynomials = transformed
            rhs = expand(t**(2*half)*base.subs(t, 1/t))
        else:
            rhs = base

        entries, support = [], set()
        for polynomial in polynomials:
            f = polynomial.coeff(y, 0)
            g = polynomial.coeff(y, 1)
            common = gcd(f, g)
            f, g = (cancel(h/common) for h in (f, g))
            orders = factor_orders(common)
            norms = factor_orders(expand(f*f-rhs*g*g))
            entries.append((Poly(f, t), Poly(g, t), orders, norms))
            support.update(orders)
            support.update(norms)
        if at_infinity:
            support.intersection_update({Poly(t, t).monic()})
        for factor in support:
            if not at_infinity and factor in branch:
                orders = [2*common.get(factor, 0)+norm.get(factor, 0)
                          for _, _, common, norm in entries]
                result.append((factor.degree(), orders))
                continue
            reference = next(((f, g) for f, g, _, norm in entries if factor in norm), None)
            v1, v2 = [], []
            for f, g, common, norm in entries:
                m, n = common.get(factor, 0), norm.get(factor, 0)
                same = reference is not None and (f*reference[1]-g*reference[0]).rem(factor).is_zero
                v1.append(m+n if same else m)
                v2.append(m if same else m+n)
            result.extend([(factor.degree(), v1), (factor.degree(), v2)])
    tally = Counter()
    for number, orders in result:
        values = tuple(orders[i]-orders[i+1] for i in range(0, len(orders), 2))
        tally[values] += number
    for i in range(len(pairs)):
        assert sum(count*values[i] for values, count in tally.items()) == 0
    return tally


def quotient(curve, roles):
    base, off = shape(curve)
    genus = Poly(base, t).degree()//2-1
    off_next = d*correspondence(roles[1], d*b)
    poly = Poly(cancel(d*correspondence(roles[0], off_next)-a).as_numer_denom()[0], d)
    if roles == "FF":
        # The local simple pole of b proves irreducibility in characteristic zero.
        ap, bp = a/b, 1/b
        cp = bp-1/(3*b**2)
        cq = -ap+1/(3*b**2)-2/(27*b**3)
        delta = -4*cp**3-27*cq**2
        vectors = valuation_vectors(base, [polynomial_pair(expr, base, off)
                                           for expr in (cp, cq, delta, a, b)])
        assert any(vb == -1 and va == 0 for (_, _, _, va, vb) in vectors)
        three = sum(n for (p, q, _, _, _), n in vectors.items() if q % 3 and 3*p > 2*q)
        two = sum(n for (_, _, de, _, _), n in vectors.items() if de % 2)
        assert three
        return 3, 1+(3*(2*genus-2)+2*three+two)//2, (three, two)
    if poly.degree() == 2:
        delta = discriminant(poly.as_expr(), d)
        order = 2
    else:
        assert poly.degree() == 1
        d0 = -poly.nth(0)/poly.nth(1)
        z = off_next.subs(d, d0)
        delta = (1+z)/(1-z) if roles[0] == "+" else 1/(2*z-1)
        order = 3
    vectors = valuation_vectors(base, [polynomial_pair(delta, base, off)])
    branch = sum(n for (v,), n in vectors.items() if v % order)
    assert branch
    return order, 1+(order*(2*genus-2)+(order-1)*branch)//2, branch


if __name__ == "__main__":
    start = monotonic()
    for curve in "CD":
        for roles in ("--", "-+", "+-", "-F", "+F", "FF"):
            print(curve+roles, quotient(curve, roles), flush=True)
    print(f"elapsed {monotonic()-start:.3f}s, peak RSS {getrusage(RUSAGE_SELF).ru_maxrss} KiB")
