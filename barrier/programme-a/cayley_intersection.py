"""Emit the smaller Cayley system for the diagonal three-conic example."""

import argparse

from intersection import emit_saturation


# Coefficient and the exponents on the two off-slot readings.
TERMS = (
    (1, 5, 2), (3, 4, 3), (-2, 4, 1), (3, 3, 4), (-27, 3, 3), (21, 3, 2),
    (1, 3, 0), (1, 2, 5), (21, 2, 3), (-27, 2, 2), (3, 2, 1), (-2, 1, 4),
    (3, 1, 2), (1, 0, 3),
)


def verify():
    from sympy import Poly, Rational, expand, resultant, symbols

    t, u, v = symbols("t u v")
    a, b, delta = 3*t**2 + 4*t + 2, 2*t**2 + 4*t + 3, 4*t**2 + 7*t + 4
    ratio = (u + 1)*(v - 1)*t**2*b - (u - 1)*(v + 1)*a
    square = (u + 1)**2*t**3*delta + (u - 1)**2*a**2
    equation = sum(c*u**i*v**j for c, i, j in TERMS)
    assert expand(resultant(ratio, square, t) + 24576*(u - 1)**3*(u + 1)**5*equation) == 0
    assert expand(equation - equation.subs({u: v, v: u}, simultaneous=True)) == 0
    assert expand(equation - sum(c*u**(5-i)*v**(5-j) for c, i, j in TERMS)) == 0
    assert expand(equation.subs(u, 1) - (v + 1)**3*(v - 1)**2) == 0
    assert expand(u*equation.subs(v, 1/u) - 27*(u - 1)**2) == 0
    assert expand(sum(c*u**i*v**j for c, i, j in TERMS if i+j == 3) - (u+v)**3) == 0
    assert expand(sum(c*u**i*v**(5-j) for c, i, j in TERMS if i+5-j == 2) - (u-v)**2) == 0
    for first, second in ((1, 1), (1, -1), (-1, 1)):
        a = Poly(32*equation.subs(v, Rational(first, 2)), u, modulus=101)
        b = Poly(32*equation.subs({u: 2*second, v: u/2}, simultaneous=True), u, modulus=101)
        assert a.degree() == b.degree() == 5
        assert a.gcd(b).as_expr() == 1
        print(f"off-slot boundary {first, second}: gcd 1 at d=2 modulo 101")
    print("Cayley resultant identity verified")


def emit(characteristic, section, witness, decompose):
    variables = ("x", "y", "z")
    if decompose:
        print('LIB "primdec.lib";')
    else:
        print('LIB "elim.lib";')
    coefficient_ring = "(23,a)" if witness else (
        f"({characteristic},d)" if section is None else str(characteristic)
    )
    print(f"ring R={coefficient_ring},({','.join(variables)}),dp;")
    if witness:
        print("minpoly=a^2-10; number d=15+21*a;")
    elif section is not None:
        print(f"number d={section};")

    equations = []
    for i, current in enumerate(variables):
        previous = variables[i-1]
        equations.append("+".join(
            f"({c})*{current}^{k}*{previous}^{j}*d^{5-j}" for c, k, j in TERMS
        ))
    print(f"ideal I={','.join(equations)};")
    if witness:
        print("ideal Iw=x-(8+21*a),y-(10+16*a),z-(12+9*a);")
        print('"witness residual basis",reduce(I,std(Iw));')
        print('"section Jacobian at witness",reduce(det(jacob(I)),std(Iw));')
    print('"starting first basis";')
    print('ideal J=slimgb(I); "dimension before saturation",dim(J),"basis size",size(J);')
    factors = []
    for i, current in enumerate(variables):
        previous = variables[i-1]
        factors += [current, f"{current}-1", f"{previous}-d", f"{current}*{previous}-d"]
    emit_saturation(factors)
    if decompose:
        print('list P=minAssGTZ(J); "minimal primes",size(P);')
        print('for(int i=1;i<=size(P);i++){ideal K=P[i]; "prime",i,"dimension",dim(K); degree(K); K;}')
    print("quit;")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--characteristic", default=0, type=int)
    parser.add_argument("--decompose", action="store_true")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--slice", type=int)
    modes.add_argument("--witness-slice", action="store_true")
    modes.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if args.slice == 0:
        parser.error("the Cayley ratio parameter must be nonzero")
    if args.verify:
        verify()
    else:
        emit(args.characteristic, args.slice, args.witness_slice, args.decompose)
