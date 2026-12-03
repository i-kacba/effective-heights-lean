"""Finite checks for the parallel-cross obstruction and low-degree floor."""

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product


def choices(board):
    return [board[3*i:3*i+3] for i in range(3)] + [board[i::3] for i in range(3)]


minority_crosses = Counter()
for board in product(range(2), repeat=9):
    groups = choices(board)
    if any(len(set(group)) != 2 for group in groups):
        continue
    count = sum(groups[i].count(board[3*i+j]) == groups[3+j].count(board[3*i+j]) == 1
                for i, j in product(range(3), repeat=2))
    minority_crosses[count] += 1
assert minority_crosses == {1: 90, 3: 12}

arrows = [tuple(int(i == source)-int(i == sink) for i in range(3))
          for source, sink in permutations(range(3), 2)]
sums = defaultdict(list)
for left, right in combinations_with_replacement(arrows, 2):
    sums[tuple(a+b for a, b in zip(left, right))].append((left, right))
assert set(key for key, pairs in sums.items() if len(pairs) > 1) == {(0, 0, 0)}
assert len(sums[(0, 0, 0)]) == 3

zero = (0, 0)
one = (1, 0)


def norm(z):
    a, b = z
    return a*a-a*b+b*b


def multiply(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c-b*d


def subtract(z, w):
    return z[0]-w[0], z[1]-w[1]


def twice_real_conjugate_product(z, w):
    a, b = z
    c, d = w
    return 2*a*c+2*b*d-a*d-b*c


def determinant(first, second):
    return subtract(multiply(first[0], second[1]), multiply(first[1], second[0]))


values = [(a, b) for a, b in product(range(-4, 5), repeat=2) if norm((a, b)) <= 4]
units = [z for z in values if norm(z) == 1]
axes = [(one, zero), (zero, one)]
short = axes + [(one, one)]
unit_forms = {tuple(multiply(z, coefficient) for coefficient in direction)
              for z, direction in product(units, short)}
by_degree = defaultdict(set)
for x, y in product(values, repeat=2):
    degree = 2*norm(x)+2*norm(y)-twice_real_conjugate_product(x, y)
    if 1 <= degree <= 5:
        by_degree[degree].add((x, y))
assert by_degree[2] == unit_forms
assert by_degree[4] == set()
assert {norm(determinant(a, b)) for a, b in combinations(short, 2)} == {1}
assert {norm(determinant(a, b)) for a, b in product(short, by_degree[3])} == {1}

# An exceptional entry has degree >2. The A2 form has no degree 4.
# When the degree budget is 23, a board without a full perpendicular
# degree-two pair always has a packet containing exactly one degree 3.
for weights in product((0, 1, 3, 4, 5), repeat=9):
    if sum(weights) > 5:
        continue
    groups = choices(weights)
    if any(not any(row) for row in groups[:3]) and any(not any(col) for col in groups[3:]):
        continue
    assert any(group.count(0) == 2 and group.count(1) == 1 for group in groups)

print('two-colour minority crosses:', dict(sorted(minority_crosses.items())))
print('pair sums of directed edges are unique off zero')
print('degree-two classes, degree-three determinants and budget 23 verified')
