"""Referee re-implementation of the finite checks of PART3 sections 3-4 (plain Python, exact).

* Admissible signed words by a grid method: every endpoint of {theta : 0 < {k theta} < 1/3}
  lies in (1/(3L))Z with L = lcm|k_j|, so each open component of the complement of the
  endpoints contains a point (2i+1)/(6L); testing those points decides (5) exactly.
* Maximal index three: only (1,2,3); top-two reads are G, 2G for every admissible word with
  absolute indices {1,2,3} or {1,2,4}.
* Width-limited words at N = 5; low-index relation table.
* Classes reachable from a generator of ratio height <= 5 (independent cube-free core).
* Exponents of the count in section 4.

Run:  nice -n 19 python3 -B part3_words.py
"""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd, lcm, log, sqrt, floor


def frac(x):
    return x - (x.numerator // x.denominator)


def admissible_points(word):
    L = lcm(*map(abs, word))
    pts = [Fr(2 * i + 1, 6 * L) for i in range(3 * L)]
    return [t for t in pts if all(0 < frac(k * t) < Fr(1, 3) for k in word)]


def signed_words(N):
    out = {}
    for ab in combinations(range(1, N + 1), 3):
        if gcd(*ab) != 1:
            continue
        for s in product((1, -1), repeat=3):
            w = tuple(a * e for a, e in zip(ab, s))
            if w[0] < 0:          # overall sign: G -> -G
                continue
            pts = admissible_points(w)
            if pts:
                out[w] = pts
    return out


def main():
    words = signed_words(6)
    by_max = {}
    for w in words:
        by_max.setdefault(max(map(abs, w)), []).append(w)
    print('admissible signed words (first index positive) by largest index:',
          {k: len(v) for k, v in sorted(by_max.items())})
    assert by_max[3] == [(1, 2, 3)]
    assert max(words[(1, 2, 3)]) < Fr(1, 9) and min(words[(1, 2, 3)]) > 0
    # every admissible point of (1,2,3) lies in (0,1/9): order theta < 2theta < 3theta
    four = [w for w in words if sorted(map(abs, w)) == [1, 2, 4]]
    assert four == [(1, 2, 4)] and max(words[(1, 2, 4)]) < Fr(1, 12)
    for w in [(1, 2, 3), (1, 2, 4)]:
        for t in words[w]:
            th = [frac(k * t) for k in w]
            assert th[0] < th[1] < th[2]       # G, 2G largest (endpoints decrease with theta)
    print('max index 3: only (1,2,3), theta(G) in (0,1/9); {1,2,4}: only (1,2,4), theta(G) in (0,1/12); top two reads G, 2G')

    # every coprime positive triple is admissible (all-positive word, theta < 1/(3N))
    for ab in combinations(range(1, 13), 3):
        if gcd(*ab) == 1:
            assert all(0 < frac(k * Fr(1, 3 * max(ab) + 1)) < Fr(1, 3) for k in ab)

    # width-limited: no doubled pair and no unit sum relation
    def width_ok(t):
        a, b, c = t
        return c != a + b and all(2 * u != v for u, v in combinations(t, 2))
    low = [t for t in combinations(range(1, 5), 3) if width_ok(t)]
    n5 = [t for t in combinations(range(1, 6), 3) if max(t) == 5 and gcd(*t) == 1 and width_ok(t)]
    assert low == [] and n5 == [(1, 3, 5), (3, 4, 5)]
    print('width-limited: no triple with N <= 4; N = 5 leaves', n5)

    # classes from generator ratio height <= 5
    def core(n):
        c, p = 1, 2
        while n > 1:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            c *= p ** (e % 3)
            p += 1
        return c
    cls = sorted({core(abs(B**3 - A**3)) for B in range(0, 6) for A in range(-5, 6)
                  if (A, B) != (0, 0) and gcd(A, B) == 1 and A != B and max(abs(A), B) <= 5} - {1, 2})
    print('classes with H(G) <= 5:', cls)
    assert cls == [7, 9, 19, 26, 28, 35, 37, 61, 63, 65, 91, 98, 117, 124, 126, 133]
    assert 2 * sqrt(1) * 2.718281828459045 < 6      # H(G) < 2e when N^2 >= log z

    # exponents of section 4
    assert Fr(2, 25) < Fr(1, 8)
    for Z in (10**3, 10**9, 10**30):
        NZ = floor(sqrt((3 * log(Z) + log(3)) / log(4 / 3)))
        print(f'Z=10^{round(log(Z, 10))}: N_Z = {NZ}, Z^(1/8) N_Z = {Z**0.125 * NZ:.3e}, Z^(2/25) N_Z^4 = {Z**0.08 * NZ**4:.3e}')


if __name__ == '__main__':
    main()
