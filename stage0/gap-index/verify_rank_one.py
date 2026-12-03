"""Exact signed index, chord and small core checks for positive rank-one gaps."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm


def positive_intervals(word):
    boundaries = {Q(0), Q(1)}
    for index in word:
        for k in range(-abs(index), abs(index) + 1):
            for level in (Q(k), Q(k) + Q(1, 3)):
                endpoint = level / index
                if 0 < endpoint < 1:
                    boundaries.add(endpoint)
    sorted_boundaries = sorted(boundaries)
    return [(lo, hi) for lo, hi in zip(sorted_boundaries, sorted_boundaries[1:])
            if all(0 < (index * (lo + hi) / 2) % 1 < Q(1, 3) for index in word)]


def add(left, right):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u:
        if y == -v:
            return None
        slope = 3*x*x/(2*y)
    else:
        slope = (v-y)/(u-x)
    result_x = slope*slope-x-u
    return result_x, slope*(x-result_x)-y


def gap_coordinates(point, gap):
    x, y = point
    assert y*y == x**3 - 432*gap**2
    return (y-36*gap)/(6*x), (y+36*gap)/(6*x)


def cubefree(n):
    prime = 2
    while prime**3 <= n:
        while n % prime**3 == 0:
            n //= prime**3
        prime += 1
    return n


def main():
    patterns = {}
    for absolute in combinations(range(1, 6), 3):
        for signs in product((1, -1), repeat=2):
            word = (absolute[0], absolute[1]*signs[0], absolute[2]*signs[1])
            intervals = positive_intervals(word)
            if intervals:
                patterns[word] = intervals
    assert {w: i for w, i in patterns.items() if max(map(abs, w)) == 3} == {
        (1, 2, 3): [(Q(0), Q(1, 9))]}
    print('signed words through index four:',
          {w: i for w, i in patterns.items() if max(map(abs, w)) <= 4})

    width_compatible = {(a, b, c) for a, b, c in combinations(range(1, 6), 3)
                        if c != a+b and all(2*u != v for u, v in combinations((a, b, c), 2))}
    assert width_compatible == {(1, 3, 5), (3, 4, 5)}

    generator = (Q(84), Q(756))
    point = None
    reads = []
    for index in range(1, 6):
        point = add(point, generator)
        if index % 2:
            signed_point = (point[0], -point[1]) if index == 3 else point
            reads.append(gap_coordinates(signed_point, 7))
    assert reads == [(Q(1), Q(2)), (Q(17, 38), Q(73, 38)),
                     (Q(65882, 40049), Q(90271, 40049))]
    assert all(0 < a < b and b**3-a**3 == 7 for a, b in reads)
    assert len({c for pair in reads for c in pair}) == 6
    assert max(a**3 for a, _ in reads) - min(a**3 for a, _ in reads) < 7
    denominators = [lcm(a.denominator, b.denominator) for a, b in reads]
    print('class 7, indices (1,-3,5):', reads, 'denominators:', denominators)
    assert denominators == [1, 38, 40049]

    assert 6**9 * 3 < 2**27
    cores = sorted({cubefree(abs(b**3-a**3)) for b in range(1, 6) for a in range(-5, 6)
                    if gcd(a, b) == 1 and a != b} - {1, 2})
    assert cores == [7, 9, 19, 26, 28, 35, 37, 61, 63, 65, 91, 98, 117, 124, 126, 133]
    print('classes from generator ratio height at most five:', cores)


if __name__ == '__main__':
    main()
