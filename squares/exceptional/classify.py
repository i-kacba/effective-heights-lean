#!/usr/bin/env python3
"""Exact tests on the affine two-axis surface. Requires python-flint."""

from itertools import combinations, product
from math import prod

from flint import fmpz_mpoly_ctx

ring = fmpz_mpoly_ctx.get(("r", "t"))
r, t = ring.gens()
one = ring.constant(1)
zero = ring.constant(0)
indices = (-1, 0, 1)
cells = [[r + i * t + j for j in indices] for i in indices]
rows = [prod(line) for line in cells]
cols = [t * prod(line) for line in zip(*cells)]
radicands = rows + cols
differentials = [(one, i * one) for i in indices] + [(t, -r-j) for j in indices]
row_group = (0, 1, 2)
col_group = (3, 4, 5)
boundary = [t] + [cell for line in cells for cell in line]


def multiply(left, right, square):
    """Multiply in the square-root basis indexed by bit masks."""
    answer = {}
    for a, first in left.items():
        for b, second in right.items():
            term = first * second
            repeated = a & b
            while repeated:
                bit = repeated & -repeated
                term *= square[bit]
                repeated ^= bit
            key = a ^ b
            answer[key] = answer.get(key, zero) + term
    return {key: value for key, value in answer.items() if not value.is_zero()}


def critical_norm(groups, coefficients):
    """Norm of the differential wedge for two disjoint triples with denominators cleared.

    A coefficient (a,b) represents a*i^b, with b in {0,1}.
    The radical variables are the products of the central radical of
    each triple with each of its two other radicals, and i. Use two
    relative signs per triple and Galois conjugation of i.
    """
    left, right = groups
    left_coeffs, right_coeffs = coefficients
    left_squares, right_squares = ([radicands[j] for j in group] for group in groups)
    square = {
        1: left_squares[1] * left_squares[0], 2: left_squares[1] * left_squares[2],
        4: right_squares[1] * right_squares[0], 8: right_squares[1] * right_squares[2],
        16: -one,
    }
    # Multiply the complementary products by the central radicand
    # of each triple to clear the denominator.
    left_masks = [(2, left_squares[1]), (3, one), (1, left_squares[1])]
    right_masks = [(8, right_squares[1]), (12, one), (4, right_squares[1])]
    terms = {}
    for i, j in product(range(3), repeat=2):
        a, pa = left_coeffs[i]
        b, pb = right_coeffs[j]
        left_bit, left_factor = left_masks[i]
        right_bit, right_factor = right_masks[j]
        bit = left_bit | right_bit | (16 if pa ^ pb else 0)
        coefficient = a * b * (-1 if pa and pb else 1)
        x, y = differentials[left[i]]
        u, v = differentials[right[j]]
        term = coefficient * (x*v-y*u) * left_factor * right_factor
        terms[bit] = terms.get(bit, zero) + term
    for bit in (1, 2, 4, 8, 16):
        if any(mask & bit for mask in terms):
            conjugate = {
                mask: -term if mask & bit else term
                for mask, term in terms.items()
            }
            terms = multiply(terms, conjugate, square)
            assert all(not mask & bit for mask in terms)
    assert set(terms) == {0}
    return terms[0]


def tangent_norm(factor, coefficients, group):
    """Test the null tangent for one relation without choosing square roots."""
    dr, dt = factor.derivative(1), -factor.derivative(0)
    numerators = [dr*x+dt*y for x, y in (differentials[j] for j in group)]
    squares = [radicands[j] for j in group]
    square = {1: squares[1]*squares[0], 2: squares[1]*squares[2], 4: -one}
    masks = [(2, squares[1]), (3, one), (1, squares[1])]
    terms = {}
    for (a, phase), numerator, (bit, base) in zip(coefficients, numerators, masks):
        terms[bit | (4 if phase else 0)] = a * numerator * base % factor
    for bit in (1, 2):
        conjugate = {mask: -term if mask & bit else term for mask, term in terms.items()}
        terms = {mask: term % factor for mask, term in multiply(terms, conjugate, square).items()}
    # Conjugating i is a sign flip on a subset of the three marked points
    # for the coefficient lists in this script. The relative-sign norm is real.
    assert all(mask in (0, 4) for mask in terms)
    assert not terms.get(4, zero)
    return terms.get(0, zero)


