"""Exact trace fibres for cyclic centres in packet order."""
from argparse import ArgumentParser
from collections import defaultdict
from functools import cache
from itertools import combinations_with_replacement, permutations, product
import sys

from flint import fmpz_poly
from sympy import Poly, QQ, Symbol


Z = Symbol("Z")
K = QQ.frac_field(Z)
z, = K.gens
ONE = fmpz_poly([1])
VARIABLE = fmpz_poly([0, 1])


@cache
def multiple(n):
    """The multipliers of x(W) and y(W) for [n]W, with z=y(W)^2/B."""
    if n < 0:
        x, y = multiple(-n)
        return x, -y
    if n == 1:
        return K.one, K.one
    k, r = divmod(n, 2)
    a, b = multiple(k)
    c, d = multiple(k+r)
    if r:
        slope = (d-b)/(c-a)
    else:
        slope = 3*(z-1)*a*a/(2*z*b)
    x = z*slope*slope/(z-1)-a-c
    return x, slope*(a-x)-b


@cache
def homogeneous(n):
    y = multiple(n)[1]
    a = Poly(y.numer.as_expr(), Z, domain=QQ)
    b = Poly(y.denom.as_expr(), Z, domain=QQ)
    a_denom, a = a.clear_denoms()
    b_denom, b = b.clear_denoms()
    return (fmpz_poly([int(c*b_denom) for c in reversed(a.all_coeffs())]),
            fmpz_poly([int(c*a_denom) for c in reversed(b.all_coeffs())]))


def trace(triple):
    nonzero = [homogeneous(n) for n in triple if n]
    if not nonzero:
        return fmpz_poly()
    if len(nonzero) == 1:
        return nonzero[0][1]
    (a, r), (b, s) = nonzero[:2]
    if len(nonzero) == 2:
        return a*s+b*r
    c, t = nonzero[2]
    return VARIABLE*(a*b*t+a*c*s+b*c*r)+r*s*t


def factor_key(f):
    return tuple(map(int, f.coeffs()))


def index_triples(bound):
    generic = set()
    factors = defaultdict(set)
    polynomials = defaultdict(set)
    for t in combinations_with_replacement(range(-bound, bound+1), 3):
        nt = tuple(-n for n in reversed(t))
        if t < nt:
            continue
        f = trace(t)
        if not f:
            assert t == (0, 0, 0) or t[0] == -t[2] and t[1] == 0
            generic.update((t, nt))
            continue
        f = f.primitive_part() if hasattr(f, "primitive_part") else f//f.content()
        if f.leading_coefficient() < 0:
            f = -f
        polynomials[factor_key(f)].update((t, nt))
    for i, (coefficients, triples) in enumerate(polynomials.items(), 1):
        f = fmpz_poly(list(coefficients))
        for g, _ in f.factor()[1]:
            if g in (VARIABLE, VARIABLE-1):
                continue
            factors[factor_key(g)].update(triples)
        if i % 100 == 0:
            print(f"factored {i}/{len(polynomials)}", file=sys.stderr, flush=True)
    return generic, factors


def boards(triples):
    ordered = set(q for t in triples for q in permutations(t))
    third = defaultdict(set)
    for a, b, c in ordered:
        third[a, b].add(c)
    for a, b in product(ordered, repeat=2):
        for c in product(*(third[x, y] for x, y in zip(a, b))):
            if c in ordered:
                yield a+b+c


ROWCOL = tuple(permutations(range(3)))


def canonical(board):
    keys = []
    for p, q in product(ROWCOL, repeat=2):
        for swap in (False, True):
            data = tuple(board[3*j+i] if swap else board[3*i+j] for i in p for j in q)
            keys.extend((data, tuple(-x for x in data)))
    return min(keys)


def main():
    parser = ArgumentParser()
    parser.add_argument("bound", type=int, nargs="?", default=11)
    parser.add_argument("--factors-only", action="store_true")
    args = parser.parse_args()
    generic, fibres = index_triples(args.bound)
    print("generic", sorted(generic), flush=True)
    print("factors", len(fibres), flush=True)
    for f, triples in sorted(fibres.items(), key=lambda item: (len(item[0]), item[0])):
        print(f, tuple(sorted(triples)), flush=True)
        if not args.factors_only:
            rows = {canonical(b) for b in boards(triples | generic)
                    if any(tuple(sorted(b[3*i:3*i+3])) not in generic or
                           tuple(sorted(b[i::3])) not in generic for i in range(3))}
            print("arrays", len(rows), sorted(rows), flush=True)


if __name__ == "__main__":
    main()
