"""Sparse discriminant atlas on chains of flats of the complete six-vertex graph."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product as assignments
import json
from math import gcd


ZERO = (0,) * 5


def add(*polynomials):
    result = Counter()
    for polynomial in polynomials:
        result.update(polynomial)
    return {e: c for e, c in result.items() if c}


def scaled(polynomial, scalar):
    return {e: scalar * c for e, c in polynomial.items()}


def product(*polynomials):
    result = {ZERO: 1}
    for polynomial in polynomials:
        terms = Counter()
        for a, ca in result.items():
            for b, cb in polynomial.items():
                terms[tuple(x+y for x, y in zip(a, b))] += ca*cb
        result = {e: c for e, c in terms.items() if c}
    return result


@lru_cache(maxsize=None)
def quartic(colours):
    positions = [{}]
    for i in range(5):
        gap = {tuple(int(j == i) for j in range(5)): 1}
        positions.append(add(positions[-1], gap))
    rows = [positions[i] for i, c in enumerate(colours) if c == 0]
    cols = [positions[i] for i, c in enumerate(colours) if c == 1]
    diff = add(*rows, *[scaled(c, -1) for c in cols])
    e2 = add(*[product(a, b) for a, b in combinations(rows, 2)],
             *[scaled(product(a, b), -1) for a, b in combinations(cols, 2)])
    e3 = add(product(*rows), scaled(product(*cols), -1))
    return add(product(e2, e2), scaled(product(diff, e3), -4))


def maximal_chains(partition):
    if len(partition) == 1:
        yield (partition,)
        return
    for i, j in combinations(range(len(partition)), 2):
        joined = tuple(sorted(partition[i]+partition[j]))
        coarse = tuple(sorted([b for k, b in enumerate(partition)
                               if k not in (i, j)] + [joined]))
        for tail in maximal_chains(coarse):
            yield (partition,) + tail


def flat_chains():
    faces = set()
    for chain in maximal_chains(tuple((i,) for i in range(6))):
        for mask in range(16):
            middle = tuple(chain[i+1] for i in range(4) if (mask >> i) & 1)
            faces.add((chain[0],) + middle + (chain[-1],))
    return sorted(faces)


def order_leaves(chain, group):
    if len(group) == 1:
        return group
    for partition in reversed(chain):
        children = [b for b in partition if set(b) <= set(group)]
        if len(children) > 1:
            return tuple(i for b in children for i in order_leaves(chain, b))
    raise ValueError(group)


def depth_level(chain, a, b):
    for level, partition in enumerate(reversed(chain[:-1])):
        if all(not (a in block and b in block) for block in partition):
            return level
    raise ValueError((a,b))


def row(chain):
    leaves = order_leaves(chain, tuple(range(6)))
    levels = tuple(depth_level(chain, a, b) for a,b in zip(leaves, leaves[1:]))
    coefficients = quartic(tuple(i//3 for i in leaves))
    return leaves, levels, coefficients


def increasing_exponents(exponent, levels):
    return tuple(sum(e for e, i in zip(exponent, levels) if i >= k)
                 for k in range(1, max(levels)+1))


def nondominated(exponents):
    return tuple(sorted(a for a in exponents if not any(
        a != b and all(x <= y for x,y in zip(b,a)) for b in exponents)))


def height_at_prime(coefficient, prime):
    order = 0
    while coefficient % prime == 0:
        coefficient //= prime
        order += 1
    return order, coefficient % prime


def feasible(inequalities):
    """Fourier–Motzkin over the rationals, carrying strict inequalities."""
    constraints = list(inequalities)
    while constraints:
        simplified = {}
        for coefficients, strict in constraints:
            if not any(coefficients[1:]):
                if coefficients[0] < strict:
                    return False
                continue
            common = gcd(*coefficients)
            normal = tuple(a // common for a in coefficients)
            simplified[normal] = max(simplified.get(normal, False), strict)
        if not simplified:
            return True

        def cost(i):
            return sum(r[i] > 0 for r in simplified)*sum(r[i] < 0 for r in simplified)

        index = min(range(1, len(next(iter(simplified)))), key=cost)
        lo, hi, constraints = [], [], []
        for coeff, strict in simplified.items():
            a, rest = coeff[index], coeff[:index]+coeff[index+1:]
            if a > 0:
                lo.append((a, rest, strict))
            elif a < 0:
                hi.append((-a, rest, strict))
            else:
                constraints.append((rest, strict))
        constraints.extend(
            (tuple(a*y+b*x for x,y in zip(r,s)), t or u)
            for a,r,t in lo for b,s,u in hi
        )
    return True


@lru_cache(maxsize=None)
def minimum_sets(scores):
    dim = len(scores[0])-1
    positive = [(tuple(int(i==j) for j in range(dim+1)),True)
                for i in range(1,dim+1)]
    out = []
    for mask in range(1,1 << len(scores)):
        base = scores[(mask & -mask).bit_length()-1]
        constraints = list(positive)
        for i,s in enumerate(scores):
            delta = tuple(a-b for a,b in zip(s,base))
            if mask & (1 << i):
                constraints.extend([(delta,False),(tuple(-a for a in delta),False)])
            else:
                constraints.append((delta,True))
        if feasible(constraints):
            out.append(mask)
    return tuple(out)


def divide_linear(poly, indices, prime=0):
    remainder = dict(poly)
    quotient = {}
    first, *others = indices
    while remainder:
        lead = max(remainder, key=lambda a: a[first])
        if not lead[first]:
            break
        multiplier = remainder.pop(lead)
        e = list(lead)
        e[first] -= 1
        quotient[tuple(e)] = multiplier
        for j in others:
            e[j] += 1
            key = tuple(e)
            c = remainder.get(key, 0)-multiplier
            if prime:
                c %= prime
            if c:
                remainder[key] = c
            else:
                remainder.pop(key, None)
            e[j] -= 1
    return quotient, remainder


def interval_forms(levels):
    return sorted({tuple(i for i in range(a,b) if levels[i] == min(levels[a:b]))
                   for a in range(5) for b in range(a+1,6)})


@lru_cache(maxsize=None)
def vanishes_on_residue_open(terms, levels, prime):
    poly = dict(terms)
    for form in interval_forms(levels):
        while any(e != ZERO for e in poly):
            quotient, rest = divide_linear(poly, form, prime)
            if rest:
                break
            poly = quotient
    return any(e != ZERO for e in poly)


@lru_cache(maxsize=None)
def integral_contents(terms, levels):
    poly = dict(terms)
    contents = set()
    for form in interval_forms(levels):
        while any(e != ZERO for e in poly):
            quotient, rest = divide_linear(poly, form)
            if rest:
                contents.add(gcd(*rest.values()))
                break
            poly = quotient
    contents.add(gcd(*(c for e,c in poly.items() if e!=ZERO)))
    return contents-{0,1}


def minima(terms, levels, prime):
    grouped = {}
    for e,c in terms.items():
        shift, unit = height_at_prime(c, prime) if prime else (0,c)
        score = (shift,)+increasing_exponents(e, levels)
        grouped.setdefault(score, []).append((e,unit))
    scores = nondominated(grouped)
    for mask in minimum_sets(scores):
        ties = [s for i,s in enumerate(scores) if mask & (1 << i)]
        larger = [s for i,s in enumerate(scores) if not mask & (1 << i)]
        initial = tuple(sorted(term for s in ties for term in grouped[s]))
        yield ties, larger, initial


def chambers(terms, levels, prime):
    for ties, larger, initial in minima(terms, levels, prime):
        yield ties, larger, vanishes_on_residue_open(initial, levels, prime)


def gram_input(w, v_d):
    """Return exact depths and active (i,j,signed kind,excess) from a gap record."""
    cells = tuple((i,j) for i in range(3) for j in range(3,6))
    armval = [sum(w[q] for q in cells if q != c and (q[0]==c[0] or q[1]==c[1]))
              for c in cells]
    h = [max(0,Fraction(v_d-a,6)) for a in armval]
    edges = []
    for i,j in combinations(range(9),2):
        if h[i]!=h[j]:
            continue
        a,b = cells[i]
        c,d = cells[j]
        if a==c:
            third,gap = (a,12-b-d),(b,d)
        elif b==d:
            third,gap = (3-a-c,b),(a,c)
        else:
            third=(3-a-c,12-b-d)
            excess=h[cells.index(third)]-h[i]
            if excess>0:
                edges.append((i,j,"transversal",excess))
            continue
        vh = w[third]+w[gap]+Fraction(v_d,2)-min(armval[i],armval[j])-3*h[i]
        if vh>0:
            edges.append((i,j,"axis",vh))
    return h,edges


def type_profiles(edges):
    """Return all realizable equality flags in the order of the active edges."""
    graph = {}
    for i,j,*_ in edges:
        graph.setdefault(i, set()).add(j)
        graph.setdefault(j, set()).add(i)
    remaining = set(graph)
    free = []
    while remaining:
        root = min(remaining)
        queue = [root]
        remaining.remove(root)
        for i in queue:
            for j in sorted(graph[i] & remaining):
                queue.append(j)
                remaining.remove(j)
                free.append(j)
    labels = [0]*9
    result = set()
    for values in assignments(range(3), repeat=len(free)):
        for i,phase in zip(free, values):
            labels[i] = phase
        result.add(tuple(labels[i]==labels[j] for i,j,*_ in edges))
    return tuple(sorted(result))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=31, help="geometric residue characteristic")
    parser.add_argument("--atlas", help="write cone records to this JSONL file")
    parser.add_argument("--generic-certificate", action="store_true",
                        help="find possible exceptional characteristics by integer division")
    args = parser.parse_args()
    if args.prime < 5 or any(args.prime % d == 0 for d in range(2, 1+int(args.prime**0.5))):
        parser.error("--prime must be a prime at least 5")
    stats, pareto, lifts = Counter(), Counter(), Counter()
    contents = set()
    output = open(args.atlas, "w") if args.atlas else None
    if output:
        output.write(json.dumps({"prime": args.prime, "vertex_labels": ["P0","P1","P2","Q0","Q1","Q2"],
                                 "score": ["constant", "successive valuation increments"]})+"\n")
    for chain in flat_chains():
        leaves, levels, coefficients = row(chain)
        stats[len(chain)-2] += 1
        frontier = nondominated({increasing_exponents(e, levels) for e in coefficients})
        pareto[len(frontier)] += 1
        regions = list(chambers(coefficients, levels, args.prime))
        if args.generic_certificate:
            for _, _, initial in minima(coefficients, levels, 0):
                contents.update(integral_contents(initial, levels))
        for _, _, extra in regions:
            lifts["D equal to minimum"] += 1
            lifts["D above minimum"] += extra
        if output:
            record = {"leaves": leaves, "gap_levels": levels, "regions": regions}
            output.write(json.dumps(record, separators=(",",":"))+"\n")
    if output:
        output.close()
    print("relative cone dimensions", dict(sorted(stats.items())))
    print("Pareto frontier sizes", dict(sorted(pareto.items())))
    print("absolute discriminant strata", dict(sorted(lifts.items())))
    if args.generic_certificate:
        print("nontrivial contents of integer remainders and final nonconstant parts",
              sorted(contents))
    print("coefficient values", sorted({c for colours in set(
        tuple(int(i in a) for i in range(6)) for a in combinations(range(6),3))
        for c in quartic(colours).values()}))


if __name__ == "__main__":
    main()
