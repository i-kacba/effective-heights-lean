#!/usr/bin/env python3
"""Tests of the two scalar deductions of PROOF-REWRITTEN.md on synthetic data.

Part 1 (exact, Fraction): any symmetric 3x3 data with
   0 < h_i < H,  sum h_i > 2L,  |G_ij| < 7L/12      (L = 1, H = 1 + t/2, 0 < t < 1/6)
has top-pair determinant h_a h_b - G_ab^2 > 5/48 (Theorem A, Step 3).  Random and
adversarial samples; the infimum 5/48 is approached (so Step 3 is sharp for this
relaxed envelope, whose pairing cap 7/12 is the one left after Step 1).

Part 2 (exact, Fraction): any symmetric 3x3 data with
   23/100 < d_i < 13/12,  sum d_i > 2 + 23/100,  |G_ij| < 139/500
has G - I/200 positive definite (Theorem C, Step 3); checked by exact leading minors.

Part 3 (floating point, diagnostic only, NOT a proof step): an estimate of the true
infimum of lambda_min over the Part-2 envelope, to show how much the reciprocal test
loses.

Run:  python3 envelope.py      (about a minute)
"""
from fractions import Fraction as Fr
import random
import math
import sys

random.seed(20261203)
NFAIL = 0


def check(tag, cond, info=""):
    global NFAIL
    if not cond:
        NFAIL += 1
    print(("PASS " if cond else "FAIL ") + tag + (("   [" + info + "]") if info else ""))


def rfrac(lo, hi, den=10 ** 6):
    """random rational strictly inside (lo, hi)"""
    while True:
        x = Fr(random.randint(0, den), den)
        y = lo + (hi - lo) * x
        if lo < y < hi:
            return y


# ------------------------------------------------------------------ Part 1
print("== Part 1: Theorem A deduction ==")
cap = Fr(7, 12)
worst = None
n1 = 0
ok = True
for trial in range(40000):
    t = rfrac(Fr(0), Fr(1, 6))
    H = 1 + t / 2
    mode = trial % 4
    if mode == 0:   # uniform in the box, rejected unless trace > 2
        h = [rfrac(Fr(0), H) for _ in range(3)]
    elif mode == 1:  # near the extremal point (2/3, 2/3, 2/3)
        h = [Fr(2, 3) + rfrac(Fr(0), Fr(1, 10 ** random.randint(1, 5))) for _ in range(3)]
    elif mode == 2:  # one large, two small
        a = rfrac(Fr(1), H)
        h = [a] + [rfrac((2 - a) / 2 - Fr(1, 100), (2 - a) / 2 + Fr(1, 100)) for _ in range(2)]
    else:           # near A = 4/3 end (only reachable when H close to 4/3, not here) and ties
        a = rfrac(Fr(2, 3), H)
        h = [a, a, rfrac(Fr(0), H)]
    if not (sum(h) > 2 and all(0 < x < H for x in h)):
        continue
    g = [rfrac(-cap, cap) for _ in range(3)]
    if trial % 3 == 0:
        g = [cap - Fr(1, 10 ** 7)] * 3
    order = sorted(range(3), key=lambda i: -h[i])
    a_, b_ = order[0], order[1]
    k = 3 - a_ - b_     # index of the off-diagonal between a_ and b_ (pairs (1,2)->0,(0,2)->1,(0,1)->2)
    det = h[a_] * h[b_] - g[k] ** 2
    n1 += 1
    if det <= Fr(5, 48):
        ok = False
    if worst is None or det < worst:
        worst = det
check("top-pair determinant > 5/48 on %d admissible samples" % n1, ok, "smallest %.9f, 5/48 = %.9f" % (float(worst), 5 / 48))
# explicit approach to the infimum
seq = []
for k in range(1, 8):
    d = Fr(1, 10 ** k)
    h = [Fr(2, 3) + d] * 3
    det = h[0] * h[1] - (cap - d) ** 2
    seq.append(float(det - Fr(5, 48)))
check("the envelope infimum 5/48 is approached (h_i -> 2/3, |G| -> 7/12)", all(x > 0 for x in seq) and seq[-1] < 1e-6,
      "excess: " + ", ".join("%.1e" % x for x in seq))

