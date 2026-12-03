"""Exact curve-dimensional tests for the Latin (U,V,U+V) direction.

The tests are relative to the chart with all abscissae finite and nonzero.
A surviving shifted packet equation cannot follow from a point test: the
certificate tests its numerator in the relevant component function field.
"""

from itertools import product
from sympy import I, Poly, QQ, groebner, resultant, sqrt, symbols
from sympy.polys.fields import field

field_ab, a, b = field('a,b', QQ)
a0, b0 = field_ab.symbols
D = (a**3-b**3-1)**2 - 4*b**3
X = [4*b, 4*a, 4*a*b]
Y = [4*(a**3-b**3-1), 4*(b**3-a**3-1), 4*(1-a**3-b**3)]
P = list(zip(X, Y))


def add(left, right):
    x, y = left
    u, v = right
    slope = (v-y)/(u-x) if x != u else 3*x*x/(2*y)
    summed = slope*slope-x-u
    return summed, slope*(x-summed)-y


sum_ab = add(P[0], P[1])
xf, yf = add(sum_ab, (X[2], -Y[2]))
conic = a*a+a*b+b*b-a-b
raw_boundary = {Poly(f.as_expr(), a0, b0).monic() for f in (a, b, D)}


def nonboundary_factors(read):
    polynomial = Poly(read.numer.as_expr(), a0, b0, domain=QQ)
    return [(g.monic(), exponent) for g, exponent in polynomial.factor_list()[1]
            if g.monic() not in raw_boundary]


sextic, = nonboundary_factors(xf)
nonic, = nonboundary_factors(yf)
assert (sextic[0].total_degree(), sextic[1]) == (6, 1)
assert (nonic[0].total_degree(), nonic[1]) == (9, 1)
assert Poly((a*b).as_expr(), a0, b0).gcd(sextic[0]).total_degree() == 0
common_numerator = Poly((sum_ab[0]-X[2]).numer.as_expr(), a0, b0).gcd(
    Poly((sum_ab[1]-Y[2]).numer.as_expr(), a0, b0)
)
assert common_numerator.monic() == Poly(conic.as_expr(), a0, b0).monic()


def cusp_contact(component, expected_order):
    omega = (-1+I*sqrt(3))/2
    form = component.as_expr()
    cusp_fibre = Poly(form.subs(b0, omega), a0, extension=omega)
    cusp_branch = Poly(D.as_expr().subs(b0, omega), a0, extension=omega)
    local_gcd = cusp_fibre.gcd(cusp_branch)
    assert local_gcd.degree() >= 1 and local_gcd.as_expr() == a0**local_gcd.degree()
    assert Poly(form.diff(b0).subs(a0, 0), b0, extension=omega).eval(omega) != 0
    intersection = Poly(resultant(form, D.as_expr(), a0), b0, domain=QQ)
    cusp_base = Poly(b0*b0+b0+1, b0, domain=QQ)
    order = 0
    while intersection.rem(cusp_base).is_zero:
        intersection = intersection.exquo(cusp_base)
        order += 1
    assert order == expected_order



def reduce_ab(read, component):
    numerator = Poly(read.numer.as_expr(), a0, b0, domain=QQ)
    denominator = Poly(read.denom.as_expr(), a0, b0, domain=QQ)
    assert denominator.rem(component) != 0
    return numerator.rem(component) == 0


def flex_pair(ell, v, shift):
    return [(ell+v, ell-v), (v-ell, 2*v), (2*v, ell+v)][shift]


def equation(pairs):
    numerator = denominator = 1
    for n, d in pairs:
        numerator *= n
        denominator *= d
    return numerator-denominator


u, v, xi = symbols('u v xi')
ell = [y.as_expr()/4 for y in Y]
quadratic_conic = groebner([v**2-D.as_expr(), conic.as_expr()], v, a0, b0, domain=QQ)


def flex_zero(shifts):
    residual = equation([flex_pair(value, v, shift) for value, shift in zip(ell, shifts)])
    return quadratic_conic.reduce(residual.expand())[1] == 0


def flex_nonzero(shifts, sign):
    v = yf/(4*sign)
    residual = equation([flex_pair(y/4, v, shift) for y, shift in zip(Y, shifts)])
    return reduce_ab(residual, sextic[0])


def two_pair(x, y, v, shifted, scaled_difference, shift_numerator):
    if not shifted:
        return y+4*v, y-4*v
    term = 4*v*scaled_difference**2
    return shift_numerator+term, shift_numerator-term


sextic_conic = groebner([u**3-D.as_expr(), v**2-D.as_expr(), xi**3+16, conic.as_expr()],
                       u, v, xi, a0, b0, domain=QQ)


def two_zero(shifts):
    pairs = [two_pair(x.as_expr(), y.as_expr(), v, shift,
                      x.as_expr()-xi*u, -3*xi**2*u**2*y.as_expr())
             for x, y, shift in zip(X, Y, shifts)]
    return sextic_conic.reduce(equation(pairs).expand())[1] == 0


def two_nonzero(shifts):
    # Here xi*u=xf on the selected 2-torsion branch. Work over the nonic
    # with a formal v^2=D. A nonzero quadratic norm rejects either sheet.
    rational_poly, w = field('w', field_ab)
    pairs = [two_pair(x, y, w, shift, x-xf, -3*xf**2*y)
             for x, y, shift in zip(X, Y, shifts)]
    residual = rational_poly(equation(pairs))
    coefficients = [field_ab.zero, field_ab.zero]
    for (power,), coeff in residual.numer.items():
        coefficients[power % 2] += coeff*D**(power//2)
    p, q = coefficients
    return reduce_ab(p*p-D*q*q, nonic[0])


def offset_counts():
    # The first row supplies a slot of each colour. Two pivots are zero
    # when q is expressed in a split complement to the standard direction.
    colours = [(i+j)%3 for i in range(3) for j in range(3)]
    totals = []
    for order in (2, 3):
        uniform = 0
        for tail in product(range(order), repeat=7):
            q = (0, 0, *tail)
            if all(q[i] == q[colours[i]] for i in range(9)):
                uniform += 1
        totals.append((order**7, uniform))
    assert totals == [(128, 2), (2187, 3)]
    print('offsets and curve-dimensional offsets:', 2187+3*(128-1), 3+3*(2-1))


if __name__ == '__main__':
    cusp_contact(sextic[0], 2)
    cusp_contact(nonic[0], 3)
    print('packet factor degrees and cusp contacts:', (2, 6, 9), (2, 3))
    for check, order in ((flex_zero, 3), (lambda shifts: flex_nonzero(shifts, 1), 3),
                         (lambda shifts: flex_nonzero(shifts, -1), 3), (two_zero, 2),
                         (two_nonzero, 2)):
        surviving = [shifts for shifts in product(range(order), repeat=3) if check(shifts)]
        assert surviving == [(0, 0, 0)], (check, surviving)
        print('surviving shifts:', surviving)
    offset_counts()
