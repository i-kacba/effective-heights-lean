"""Direct check of the ray, incidence and no-unit support censuses."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import gcd

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "reviews" / "exceptional"))
from part5_pivot_box_check import UNITS, mul, norm, sub
from part5_small_checks import PACKETS, admissible, set_partitions


def determinant(first, second):
    return sub(mul(first[0], second[1]), mul(first[1], second[0]))


def ray_pool(bound):
    # N(a+bω) >= 3 max(a²,b²)/4, so this box contains the full ball.
    scalars = [(a, b) for a, b in product(range(-bound, bound + 1), repeat=2)
               if norm((a, b)) <= bound]
    rays = []
    for row in product(scalars, repeat=2):
        if row != ((0, 0), (0, 0)) and all(any(determinant(row, ray)) for ray in rays):
            rays.append(row)
    return rays


def edge_permutations():
    axis = list(permutations(range(3)))
    for row, col, flip in product(axis, axis, (False, True)):
        yield tuple(3 * col[j] + row[i] if flip else 3 * row[i] + col[j]
                    for i, j in product(range(3), repeat=2))


def colour_board(blocks):
    return tuple(next(c for c, block in enumerate(blocks) if i in block)
                 for i in range(9))


def allowed_without_repeats(colour):
    if len(set(colour)) < 3 or any(len({colour[i] for i in line}) == 1 for line in PACKETS):
        return False
    for row, col in product(PACKETS[:3], PACKETS[3:]):
        if len({colour[i] for i in set(row).symmetric_difference(col)}) == 1:
            return False
    return True


def patterns(pool):
    norms = {(i, j): norm(determinant(pool[i], pool[j]))
             for i, j in combinations(range(len(pool)), 2)}

    @cache
    def assignment_masks(count):
        histogram = Counter()
        for labels in permutations(range(len(pool)), count):
            values = [norms[tuple(sorted((labels[i], labels[j])))]
                      for i, j in combinations(range(count), 2)]
            if 1 not in values and not {3, 4} <= set(values):
                continue
            histogram[sum(1 << i for i, value in enumerate(values) if value == 1)] += 1
        return histogram

    def assignments(count, packet_pairs):
        masks = {pair: 1 << i for i, pair in enumerate(combinations(range(count), 2))}
        required = {sum(masks[pair] for pair in pairs) for pairs in packet_pairs}
        return sum(multiplicity for mask, multiplicity in assignment_masks(count).items()
                   if all(mask & packet != packet for packet in required))

    axes = tuple(edge_permutations())
    covered = set()
    counts, orbits, reduced, reduced_orbits = (Counter() for _ in range(4))
    labelled = after_repeat = 0
    for blocks in set_partitions(9):
        shape = frozenset(frozenset(block) for block in blocks)
        if shape in covered:
            continue
        colour = colour_board(blocks)
        if not allowed_without_repeats(colour):
            continue
        orbit = {frozenset(frozenset(perm[i] for i in block) for block in shape)
                 for perm in axes}
        covered.update(orbit)
        size = len(orbit)
        count = len(blocks)
        counts[count] += size
        orbits[count] += 1
        if count <= len(pool):
            packet_pairs = tuple(sorted(set(
                tuple(combinations(sorted({colour[i] for i in packet}), 2))
                for packet in PACKETS
            )))
            weight = assignments(count, packet_pairs) * size
            labelled += weight
        else:
            weight = 0
        if admissible(colour):
            reduced[count] += size
            reduced_orbits[count] += 1
            after_repeat += weight
    return counts, orbits, reduced, reduced_orbits, labelled, after_repeat


def integer_supports():
    rows = sorted({min((a, b), (-a, -b)) for a, b in product(range(-2, 3), repeat=2)
                   if (a, b) != (0, 0)})
    counts = Counter()
    for mask in range(1 << len(rows)):
        selected = [row for i, row in enumerate(rows) if mask & (1 << i)]
        if len({(a // gcd(a, b), b // gcd(a, b)) for a, b in selected}) < 3:
            continue
        minors = [a * d - b * c for (a, b), (c, d) in combinations(selected, 2)]
        if 1 not in map(abs, minors) and gcd(*minors) == 1:
            counts[len(selected)] += 1
    return counts


def two_slope_boards():
    arms = [set(row).symmetric_difference(col)
            for row, col in product(PACKETS[:3], PACKETS[3:])]
    boards = 0
    for mask in range(512):
        red = {i for i in range(9) if mask & (1 << i)}
        if all(red.intersection(packet) and set(packet) - red for packet in PACKETS):
            assert any(arm <= red or not arm.intersection(red) for arm in arms)
            boards += 1
    return boards


def unit_pivot_orbits(bound):
    scalars = [(a, b) for a, b in product(range(-bound, bound + 1), repeat=2)
               if norm((a, b)) <= bound]
    columns = list(product(scalars, repeat=2))
    unseen = {(left, right) for left, right in product(columns, repeat=2)
              if norm(determinant(left, right)) == 1}
    count = 0
    while unseen:
        left, right = unseen.pop()
        for u, v in product(UNITS, repeat=2):
            first = tuple(mul(u, value) for value in left)
            second = tuple(mul(v, value) for value in right)
            unseen.discard((first, second))
            unseen.discard((second, first))
        count += 1
    return count


if __name__ == "__main__":
    pools = {bound: ray_pool(bound) for bound in (1, 3, 4, 7)}
    assert tuple(map(len, pools.values())) == (8, 20, 44, 128)
    counts, orbits, reduced, reduced_orbits, labelled, after_repeat = patterns(pools[1])
    assert [counts[i] for i in range(3, 10)] == [1169, 5373, 6000, 2511, 456, 36, 1]
    assert [orbits[i] for i in range(3, 10)] == [26, 96, 110, 52, 14, 2, 1]
    assert sum(reduced.values()) == 8202
    assert [reduced_orbits[i] for i in range(3, 10)] == [10, 41, 67, 41, 13, 2, 1]
    assert (labelled, after_repeat) == (6792480, 5859792)
    assert two_slope_boards() == 102
    expected_supports = {3: 30, 4: 71, 5: 72, 6: 38, 7: 10, 8: 1}
    actual_supports = integer_supports()
    print("Integer supports without unit minors:", dict(actual_supports))
    assert actual_supports == expected_supports
    for bound, expected in ((7, 960), (9, 1368), (12, 1848), (121, 192720)):
        scalar_count = sum(3 * a * a + (2 * b - a)**2 <= 4 * bound
                           for a, b in product(range(-bound, bound + 1), repeat=2))
        assert scalar_count**2 - 1 == expected, (bound, scalar_count)
    assert [unit_pivot_orbits(bound) for bound in (7, 9, 12)] == [433, 625, 733]
    print("Projective pools, incidence orbits, labelled norm-one counts and pivot counts agree")
