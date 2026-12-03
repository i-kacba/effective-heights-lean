"""Referee check (PART2 section 1): the size consequences and the six-square example, recomputed.

Inputs: the referee's own rank lists (part2_ranks.out: first rank 2 is 34, first rank 3 is
1254, rank-two and rank-three lists through 5000), Theorem section 1 (primitive board:
24 | D, S; m = e^2 > D + S; four distinct offsets D, S, D+S, |D-S|, each 2XY with
X^2 + Y^2 = e^2, X > Y > 0; all roots prime to 6).
"""

import re
from math import isqrt


def squarefree(n):
    return all(n % (d * d) for d in range(2, isqrt(n) + 1))


def least_step(n):
    """Least multiple n k^2 of the squarefree class n divisible by 24 (search, not a formula)."""
    k = 1
    while (n * k * k) % 24:
        k += 1
    return n * k * k


def representations(e):
    return [(x, y) for y in range(1, e) for x in range(y + 1, e) if x * x + y * y == e * e]


text = open("part2_ranks.out").read()
rank2 = list(map(int, re.search(r"rank-two list: List\(\[(.*?)\]\)", text).group(1).split(", ")))
rank3 = list(map(int, re.search(r"rank-three list: List\(\[(.*?)\]\)", text).group(1).split(", ")))
first2 = int(re.search(r"first rank 2: (\d+)", text).group(1))
first3 = int(re.search(r"first rank 3: (\d+)", text).group(1))
assert (first2, first3) == (34, 1254)

# formula of the report agrees with the direct search for k
for n in range(1, 5001):
    if squarefree(n):
        k = (4 if n % 2 else 2) * (3 if n % 3 else 1)
        assert least_step(n) == n * k * k

# least step over classes of rank >= 2 (through 5000; above 5000 every step is >= 4n > 20000)
cands = [(least_step(n), n) for n in rank2 + rank3]
s2 = min(cands)
s3 = min((least_step(n), n) for n in rank3)
print("least step of a class of rank >= 2:", s2, "; of rank >= 3:", s3)
assert s2 == (552, 138) and s3 == (5016, 1254)
total = s2[0] + s3[0]
e_min = isqrt(total) + 1
print("D + S >=", total, "so e >=", e_min)
assert total == 5568 and e_min == 75

# least centre root >= 75 with at least four representations, prime to 6
e = e_min
while not (e % 2 and e % 3 and len(representations(e)) >= 4):
    e += 1
print("least admissible centre root:", e, "representations", representations(e))
assert e == 85
big = e * e + total
root = isqrt(big - 1) + 1
print("largest entry >=", big, "so largest root >=", root)
assert big == 12793 and root == 114
# Note: at e = 85 the four offsets 2XY are 2184, 5544, 6000, 6936; no two of them sum to a third,
# so e = 85 itself carries no board.  The bound e >= 85 is only a necessary condition.
offs = sorted(2 * x * y for x, y in representations(85))
print("offsets at e = 85:", offs, "; a pair summing to a third:",
      any(a + b in offs for a in offs for b in offs if a < b))

# the six-square example of section 4
A = [[7 ** 2, 425 ** 2, 601 ** 2], [357 ** 2, 555 ** 2, 699 ** 2], [254849, 435425, 616001]]
rows_diff = {A[i][j + 1] - A[i][j] for i in range(3) for j in range(2)}
cols_diff = {A[i + 1][j] - A[i][j] for i in range(2) for j in range(3)}
cells = [v for r in A for v in r]
squares = sum(isqrt(v) ** 2 == v for v in cells)
print("six-square example: row step", rows_diff, "column step", cols_diff, "squares", squares,
      "distinct", len(set(cells)) == 9, "positive", min(cells) > 0)
assert rows_diff == {180576} and cols_diff == {127400} and squares == 6
# its two steps have classes 1254 (rank three) and ...:
def sqf(m):
    for d in range(isqrt(m), 0, -1):
        if m % (d * d) == 0:
            return m // (d * d)
print("step classes of the example:", sqf(180576), sqf(127400))
