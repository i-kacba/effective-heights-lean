"""Emit plane eliminants and Singular genus commands for one E or F row."""

import argparse
from itertools import product

from flint import fmpz_mpoly_ctx, nmod_poly
from sympy import Poly, cancel, expand, resultant, symbols

from parallel_shape_curves import a, b, polynomial_pair, shape, t, y
from cayley_intersection import TERMS

c, e, x, z, w = symbols("c e x z w")


def c_readings(variable):
    _, readings = shape("C")
    conic_t = (14-6*variable)/(variable**2-9)
    conic_y = 3+variable*conic_t
    return tuple(cancel((n/d).subs({t: conic_t, y: conic_y}, simultaneous=True))
                 for n, d in readings)


def row_relation(role):
    u, v = symbols("u v")
    if role == "A":
        return Poly(sum(c0*u**i*v**j for c0,i,j in TERMS),u,v)
    if role in ("B+", "B-"):
        _, off = shape(role)
        q = (x*x-9)/(x*x+3)
        c0,c1 = [cancel((n/d).subs(y,x*(t-1)).subs(t,q)) for n,d in off]
    else:
        assert role == "C"
        c0,c1 = c_readings(x)
    n0, d0 = c0.as_numer_denom()
    n1, d1 = c1.as_numer_denom()
    factors = mixed_factors(Poly(resultant(n0-u*d0,n1-v*d1,x), u,v))
    assert len(factors) == 1
    return factors[0][0]


