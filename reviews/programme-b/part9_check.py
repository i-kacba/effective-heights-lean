"""Referee replay for Programme B, Part IX, section 4: the sharp planar lemma (5).

Pure Python 3 (standard library); independent of part9_sectors.py. Run from the repository root:
    nice -n 19 python3 -B reviews/programme-b/part9_check.py

Claim: in a rank-two lattice with minimum squared length 1, if every label has squared length < 9
(resp. < 6), then every pair determinant in the generated lattice is <= 8 (resp. <= 5), and both
thresholds are attained. After reduction the form is m^2 + 2 t m n + c n^2 with 0 <= t <= 1/2,
c >= 1; replacing c by 1 lowers lengths and keeps determinants. We minimise, over t and over pairs of
integer vectors with |det| >= d, the larger squared length, exactly: for fixed vectors the larger of
two affine functions of t is minimised at an endpoint or at their crossing.
"""
from fractions import Fraction as Fr
from itertools import product, combinations

ok_all = True


def check(name, cond, detail=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


def norm(v, t):
    m, n = v
    return m * m + n * n + 2 * t * m * n


# completing the square with t <= 1/2: m^2 + n^2 + 2tmn >= (3/4) max(m,n)^2, so norms < 12 need |m|,|n| <= 3;
# use a box of 4 for safety
BOX = [v for v in product(range(-4, 5), repeat=2) if v != (0, 0)]


def best(d):
    record = None
    for v, w in combinations(BOX, 2):
        if abs(v[0] * w[1] - v[1] * w[0]) < d:
            continue
        ts = {Fr(0), Fr(1, 2)}
        # crossing of the two affine functions a + b t
        a1, b1 = v[0] ** 2 + v[1] ** 2, 2 * v[0] * v[1]
        a2, b2 = w[0] ** 2 + w[1] ** 2, 2 * w[0] * w[1]
        if b1 != b2:
            t = Fr(a2 - a1, b1 - b2)
            if 0 <= t <= Fr(1, 2):
                ts.add(t)
        for t in ts:
            val = max(norm(v, t), norm(w, t))
            if record is None or val < record[0]:
                record = (val, t, v, w)
    return record


b9, b6 = best(9), best(6)
check("pairs with |det| >= 9 need a squared length >= 9 (min of the max is exactly 9)", b9[0] == 9, str(b9))
check("pairs with |det| >= 6 need a squared length >= 6 (min of the max is exactly 6)", b6[0] == 6, str(b6))
check("sharp examples: t = 0, (3,0), (0,3): lengths 9, det 9;  t = 1/4, (1,2), (2,-2): lengths 6, det 6",
      norm((3, 0), 0) == norm((0, 3), 0) == 9 and norm((1, 2), Fr(1, 4)) == norm((2, -2), Fr(1, 4)) == 6
      and abs(1 * (-2) - 2 * 2) == 6)
# the box suffices: outside |m|,|n| <= 3 every norm is >= 3*16/4 = 12 > 9
check("every vector outside |m|,|n| <= 3 has squared length >= 12 for 0 <= t <= 1/2",
      all(min(norm(v, Fr(0)), norm(v, Fr(1, 2))) >= 12 for v in BOX if max(map(abs, v)) == 4))
print("ALL PASS" if ok_all else "SOME CHECK FAILED")
