"""Exact replay of the four odd-prime sign classes in PART2, section 4."""
from fractions import Fraction
from itertools import product
from math import isqrt, prod

PHASES = ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1))
EDGES = ((0, 1), (0, 2), (1, 2))


def recover(atoms, edges):
    """The three inputs are exp(-2Z_ij). Return the four unitary factors."""
    total = prod(atoms)
    parts = []
    for phase in PHASES:
        fourth = total * prod(Fraction(z) ** (phase[i] * phase[j])
                              for (i, j), z in zip(EDGES, edges))
        if fourth.denominator != 1:
            return None
        root = isqrt(isqrt(fourth.numerator))
        if root**4 != fourth or root == 0:
            return None
        parts.append(root)
    if prod(parts) != total or any(sum(n % atom == 0 for n in parts) != 1
                                    for atom in atoms):
        return None
    return tuple(parts)


def direct(atoms):
    """Assign the three individual point signs at each prime, fixing sign 0."""
    rows = {}
    for signs in product(list(product((1, -1), repeat=2)), repeat=len(atoms)):
        edges = [Fraction(1), Fraction(1), Fraction(1)]
        parts = [1] * 4
        for atom, (b, c) in zip(atoms, signs):
            edges[0] *= atom if b == 1 else Fraction(1, atom)
            edges[1] *= atom if c == 1 else Fraction(1, atom)
            edges[2] *= atom if b == c else Fraction(1, atom)
            parts[(b == -1) * 2 + (c == -1)] *= atom
        rows[tuple(edges)] = tuple(parts)
    return rows


if __name__ == "__main__":
    atoms = (9, 5, 343, 121)
    rows = direct(atoms)
    assert len(rows) == 4**len(atoms)
    for edges, parts in rows.items():
        assert recover(atoms, edges) == parts
    # Splitting 3^2 as 3 and 3 satisfies the real tetrahedron and all four
    # integrality checks. A rational prime still has only one orientation.
    split = (Fraction(9), Fraction(1), Fraction(1))
    assert split not in direct((9,)) and recover((9,), split) is None
    # Also probe edge triples outside the real tetrahedron or the log lattice.
    small = direct((9, 5))
    values = (Fraction(1, 45), Fraction(1, 5), Fraction(1), Fraction(5, 9),
              Fraction(9, 5), Fraction(5), Fraction(45))
    for edges in product(values, repeat=3):
        assert recover((9, 5), edges) == small.get(edges)
    print("256 whole-prime certificates and 343 independent membership checks passed.")
