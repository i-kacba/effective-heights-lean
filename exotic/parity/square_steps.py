"""Enumerate the exact 2-adic step residues in the order D,S,S-D,S+D."""

from itertools import product


def mod8_squarefree(step):
    twos = (step & -step).bit_length() - 1
    return ((step >> twos) << (twos % 2)) % 8


def step_residues():
    # k = 4 or 5 represents the parity of the minimum valuation >= 3.
    # Gaps >= 3 have no effect on a smaller term's unit modulo 8,
    # so 3 and 4 represent the odd and even gaps in that range.
    results = set()
    for k, u, v, h in product((4, 5), (1, 3, 5, 7), (1, 3, 5, 7), (1, 2, 3, 4)):
        base = 2**k
        small, large = u, (2**h) * v
        # Unequal valuations of D,S.
        for d, s in ((small, large), (large, small)):
            steps = (d, s, s - d, s + d)
            results.add(tuple(mod8_squarefree(base * step) for step in steps))
        # Equal valuations of D,S. The half-sum and half-difference
        # of their odd parts have unequal valuations, with minimum zero.
        for plus, minus in ((small, large), (large, small)):
            d, s = plus - minus, plus + minus
            steps = (d, s, 2 * minus, 2 * plus)
            results.add(tuple(mod8_squarefree(base * step) for step in steps))
    return results


def root_sign(residue):
    return "+" if residue in (1, 2, 3) else "-"


if __name__ == "__main__":
    from collections import Counter

    tuples = step_residues()
    axes = {residues[:2] for residues in tuples}
    signs = Counter("".join(map(root_sign, residues)) for residues in tuples)
    print(f"{len(axes)} axis pairs; {len(tuples)} four-step tuples")
    for sign, count in sorted(signs.items()):
        print(sign, count)