def eliminated(first, second, role):
    relations = {"-": b*c*e-e+a*b, "+": c*e+a*b*c-a, "F": c*e**2-a*e+a*a*b}
    if role in ("A", "B+", "B-", "C"):
        curve = row_relation(role)
        f = sum(c0*(a*b)**i*(c*e)**j*e**(curve.degree(0)-i)*a**(curve.degree(1)-j)
                for (i, j), c0 in curve.terms())
    else:
        f = relations[role]
    if first == "C" and role in relations:
        rt, st = c_readings(x)
        f = cancel(f.subs({a: rt, b: st}, simultaneous=True))
        if second == "C":
            ut, vt = c_readings(z)
            return Poly(cancel(f.subs({c: ut, e: vt}, simultaneous=True)).as_numer_denom()[0], x, z)
        f = f.subs({c: a, e: b}, simultaneous=True)
        rhs, off = shape("D")
        num, _ = polynomial_pair(f, rhs, off)
        num = Poly(num, y)
        return Poly(expand(num.nth(0)**2-rhs*num.nth(1)**2).subs(t, z), x, z)
    rhs0, off0 = shape(first)
    rhs1, off1 = shape(second)
    ring = fmpz_mpoly_ctx.get(("x", "z", "w", "y"), "lex")

    def get_polynomial(expression):
        terms = Poly(expression, x, z, w, y).terms()
        return ring.from_dict({ijk: int(c0) for ijk, c0 in terms})

    def norm(polynomial, square, variable):
        even, odd = ring.constant(0), ring.constant(0)
        grouped = {}
        for indices, c0 in polynomial.to_dict().items():
            power = indices[variable]
            key = indices[:variable]+(0,)+indices[variable+1:]
            grouped.setdefault(power, {})[key] = c0
        for power, coefficients in grouped.items():
            term = ring.from_dict(coefficients)*square**(power//2)
            if power % 2:
                odd += term
            else:
                even += term
        return even**2-square*odd**2

    chart0 = [tuple(get_polynomial(p.subs({t: x, y: w}, simultaneous=True))
                    for p in pair) for pair in off0]
    chart1 = [tuple(get_polynomial(p.subs(t, z)) for p in pair) for pair in off1]
    readings = chart0+chart1
    formal = Poly(f, a, b, c, e)
    polynomial = ring.constant(0)
    for indices, c0 in formal.terms():
        term = ring.constant(int(c0))
        for i, exponent in enumerate(indices):
            numerator, denominator = readings[i]
            term *= numerator**exponent*denominator**(formal.degree(i)-exponent)
        polynomial += term
    first_norm = norm(polynomial, get_polynomial(rhs1.subs(t,z)), 3)
    second_norm = norm(first_norm, get_polynomial(rhs0.subs(t,x)), 2)
    return Poly.from_dict({k[:2]: int(c0) for k,c0 in second_norm.to_dict().items()}, x, z)


def mixed_factors(polynomial):
    ring = fmpz_mpoly_ctx.get(("x", "z"), "lex")
    terms = {indices: int(c0) for indices, c0 in polynomial.terms()}
    output = []
    for factor, exponent in ring.from_dict(terms).factor()[1]:
        part = Poly.from_dict({k: int(c0) for k,c0 in factor.to_dict().items()}, x, z)
        if part.degree(x) and part.degree(z):
            output.append((part, exponent))
    return output


def smooth_points(part, prime):
    """Count smooth affine rational points by independent Horner evaluations."""
    n,m = part.degree_list()
    coefficients = [[int(part.nth(i,j)) % prime for j in range(m+1)] for i in range(n+1)]

    def horner(coeffs, a0):
        accumulated = 0
        for c0 in reversed(coeffs):
            accumulated = (accumulated*a0+c0) % prime
        return accumulated

    count, sample = 0, None
    for b0 in range(prime):
        specialized = [horner(row, b0) for row in coefficients]
        partial_z = [horner([j*c for j,c in enumerate(row)][1:], b0) for row in coefficients]
        partial_x = [i*c for i,c in enumerate(specialized)][1:]
        fibre = nmod_poly(specialized, prime)
        roots = sorted(int(r) for r, _ in fibre.roots()) if fibre else range(prime)
        for a0 in roots:
            if horner(partial_z,a0) or horner(partial_x,a0):
                count += 1
                if sample is None:
                    sample = a0, b0
    return count, sample


def smooth_points_direct(part, prime):
    """Direct sparse sum, independent of the two Horner specializations."""
    vectors = []
    terms = [(i,j,int(c)) for (i,j),c in part.terms()]
    for dx, dz in ((0,0), (1,0), (0,1)):
        vectors.append([(i-dx,j-dz,c*(i if dx else j if dz else 1))
                        for i,j,c in terms if i >= dx and j >= dz])
    count = 0
    for a0,b0 in product(range(prime), repeat=2):
        evaluations = [sum(c*pow(a0,i,prime)*pow(b0,j,prime)
                           for i,j,c in vector) % prime for vector in vectors]
        count += evaluations[0] == 0 and bool(evaluations[1] or evaluations[2])
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rows", help="CC, CD, DD or two shape labels separated by a comma")
    parser.add_argument("role", choices=("-", "+", "F", "A", "B+", "B-", "C"))
    parser.add_argument("--characteristic", type=int, default=0)
    parser.add_argument("--genus", action="store_true")
    parser.add_argument("--smooth", action="store_true")
    parser.add_argument("--count", action="store_true")
    args = parser.parse_args()
    pairs = eliminated(*(args.rows.split(",") if "," in args.rows else args.rows), args.role)
    # Remove pure coordinate factors introduced by clearing the denominators.
    parts = mixed_factors(pairs)
    if args.count:
        for part, _ in parts:
            assert args.characteristic > 3
            assert Poly(part, x, z, modulus=args.characteristic).degree_list() == part.degree_list()
            assert smooth_points(part, 7)[0] == smooth_points_direct(part, 7)
            print(part.degree_list(), smooth_points(part, args.characteristic))
        raise SystemExit
    print('LIB "normal.lib";')
    print(f"ring R={args.characteristic},(x,z),dp;")
    print(f'"component degrees: {[(p.degree_list(), m) for p, m in parts]}";')
    for index, (part, _) in enumerate(parts):
        name = f"f{index}"
        for i, j in product(range(2), repeat=2) if args.smooth else ((0, 0),):
            n, m = part.degree_list()
            chart = sum(c*x**(n-a0 if i else a0)*z**(m-b0 if j else b0)
                        for (a0,b0), c in part.terms())
            print(f"poly {name}{i}{j}={str(chart).replace('**','^')};")
            name_here = f"{name}{i}{j}"
            if args.smooth:
                jac = f"J{index}{i}{j}"
                print(f'ideal {jac}={name_here},diff({name_here},x),diff({name_here},z);')
                print(f'"singular scheme in chart {i} {j}",dim(std({jac})),vdim(std({jac}));')
                print(f'poly h=diff(diff({name_here},x),x)*diff(diff({name_here},z),z)'
                      f'-diff(diff({name_here},x),z)^2;')
                print(f'"Hessian zero at a singularity",dim(std({jac}+ideal(h)));')
                print('kill h;')
            elif args.genus:
                print(f'ideal I{index}={name_here}; "genus {index}",genus(I{index});')
            else:
                print(f'"factor count {index}",size(factorize({name_here},1));')
    print("quit;")
