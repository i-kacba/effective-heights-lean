"""Replay the role orbit counts and arithmetic constants in Programme A III."""

from itertools import permutations, product
from math import comb, factorial


def parity(p):
    return (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))


def parallel_orbits(types, ordered_type):
    rows = [(kind, sign) for kind in types
            for sign in ((-1, 1) if kind == ordered_type else (0,))]
    orbits = set()
    for triple in product(rows, repeat=3):
        if triple[0] == triple[1] == triple[2]:
            continue
        orbits.add(min(
            tuple((triple[i][0], parity(p) * triple[i][1]) for i in p)
            for p in permutations(range(3))
        ))
    return orbits


negative = parallel_orbits("AB", "B")
positive = parallel_orbits("CDEF", "E")
assert len(negative) == 5 and len(positive) == 26
print("remaining role orbits by sign: negative 5, positive 26")
for group in (negative, positive):
    size_by_pattern = {}
    for triple in group:
        key = "".join(sorted(kind for kind, _ in triple))
        size_by_pattern[key] = size_by_pattern.get(key, 0) + 1
    print(", ".join(f"{key}={size_by_pattern[key]}" for key in sorted(size_by_pattern)))

assert 18*9 + 12*54 == 810
assert 810 + 6*36*6 == 2106
assert 810 + 216 + 72 == 1098
assert 2106 % 6 == 0 and 2106//6 == 351
assert comb(9, 5) == 126
for s in (2, 3, 4):
    assert 16*3**s > factorial(s)**2
print("contact, determinant and covolume bounds verified")

intersection = {}
for selected in product(*[[(i, 5), ((i + 1) % 3, 5), (3, 1)] for i in range(3)]):
    indices = sorted(i for i, _ in selected)
    if len(set(indices)) == 3:
        missing = next(iter(set(range(4)) - set(indices)))
        a, b, c = (coefficient for _, coefficient in selected)
        intersection[missing] = intersection.get(missing, 0) + a*b*c
assert intersection == {3: 250, 2: 75, 1: 75, 0: 75}
assert 1 + (intersection[3] + 10*sum(intersection[i] for i in range(3)))//2 == 1251
print("elliptic product compactification: arithmetic genus 1251")