# ------------------------------------------------------------------ Part 2
print("== Part 2: Theorem C deduction ==")
lo, hi, tr, b = Fr(23, 100), Fr(13, 12), Fr(223, 100), Fr(139, 500)


def minors_pd(d, g, shift):
    a11, a22, a33 = d[0] - shift, d[1] - shift, d[2] - shift
    a12, a13, a23 = g[2], g[1], g[0]
    m1 = a11
    m2 = a11 * a22 - a12 * a12
    m3 = a11 * (a22 * a33 - a23 * a23) - a12 * (a12 * a33 - a23 * a13) + a13 * (a12 * a23 - a22 * a13)
    return m1 > 0 and m2 > 0 and m3 > 0


ok = True
n2 = 0
for trial in range(60000):
    mode = trial % 3
    if mode == 0:
        d = [rfrac(lo, hi) for _ in range(3)]
    elif mode == 1:     # near the vertex (23/100, 11/12, 13/12) in some order
        base = [Fr(23, 100), Fr(11, 12), Fr(13, 12)]
        random.shuffle(base)
        d = [x + rfrac(Fr(-1, 1000), Fr(1, 1000)) for x in base]
    else:
        d = [rfrac(lo, lo + Fr(1, 10)), rfrac(hi - Fr(1, 5), hi), rfrac(hi - Fr(1, 10), hi)]
    if not (all(lo < x < hi for x in d) and sum(d) > tr):
        continue
    sgn = [random.choice((1, -1)) for _ in range(3)]
    if trial % 2:
        g = [s * (b - Fr(1, 10 ** 7)) for s in sgn]
    else:
        g = [s * rfrac(Fr(0), b) for s in sgn]
    n2 += 1
    if not minors_pd(d, g, Fr(1, 200)):
        ok = False
check("G - I/200 positive definite on %d admissible samples (exact minors)" % n2, ok)


# ------------------------------------------------------------------ Part 3 (diagnostic)
print("== Part 3: diagnostic estimate of the true infimum of lambda_min (floating point) ==")


def lam_min(d, g):
    # symmetric 3x3 eigenvalues by the trigonometric method
    a11, a22, a33 = d
    a12, a13, a23 = g[2], g[1], g[0]
    p1 = a12 ** 2 + a13 ** 2 + a23 ** 2
    q = (a11 + a22 + a33) / 3
    p2 = (a11 - q) ** 2 + (a22 - q) ** 2 + (a33 - q) ** 2 + 2 * p1
    p = math.sqrt(p2 / 6)
    B = [[(a11 - q) / p, a12 / p, a13 / p], [a12 / p, (a22 - q) / p, a23 / p], [a13 / p, a23 / p, (a33 - q) / p]]
    detB = (B[0][0] * (B[1][1] * B[2][2] - B[1][2] * B[2][1]) - B[0][1] * (B[1][0] * B[2][2] - B[1][2] * B[2][0])
            + B[0][2] * (B[1][0] * B[2][1] - B[1][1] * B[2][0]))
    r = max(-1.0, min(1.0, detB / 2))
    phi = math.acos(r) / 3
    return q + 2 * p * math.cos(phi + 2 * math.pi / 3)


bf = float(b)
best = 10.0
arg = None
for d0 in [(0.23, 11 / 12, 13 / 12), (0.23, 1.0, 1.0), (0.23, 13 / 12, 13 / 12), (0.6, 0.6, 1.03), (0.743, 0.743, 0.744)]:
    for sg in [(1, 1, 1), (1, 1, -1), (1, -1, -1), (-1, -1, -1)]:
        g = [s * bf for s in sg]
        lm = lam_min(list(d0), g)
        if lm < best:
            best, arg = lm, (d0, sg)
# random local search on the closed envelope
for it in range(200000):
    d = [random.uniform(0.23, 13 / 12) for _ in range(3)]
    if sum(d) < 2.23:
        continue
    g = [random.choice((-1, 1)) * bf for _ in range(3)]
    lm = lam_min(d, g)
    if lm < best:
        best, arg = lm, (tuple(d), tuple(g))
print("estimated infimum of lambda_min over the envelope: %.5f (at %s); the proof certifies > 0.005" % (best, arg))
check("diagnostic: estimated infimum exceeds 1/200", best > 0.005)
print("ALL PASS" if NFAIL == 0 else "SOME CHECK FAILED")
sys.exit(1 if NFAIL else 0)
