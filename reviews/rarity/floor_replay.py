"""Independent replay of the uniform floor hhat > 0.074 (VY normalization).

Input (prior, refereed in the earlier attack and re-checked in reviews/sameaxis):
    hhat(P) >= h(t(P))/6 - 0.5216,   t = x^3/k,  any rational point on y^2 = x^3 + k.
If hhat(P) <= 0.074 then h(t) <= 6(0.074 + 0.5216) < log 36, so t = n/d with
|n|, d <= 35. For each such t that is not torsion, hhat(P) = hhat(2^j P)/4^j and
t(2P) = t(t-8)^3 / (64 (t+1)^3) (derived here from x(2P) = x(x^3-8k)/(4(x^3+k))).
We iterate j = 6 times by default (the report used 5; j = 8 gives 0.075038 in about 6 minutes) and print the weakest certified bound.
Torsion values: t = 0 (x = 0, order 3), t = -1 (y = 0, order 2),
t = 8 (2P has t = 0, order 6), t = -4 (t fixed by doubling, so 2P = [unit]P).
Run: nice -n 19 python3 -B floor_replay.py
"""

from fractions import Fraction as Q
from math import gcd, log

LOG2_LOWER = Q(6931, 10000)  # log 2 = 0.693147... > 0.6931
C_LOW = Q(5216, 10000)


def double_t(t):
    return t * (t - 8) ** 3 / (64 * (t + 1) ** 3)


def main(j=6):
    assert log(36) > 6 * (0.074 + 0.5216)
    # sanity: the doubling formula for t on an actual curve point
    k = 108
    x, y = Q(6), Q(18)
    lam = 3 * x * x / (2 * y)
    x2 = lam * lam - 2 * x
    assert x2 ** 3 / k == double_t(x ** 3 / k)
    for t0 in (Q(0), Q(-1), Q(8), Q(-4)):
        orbit, t = [t0], t0
        for _ in range(4):
            if t == -1:
                break  # 2-torsion: doubling gives O
            t = double_t(t)
            orbit.append(t)
        assert len(set(orbit)) <= 3, (t0, orbit)
    weakest = None
    n_cases = 0
    for d in range(1, 36):
        for n in range(-35, 36):
            if gcd(n, d) != 1 or (d == 1 and n in (0, -1, 8, -4)):
                continue
            t = Q(n, d)
            for _ in range(j):
                t = double_t(t)
            bits = max(abs(t.numerator), abs(t.denominator)).bit_length()
            lower = ((bits - 1) * LOG2_LOWER / 6 - C_LOW) / 4 ** j
            n_cases += 1
            if weakest is None or lower < weakest[0]:
                weakest = (lower, n, d)
    assert weakest[0] > Q(74, 1000)
    print(f"{n_cases} nontorsion t values; weakest certified floor {float(weakest[0]):.6f} at t = {weakest[1]}/{weakest[2]} after {j} doublings")


if __name__ == "__main__":
    main()
