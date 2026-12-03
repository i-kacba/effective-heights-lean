"""Exact box counts, isolated-height bound and Latin genus bookkeeping."""

from fractions import Fraction
from itertools import product
from math import gcd, prod


def upper_chart_count(bound):
    count = 0
    for d in range(1, bound + 1):
        for h in range(1, d + 1):
            if d % h:
                continue
            for b in range(h):
                slots = sum((d-b*j)//h - (-d-b*j-1)//h
                            for j in range(-h, h+1)) - 1
                count += 2 * slots**7
    return count


def lower_examples():
    rays = [(i, j) for i in range(1, 10) for j in range(-9, 10)
            if j and i*i+j*j <= 96 and gcd(i, j) == 1]
    return len(rays), (prod(range(len(rays)-6, len(rays)+1)) + 71)//72


def isolated_bound(delta, ratio):
    deg_v = 3**4 * 472392
    deg_coset = 18 * min(36 * delta**2, 27 * ratio**2 - 1)
    bezout = sum(Fraction(1, 2*(i+j+1)) for i in range(5) for j in range(3))
    bezout += (3**9 - 4) * Fraction(6932, 10000)
    assert bezout < 13700
    return (deg_v * deg_coset * (225 + 243 + bezout) + 81)/3 + 7


def latin_genera():
    arithmetic_genus = 1 + 18*3//2
    conic = 1 + (-12 + sum(6-gcd(6,k) for k in (3,3,2,2,1,1)))//2
    boundary_counts = []
    for r, s in ((1, 0), (2, 0), (0, 1)):
        pairs = triples = 0
        group = tuple(product(range(3), range(2)))
        for (u, a), (v, b) in product(group, repeat=2):
            w, c = (u+v+r) % 3, (a+b+s) % 2
            signs = [j for j, k in ((u, a), (v, b), (w, c)) if j and not k]
            if 1 in signs and 2 in signs:
                pairs += len(signs) == 2
                triples += len(signs) == 3
        boundary_counts.append((pairs, triples))
    assert boundary_counts == [(2, 2), (2, 2), (6, 0)]
    flex, _, two = (arithmetic_genus - 3*pairs - 6*triples
                    for pairs, triples in boundary_counts)
    assert (conic, flex, two) == (7, 10, 10)
    return conic, flex, two


if __name__ == "__main__":
    print("Cramer descriptions through 112, up to placement of the pivot:", upper_chart_count(112))
    print("Distinct primitive rays, abstract lower count after symmetry:", lower_examples())
    bound = isolated_bound(112, 97)
    assert bound < 824 * 10**15
    print("Isolated log Z < %.12g by rational upper bound" % float(bound))
    print("Normalised Latin genera:", latin_genera())
