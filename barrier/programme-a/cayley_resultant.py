"""Eliminate two Cayley variables by nested FLINT resultants."""

import argparse
import resource
import sys
from time import monotonic

from flint import fmpz_mpoly_ctx, fmpz_poly, nmod_mpoly_ctx, nmod_poly

from cayley_intersection import TERMS


def build_system(context, section):
    gens = context.gens()
    x, y, z = gens[:3]
    d = gens[3] if section is None else section
    values = (x, y, z)
    equations = [
        sum(c*current**i*values[k-1]**j*d**(5-j) for c, i, j in TERMS)
        for k, current in enumerate(values)
    ]
    diagonal = sum(c*x**(i+j-3)*d**(5-j) for c, i, j in TERMS)
    return equations, diagonal


def main(prime, sections, emit_polynomial):
    for section in sections or [None]:
        start = monotonic()
        names = ("x", "y", "z", "d") if section is None else ("x", "y", "z")
        context = nmod_mpoly_ctx.get(names, modulus=prime) if prime else fmpz_mpoly_ctx.get(names)
        x = context.gen(0)
        equations, diagonal = build_system(context, section)
        print(f"prime {prime}, section {section}", flush=True)
        first = equations[0].resultant(equations[2], "z")
        print(f"first resultant: {first.degrees()}, {len(first)} terms", flush=True)
        second = equations[1].resultant(first, "y")
        if second.is_zero():
            print("vanishing second resultant", flush=True)
            continue
        x_order = min(m[0] for m in second.monoms())
        residual, remainder = divmod(second / x**x_order, diagonal)
        assert remainder.is_zero()
        print(
            f"second resultant: {second.degrees()}, x-order {x_order};"
            f" residual {residual.degrees()}, {len(residual)} terms;"
            f" elapsed {monotonic()-start:.3f}s",
            flush=True,
        )
        if prime:
            _, factors = residual.factor()
            degrees = sorted((f.degrees(), e) for f, e in factors)
            print(f"factor degrees and multiplicities: {degrees}", flush=True)
            if section is None:
                moving = [(f, e) for f, e in factors if f.degrees()[0] > 0]
                if len(moving) == 1 and moving[0][1] == 1:
                    polynomial = moving[0][0]
                    degree = polynomial.degrees()[0]
                    for d in range(2, prime - 1):
                        fiber = polynomial.subs({"d": d})
                        univariate = nmod_poly([int(fiber[i, 0, 0, 0])
                                                for i in range(degree + 1)], prime)
                        if univariate.degree() == degree and univariate.gcd(univariate.derivative()).degree() == 0:
                            linear = [f for f, _ in univariate.factor()[1] if f.degree() == 1]
                            if linear:
                                print(f"smooth rational point: d={d}, linear factor {linear[0]}",
                                      flush=True)
                                break
        elif section is None:
            by_x_degree = {}
            for (i, j, k, l), c in zip(residual.monoms(), residual.coeffs()):
                assert j == k == 0
                by_x_degree.setdefault(i, {})[l] = c
            content = fmpz_poly()
            for terms in by_x_degree.values():
                coefficients = [terms.get(l, 0) for l in range(max(terms) + 1)]
                content = content.gcd(fmpz_poly(coefficients))
            print(f"content in the parameter: {str(content).replace('x', 'd')}", flush=True)
            if emit_polynomial:
                divisor = context.from_dict({(0,0,0,j): content[j]
                                             for j in range(content.degree() + 1) if content[j]})
                primitive = residual / divisor
                print("POLYNOMIAL_BEGIN", primitive, "POLYNOMIAL_END", sep="\n", flush=True)
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        if sys.platform == "darwin":
            rss //= 1024
        print(f"finished in {monotonic()-start:.3f}s, peak RSS {rss} KiB", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prime", type=int)
    parser.add_argument("sections", nargs="*", type=int,
                        help="leave empty for the generic parameter")
    parser.add_argument("--emit-polynomial", action="store_true",
                        help="print the primitive polynomial of the characteristic-zero generic resultant")
    args = parser.parse_args()
    if any((d % args.prime if args.prime else d) == 0 for d in args.sections):
        parser.error("the Cayley ratio parameter must be nonzero")
    if args.emit_polynomial and (args.prime or args.sections):
        parser.error("--emit-polynomial requires the generic characteristic-zero parameter")
    main(args.prime, args.sections, args.emit_polynomial)
