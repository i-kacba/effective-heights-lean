"""Compare both compiled sign screens with the definition on 70,300 data."""
from itertools import combinations, permutations, product
import subprocess
import sys


PACKETS = tuple(
    tuple(cell for cell in range(9) if cell // 3 == row) for row in range(3)
) + tuple(
    tuple(cell for cell in range(9) if cell % 3 == col) for col in range(3)
)
ADD = tuple(((r + c) % 3, (r - c) % 3) for r, c in product(range(3), repeat=2))


def occupy(cells):
    return sum(1 << i for i in cells)


def definition_ideals():
    """Try every subset, using the product-order and matching definitions."""
    for rows, cols in product(permutations(range(3)), repeat=2):
        rank = [(rows.index(a), cols.index(b)) for a, b in ADD]
        ideals = []
        for mask in range(512):
            picked = {i for i in range(9) if mask & (1 << i)}
            if any(len(picked.intersection(packet)) > 1 for packet in PACKETS):
                continue
            if any(rx <= rank[i][0] and cx <= rank[i][1]
                   for i in picked for j, (rx, cx) in enumerate(rank) if j not in picked):
                continue
            ideals.append(mask)
        yield (rows[0], cols[0]), ideals


def forced_slots():
    yield 0, [-1] * 6, 0, 0
    for kind, k in product((1, 2), range(6)):
        for slot in PACKETS[k]:
            positions = [-1] * 6
            positions[k] = slot
            yield kind, positions, 1 << slot, occupy(j for j in PACKETS[k] if j != slot)


def main(bounded, torsion):
    pairs = list(combinations(range(9), 2))
    equal = [(i, j) for i, j in pairs if any(i in line and j in line for line in PACKETS)]
    opposite = {(i, j): next((k, ADD[i][k]) for k in (0, 1) if ADD[i][k] == ADD[j][k])
                for i, j in pairs if (i, j) not in equal}
    opposite_sets = [()] + [(p,) for p in opposite] + [
        (p, q) for p, q in combinations(opposite, 2) if opposite[p][0] != opposite[q][0]
    ]
    ideals = list(definition_ideals())
    inputs, want_bounded, want_torsion = [], [], []
    for opp in opposite_sets:
        masks = {mask for smallest, candidates in ideals
                 if all(smallest[k] == j for k, j in map(opposite.__getitem__, opp))
                 for mask in candidates if all((mask & occupy(p)).bit_count() == 1 for p in opp)}
        for eq in [()] + [(p,) for p in equal]:
            for kind, pos, on, off in forced_slots():
                possible = [mask for mask in masks if mask & on == on and not mask & off
                            and (kind != 2 or mask.bit_count() == 3)]
                want_bounded.append(any(all((mask & occupy(p)).bit_count() != 1 for p in eq)
                                        for mask in possible))
                want_torsion.append(any(not any(mask & occupy(p) for p in eq) for mask in possible))
                numbers = [kind, *pos, len(opp), *(i for p in opp for i in p),
                           len(eq), *(i for p in eq for i in p)]
                inputs.append(" ".join(map(str, numbers)))
    assert len(inputs) == 70_300
    stdin = "\n".join(inputs) + "\n"
    for program, expected in ((bounded, want_bounded), (torsion, want_torsion)):
        run = subprocess.run([program], input=stdin, text=True, capture_output=True, check=True)
        lines = run.stdout.splitlines()
        assert all(v in ("0", "1") for v in lines), program
        actual = [v == "1" for v in lines]
        assert len(actual) == len(expected), (program, len(actual))
        for i, (found, wanted) in enumerate(zip(actual, expected)):
            assert found == wanted, (program, inputs[i], found, wanted)
        print(f"{program}: {len(actual):,} patterns, {sum(actual):,} accepted, 0 mismatches")


if __name__ == "__main__":
    main(*sys.argv[1:])
