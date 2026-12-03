#!/usr/bin/env python3
"""Certify a Weber root field's class number from its absolute polynomial."""

import argparse
from resource import RLIMIT_AS, setrlimit

from part7_gaussian import P, i, smallest, x


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primes", type=int, nargs="+", choices=(29, 37, 41, 53, 61))
    parser.add_argument("--estimate", action="store_true", help="skip unconditional class-number certification")
    args = parser.parse_args()
    setrlimit(RLIMIT_AS, (1_500_000_000, 1_500_000_000))
    for p in args.primes:
        f = smallest(p)
        e = int(f.poldegree())
        conjugate = sum(f.polcoef(j).lift().subst("y", -i) * x**j for j in range(e+1))
        norm = (f * conjugate).liftall()
        coefficients = [int(norm.polcoef(j)) for j in range(2*e+1)]
        assert all(norm.polcoef(j) == c for j, c in enumerate(coefficients))
        absolute = P.Polrev(coefficients, x)
        reduced = P.polredbest(absolute)
        field = P.bnfinit(reduced, 1)
        assert P("z -> z.disc")(field) == (-4)**e * p**(e-1)
        number = int(field.bnf_get_no())
        cyclic = field.bnf_get_cyc()
        print(p, "class number before certification", number, "cyclic factors", cyclic, flush=True)
        if not args.estimate:
            assert field.bnfcertify(1)
            print(p, "class number", number, "cyclic factors", cyclic, "certified 1", flush=True)


if __name__ == "__main__":
    main()
