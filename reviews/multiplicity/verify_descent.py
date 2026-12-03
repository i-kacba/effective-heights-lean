"""Recompute the saturation code and the ordered-cover isotropic contributions."""

from itertools import permutations, product

CELLS = tuple(product(range(3), repeat=2))


def check_saturation():
    # The two marginals of a word are its two character blocks, with opposite signs.
    # Their class vanishes exactly when both marginals are the same constant vector.
    kernel = set()
    for word in product(range(3), repeat=9):
        marginals = tuple(sum(word[i] for i, cell in enumerate(CELLS)
                              if cell[axis] == index) % 3
                          for axis, index in product(range(2), range(3)))
        if len(set(marginals)) == 1:
            kernel.add(word)
    transversals = tuple(permutations(range(3)))
    lifts = {tuple(sum(a for a, transversal in zip(coeffs, transversals)
                        if transversal[i] == j) % 3 for i, j in CELLS)
             for coeffs in product(range(3), repeat=6)}
    assert lifts == kernel and len(kernel) == 3**5
    print("Saturation code cardinality:", len(kernel))


def pair_count(one_steps, two_steps, remaining):
    """Coefficient of z^remaining in (1+z)^one_steps (1+z+z^2)^two_steps."""
    if remaining < 0:
        return 0
    values = [1] + [0] * remaining
    for degree in [1] * one_steps + [2] * two_steps:
        values = [sum(values[max(0, i - degree):i + 1]) for i in range(remaining + 1)]
    return values[remaining]


def positive_contribution(left, right):
    # Use v = n^+ - n^- and u = n^+ + n^-. Only sum(u)=12 can contribute.
    deltas = tuple((left[i] + right[j]) % 3 for i, j in CELLS)
    differences = [[v for v in range(-2, 3) if v % 3 == delta] for delta in deltas]
    count = 0
    for values in product(*differences):
        total = sum(values)
        if total % 6:
            continue
        marginals = [sum(values[i] for i, cell in enumerate(CELLS) if cell[axis] == index)
                     for axis, index in product(range(2), range(3))]
        twice_square = 12**2 - total**2 + 2 * sum(a**2 for a in marginals)
        twice_square -= 6 * sum(a**2 for a in values)
        if twice_square:
            continue
        mass = sum(abs(a) for a in values)
        if (12 - mass) % 2:
            continue
        count += pair_count(sum(abs(a) == 1 for a in values), values.count(0), (12 - mass) // 2)
    return count


def check_ordered():
    totals = [0, 0, 0]  # ordered line, other ordered, outside ordered
    for a, b, d, e in product(range(3), repeat=4):
        # Represent the character modulo the product relation by setting w_2=0.
        left = (a, b, (-a - b - d - e) % 3)
        right = (d, e, 0)
        line = len(set(left)) == len(set(right)) == 3
        ordered = sum(left) % 3 == 0
        contribution = positive_contribution(left, right)
        assert contribution == int(line)
        totals[0 if line else 1 if ordered else 2] += 1
    assert totals == [12, 15, 54]
    print("Ordered characters (line, other ordered, outside ordered):", totals)


if __name__ == "__main__":
    check_saturation()
    check_ordered()
