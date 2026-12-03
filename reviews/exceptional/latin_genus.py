"""Referee check E: the reference-packet curves of the Latin direction and their genera.

Independent derivation (own group law, SymPy) of the plane components in the
packet-shape plane (c = 1) on which the reference packet relation
P_a + P_b - P_c = tau holds, for tau = O (zero offset), tau = +-T (flex
offsets: x of the sum vanishes) and tau = 2-torsion (y of the sum vanishes).
Geometric genus and absolute irreducibility by numerical monodromy
(monodromy_genus.py), plus the contact data that make the cyclic lifts
irreducible.  The root curve on X is the reciprocal Latin array over the
plane component (birational), so its genus is the plane genus.
"""

from sympy import (Poly, cancel, expand, factor_list, gcd, numer, resultant, symbols,
                   together, discriminant, factor, sqrt, I, Rational)

from monodromy_genus import genus

a, b = symbols('a b')


def plane_curves():
    c = 1
    D = expand((a**3 - b**3 - c**3)**2 - 4*b**3*c**3)
    Pa = (4*b*c, 4*(a**3 - b**3 - c**3))
    Pb = (4*a*c, 4*(b**3 - a**3 - c**3))
    Pc = (4*a*b, 4*(c**3 - a**3 - b**3))
    for P in (Pa, Pb, Pc):
        assert expand(P[1]**2 - P[0]**3 - 16*D) == 0

    def add(P, Q):
        lam = (Q[1] - P[1])/(Q[0] - P[0])
        x = lam**2 - P[0] - Q[0]
        return cancel(x), cancel(lam*(P[0] - x) - P[1])
    S = add(Pa, Pb)
    F = add(S, (Pc[0], -Pc[1]))
    conic_gcd = gcd(numer(together(S[0] - Pc[0])), numer(together(S[1] - Pc[1])))
    (conic, _), = factor_list(conic_gcd)[1]
    (sextic, e6), = factor_list(numer(together(F[0])))[1]
    (nonic, e9), = factor_list(numer(together(F[1])))[1]
    assert e6 == e9 == 1
    return D, conic, sextic, nonic


def lift_contacts(D, curve, expected):
    """Local intersection order of the curve with D = 0 at the cusp fibre b^2+b+1 = 0."""
    res = Poly(resultant(curve, D, a), b)
    base = Poly(b**2 + b + 1, b)
    order = 0
    while res.rem(base).is_zero:
        res = res.exquo(base)
        order += 1
    return order


if __name__ == '__main__':
    D, conic, sextic, nonic = plane_curves()
    print('tau = O      :', conic, '= 0')
    print('tau = +-T    : degree', Poly(sextic, a, b).total_degree(), 'factor of x(P_a+P_b-P_c)')
    print('tau = T_2    : degree', Poly(nonic, a, b).total_degree(), 'factor of y(P_a+P_b-P_c)')
    # conic: D restricted to the parametrised conic has a simple zero, so w^6 = D is irreducible
    t = symbols('t')
    aa = (1 + t)/(1 + t + t**2)
    bb = t*aa
    assert cancel(conic.subs({a: aa, b: bb})) == 0
    Dt = factor(cancel(D.subs({a: aa, b: bb})))
    print('D on the conic:', Dt)
    for name, curve, expected in (('sextic', sextic, 2), ('nonic', nonic, 3)):
        order = lift_contacts(D, curve, expected)
        print(f'{name}: total intersection order with D over the cusp fibre b^2+b+1 = 0: {order}')
    for name, curve in (('conic', conic), ('sextic', sextic), ('nonic', nonic)):
        res = genus(curve)
        print(f'{name}: sheets {res["sheets"]}, critical values {res["critical"]}, '
              f'monodromy orbits {res["orbits"]} (1 = absolutely irreducible), geometric genus {res["genus"]}')
