#!/usr/bin/env python3
"""Replay the arrangement-pencil counts. Coordinates are (m, S, D)."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


def primitive(v):
    divisor = gcd(*v)
    if next(x for x in v if x) < 0:
        divisor = -divisor
    return tuple(x // divisor for x in v)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def arrangement():
    lines = {(1, i, j) for i, j in product(range(-1, 2), repeat=2)}
    points = {primitive(cross(a, b)) for a, b in combinations(lines, 2)}
    return lines, points


def pencils(lines, points, sample):
    counts = Counter()
    witnesses = {}
    per_base = {}
    for base in combinations(sorted(points), 4):
        if sample and any(p[2] == 0 for p in base):
            continue
        if any(dot(cross(a, b), c) == 0 for a, b, c in combinations(base, 3)):
            continue
        a, b, c, d = base
        pairs = ((a, b, c, d), (a, c, b, d), (a, d, b, c))
        complete = []
        for p, q, r, s in pairs:
            left = primitive(cross(p, q))
            right = primitive(cross(r, s))
            if left in lines and right in lines:
                complete.append(tuple(sorted((left, right))))
        k = len(complete)
        counts[k] += 1
        per_base[base] = k
        if k == 1:
            witnesses[base] = complete[0]
    return counts, witnesses, per_base


def direct_pencils(sample):
    # Construct crossings by solving in D=1, and independently on D=0.
    # A degenerate fibre supported on cell lines is a product of two cell
    # forms that vanishes at the four bases.
    grid = tuple(product(range(-1, 2), repeat=2))
    line_values = tuple(
        (lambda p, i=i, j=j: p[0] + i * p[1] + j * p[2])
        for i, j in grid
    )
    finite = set()
    for (i, j), (k, l) in combinations(grid, 2):
        if i != k:
            s = Fraction(l - j, i - k)
            finite.add((-i * s - j, s, 1))
    infinity = {(-i, 1, 0) for i in range(-1, 2)}
    points = finite if sample else finite | infinity
    products = tuple(combinations(line_values, 2))
    result = {}
    for base in combinations(points, 4):
        # In these affine charts three points are collinear exactly when
        # the two directional vectors in a chart containing them agree
        # up to scalar. For triples meeting infinity use the homogeneous
        # determinant, written in coordinates independently of cross().
        collinear = False
        for (u, v, w), (a, b, c), (p, q, r) in combinations(base, 3):
            if u*b*r + v*c*p + w*a*q == u*c*q + v*a*r + w*b*p:
                collinear = True
                break
        if collinear:
            continue
        complete = sum(all(f(p) * g(p) == 0 for p in base) for f, g in products)
        result[base] = complete
    return result


def fibre_labels(lines, points, base, vertical, labels):
    """Return labels, orders and intersections before taking the cover."""
    crossings = {
        p: [line for line in lines if dot(line, p) == 0] for p in points
    }
    values = {("L", line): labels[line] for line in lines}
    orders = {("L", line): int(line in vertical) for line in lines}
    edges = []
    for p, incident in crossings.items():
        name = "E", p
        label = 0
        for line in incident:
            label ^= labels[line]
        values[name] = label
        orders[name] = 0 if p in base else sum(line in vertical for line in incident)
        for line in incident:
            strict = "L", line
            if label and label == labels[line]:
                extra = "F", (p, line)
                values[extra] = 0
                orders[extra] = orders[name] + orders[strict]
                edges.extend(((name, extra), (extra, strict)))
            else:
                edges.append((name, strict))
    return values, orders, edges


def fibre_multiplicities(lines, points, base, vertical, labels):
    values, orders, edges = fibre_labels(lines, points, base, vertical, labels)
    neighbours = {name: [label] for name, label in values.items()}
    for u, v in edges:
        neighbours[u].append(values[v])
        neighbours[v].append(values[u])

    def span_size(generators):
        span = {0}
        for g in generators:
            span |= {x ^ g for x in span}
        return len(span)

    degree = span_size(labels.values())
    multiplicities = Counter()
    for name, order in orders.items():
        if order:
            e = 2 if values[name] else 1
            multiplicities[order * e] += degree // span_size(neighbours[name])
    return multiplicities


def row_pole_orbits(ell, moving):
    """Finite translation and negation orbits at a fixed half-point."""
    sheet_count = ell * ell if any(moving) else 1
    sheets = set(product(range(ell), repeat=2)) if any(moving) else {(0, 0)}
    negations = {frozenset(((u, v), (-u % ell, -v % ell))) for u, v in sheets}
    fixed_quartics = 16 * sum(len(orbit) == 1 for orbit in negations)
    paired_quartics = 16 * sum(len(orbit) == 2 for orbit in negations)

    pair_components = 0
    for coefficient in moving:
        # The two unramified loops of the varying elliptic factor generate
        # these two translations on the division labels.
        orbits = set()
        for u, v in sheets:
            orbit = frozenset(
                ((u + 2 * a * coefficient) % ell, (v + 2 * b * coefficient) % ell)
                for a, b in sheets
            )
            orbits.add(orbit)
        quotients = {
            orbit | frozenset((-u % ell, -v % ell) for u, v in orbit)
            for orbit in orbits
        }
        pair_components += 4 * 2 * len(quotients)  # Four poles, two branches each.
    assert fixed_quartics == 16
    assert paired_quartics + pair_components == {
        0: 16,
        1: 12 * sheet_count + 4,
        2: 8 * sheet_count + 8,
    }[sum(value != 0 for value in moving)]


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", action="store_true", help="use finite base points only")
    args = parser.parse_args()
    lines, points = arrangement()
    incidence = Counter(sum(dot(line, p) == 0 for line in lines) for p in points)
    assert incidence == {2: 12, 3: 8}
    counts, witnesses, per_base = pencils(lines, points, args.sample)

    def chart_key(base):
        # Normalize the output coordinates of both independent enumerations.
        return frozenset(tuple(Fraction(x) / next(y for y in reversed(p) if y)
                               for x in p) for p in base)

    direct = direct_pencils(args.sample)
    assert {chart_key(base): k for base, k in per_base.items()} == {
        chart_key(base): k for base, k in direct.items()
    }
    assert sum(counts.values()) > 0
    print("Crossing-point counts by number of incident lines:", sorted(incidence.items()))
    print("Conic pencils by number of products of two cell lines:", sorted(counts.items()))
    if witnesses:
        base, double_fibre = min(witnesses.items())
        print("Example base:", base)
        print("Double fibre:", double_fibre)
        lines = sorted(lines)
        full = dict(zip(lines, [1 << i for i in range(8)] + [255]))
        quotient = dict(zip(lines, [0, 0, 0, 2, 1, 2, 2, 2, 1]))
        full_mults = fibre_multiplicities(lines, points, base, double_fibre, full)
        quotient_mults = fibre_multiplicities(lines, points, base, double_fibre, quotient)
        # Counts can also be found by the explicit line and exceptional
        # lists in the report, including both new unbranched blowups.
        assert full_mults == {2: 212, 4: 32}
        assert quotient_mults == {2: 12, 3: 2, 4: 1}
        print("Full root fibre (multiplicity, component count):", sorted(full_mults.items()))
        print("Sign quotient fibre (multiplicity, component count):",
              sorted(quotient_mults.items()))
    for ell in (3, 5, 7):
        for support in ((0, 0), (1, 0), (1, 2)):
            row_pole_orbits(ell, support)
    print("Fixed row-pole orbit formulas checked at 3, 5 and 7.")


if __name__ == "__main__":
    main()