def classify_critical_factors(name, first, second, groups=(row_group, col_group)):
    norm = critical_norm(groups, (first, second))
    _, factors = norm.factor()
    result = {"boundary": [], "failed_tangent": [], "fiber_curves": []}
    for factor, _ in factors:
        degree = int(factor.total_degree())
        if degree == 1 and any(factor.gcd(line).total_degree() for line in boundary):
            result["boundary"].append(degree)
        elif tangent_norm(factor, first, groups[0]) or tangent_norm(factor, second, groups[1]):
            result["failed_tangent"].append(degree)
        else:
            result["fiber_curves"].append(factor)
    print(name, {key: sorted(ds) for key, ds in result.items() if key != "fiber_curves"},
          "fiber projections:", [str(f) for f in result["fiber_curves"]], flush=True)
    return result


def zero_fiber(relative_row, relative_col):
    """Base equations for two zero relations with unit coefficients.

    Multiplication by i flips the abscissa. A sum of three points with
    distinct abscissae is zero exactly when they lie on a nonvertical
    line. Eliminate its slope and constant using the three symmetric
    coefficients of the cubic intersection.
    """
    def condition(numerators, denominator):
        x, y, z = numerators
        return (x*y + x*z + y*z + denominator**2)**2 - 4*(x+y+z)*x*y*z

    row = condition([s * (r + i*t) for s, i in zip(relative_row, indices)], one)
    col = condition([s * (r + j) for s, j in zip(relative_col, indices)], t)
    return row, col


def unit_patterns():
    """Global unit multiples and separate choices of point signs removed."""
    for a, b in product((0, 1), repeat=2):
        yield (a, 0, b)


def check_zero_fibers():
    for row_phase, col_phase in product(unit_patterns(), repeat=2):
        row, col = zero_fiber(
            tuple((-1)**p for p in row_phase), tuple((-1)**p for p in col_phase)
        )
        common = row.gcd(col)
        curve_factors = [str(p) for p, _ in common.factor()[1]]
        projection = (row / common).resultant(col / common, "r")
        assert not projection.is_zero()
        factors = sorted(int(p.total_degree()) for p, _ in projection.factor()[1])
        print(f"zero {row_phase}/{col_phase}: curves {curve_factors}, residual t-factor degrees {factors}")


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", choices=("zero", "real", "units", "small", "mixed", "mixed-units"), default="zero")
    options = parser.parse_args()
    if options.scope == "zero":
        check_zero_fibers()
    elif options.scope == "real":
        for row, col in [((1,1,1), (1,1,1)), ((1,4,5), (2,3,5))]:
            classify_critical_factors(
                f"critical {row}/{col}", tuple((c, 0) for c in row),
                tuple((c, 0) for c in col)
            )
    elif options.scope == "small":
        triples = [a for a in product((1, 2), repeat=3) if a != (2, 2, 2)]
        for a, b in product(triples, repeat=2):
            classify_critical_factors(
                f"critical {a}/{b}", tuple((c, 0) for c in a),
                tuple((c, 0) for c in b)
            )
    elif options.scope in ("mixed", "mixed-units"):
        for left in combinations(range(6), 3):
            if left[0] != 0 or left == row_group:
                continue
            right = tuple(j for j in range(6) if j not in left)
            patterns = list(unit_patterns()) if options.scope == "mixed-units" else [(0, 0, 0)]
            for first, second in product(patterns, repeat=2):
                classify_critical_factors(
                    f"critical {left}/{right} {first}/{second}",
                    tuple((1, phase) for phase in first),
                    tuple((1, phase) for phase in second),
                    (left, right),
                )
    else:
        for row_phase, col_phase in product(unit_patterns(), repeat=2):
            classify_critical_factors(
                f"critical {row_phase}/{col_phase}",
                tuple((1, phase) for phase in row_phase),
                tuple((1, phase) for phase in col_phase),
            )


if __name__ == "__main__":
    main()

