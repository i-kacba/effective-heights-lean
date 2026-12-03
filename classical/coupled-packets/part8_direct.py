"""Independent affine addition and direct array enumeration on a small box."""
from collections import defaultdict
from itertools import combinations_with_replacement, permutations, product

from flint import fmpz_poly
from sympy import Poly, QQ, Symbol

from part8_centres import boards, canonical, index_triples, trace


Z = Symbol("Z")
K = QQ.frac_field(Z)
z, = K.gens
B = z**3*(z-1)**2
W = (z*(z-1), z*z*(z-1))


def add(P, Q):
    if P is None or Q is None:
        return Q if P is None else P
    x, y = P
    a, b = Q
    if a == x:
        if y+b == 0:
            return None
        slope = (3*x*x)/(2*y)
    else:
        slope = (b-y)/(a-x)
    u = slope*slope-x-a
    return u, slope*(x-u)-y


def primitive(f):
    return f//f.content() if f else f


def nondegenerate_factors(f):
    return {tuple(map(int, a.coeffs())) for a, _ in f.factor()[1]
            if a not in (fmpz_poly([0, 1]), fmpz_poly([-1, 1]))}


def direct_packet(triple, multiples):
    # Projectivize the actual ordinate rather than use the normalized recurrence.
    pairs = [(K.one, K.zero) if not n else
             (multiples[n][1].numer, multiples[n][1].denom) for n in triple]
    (y, a), (v, b), (w, c) = (tuple(map(K, pair)) for pair in pairs)
    h = y*v*c+v*w*a+w*y*b+B*a*b*c
    if not h:
        return fmpz_poly()
    p = Poly(h.numer.as_expr(), Z, domain=QQ).clear_denoms()[1]
    return fmpz_poly([int(n) for n in reversed(p.all_coeffs())])


def packets(bound):
    multiples = {0: None}
    for i in range(1, bound+1):
        P = add(multiples[i-1], W)
        multiples[i] = P
        multiples[-i] = P[0], -P[1]
    periodic = set()
    fibres = defaultdict(set)
    alphabet = range(-bound, bound+1)
    for t in combinations_with_replacement(alphabet, 3):
        a = direct_packet(t, multiples)
        b = trace(t)
        assert bool(a) == bool(b), t
        if a:
            pa = nondegenerate_factors(primitive(a))
            pb = nondegenerate_factors(primitive(b))
            assert pa == pb, (t, pa, pb)
            for f in pa:
                fibres[f].add(t)
        else:
            periodic.add(t)
    return periodic, fibres


def brute_boards(triples, bound):
    alphabet = range(-bound, bound+1)
    rows = [r for r in product(alphabet, repeat=3) if tuple(sorted(r)) in triples]
    for row1, row2, row3 in product(rows, repeat=3):
        if all(tuple(sorted(t)) in triples for t in zip(row1, row2, row3)):
            yield row1+row2+row3


def direct_canonical(board):
    rows = [board[0:3], board[3:6], board[6:9]]
    variants = []
    for layout in (rows, list(zip(*rows))):
        for r in permutations(layout):
            for cols in permutations(zip(*r)):
                flat = sum(tuple(zip(*cols)), ())
                variants.extend((flat, tuple(-x for x in flat)))
    return min(variants)


if __name__ == "__main__":
    periodic, fibres = packets(3)
    assert (periodic, fibres) == index_triples(3)
    periodic, fibres = packets(2)
    for rows in (periodic, *(periodic | t for t in fibres.values())):
        direct = set(brute_boards(rows, 2))
        assert direct == set(boards(rows))
        assert all(canonical(b) == direct_canonical(b) for b in direct)
    print("Independent packet check through 3 and direct arrays through 2 agree.")
