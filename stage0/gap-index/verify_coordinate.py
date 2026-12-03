"""Exhaust the colour partitions of a line with five or six frozen gap reads."""

from collections import Counter
from itertools import combinations


ROWS = tuple(tuple(3 * i + j for j in range(3)) for i in range(3))
COLUMNS = tuple(tuple(3 * i + j for i in range(3)) for j in range(3))
LINES = ROWS + COLUMNS
ARMS = tuple(tuple(sorted((set(ROWS[i // 3]) | set(COLUMNS[i % 3])) - {i}))
             for i in range(9))
RECTANGLES = tuple((3*i+j, 3*i+k, 3*l+j, 3*l+k)
                   for i, l in combinations(range(3), 2) for j, k in combinations(range(3), 2))


def partitions(size):
    if not size:
        yield ()
    else:
        for prefix in partitions(size - 1):
            for colour in range(max(prefix, default=-1) + 2):
                yield prefix + (colour,)


def main():
    survivors = Counter()
    total = 0
    for colour in partitions(9):
        total += 1
        freezes = [sum(colour[i] == colour[j] for i, j in combinations(line, 2)) for line in LINES]
        fixed_gaps = sum(freezes)
        if max(freezes) > 1 or fixed_gaps < 5:
            continue
        survivors['line patterns'] += 1
        signatures = Counter(tuple(sorted(colour[j] for j in arms)) for arms in ARMS)
        candidates = [s for s, count in signatures.items() if count + fixed_gaps >= 10]
        if not candidates:
            continue
        survivors['enough equal arm signatures'] += 1
        if any(len({colour[i] for i in rectangle}) == 2 and
               (colour[rectangle[0]] != colour[rectangle[3]] or
                colour[rectangle[1]] != colour[rectangle[2]]) for rectangle in RECTANGLES):
            continue
        survivors['rectangle identities'] += 1
    assert total == 21147
    assert survivors['enough equal arm signatures'] == 204
    assert survivors['rectangle identities'] == 0
    print(total, dict(survivors), 'no survivors')


if __name__ == '__main__':
    main()
