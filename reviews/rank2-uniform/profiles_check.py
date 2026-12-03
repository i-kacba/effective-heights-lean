"""Referee checks of two finite/algebraic steps of classical/rank2-uniform/REPORT.md, own code.

1. Section 4, "equal positive profile": label valuations r_0..r_2 (rows), c_0..c_2 (columns), after
   division by 3k, with every cross difference r_i - c_j in {-1, 0, 1} and sum(r) = sum(c). The
   report says the zero-difference cells (= ordinary pole slots) are all nine, one additive axis,
   or a corner plus the opposite 2x2 block. Brute force over a box that contains every pattern up to
   common translation (differences are integers of size <= 2).

2. Section 3, the two algebraic identities used in the singleton sector:
   (s + t w)(A + w B) = (sA - tB) + w(tA + (s - t)B), and for unit vectors with pairing -1/2 the
   real part of S S^* / (S^* S), S = A + zeta B, has eigenvalues 1/10, 9/10 on the sum and
   difference directions, for both nonreal zeta and invariantly under complex scaling.

Run from the repository root:  nice -n 19 python3 -B reviews/rank2-uniform/profiles_check.py
"""

import cmath
import math
import random
from itertools import product


def classify(zero):
    cells = {(i, j) for i in range(3) for j in range(3) if zero[i][j]}
    if len(cells) == 9:
        return "all nine"
    if len(cells) == 3 and (len({i for i, _ in cells}) == 1 or len({j for _, j in cells}) == 1):
        return "one axis"
    if len(cells) == 5:
        for i, j in cells:
            block = {(r, s) for r in range(3) for s in range(3) if r != i and s != j}
            if cells == block | {(i, j)}:
                return "corner + opposite block"
    return "OTHER: " + str(sorted(cells))


def profiles():
    seen = {}
    for r in product(range(-2, 3), repeat=3):
        for c in product(range(-2, 3), repeat=3):
            if sum(r) != sum(c):
                continue
            if any(abs(ri - cj) > 1 for ri in r for cj in c):
                continue
            zero = [[r[i] == c[j] for j in range(3)] for i in range(3)]
            if not any(any(row) for row in zero) and False:
                pass
            kind = classify(zero)
            seen[kind] = seen.get(kind, 0) + 1
    return seen


def algebra():
    w = cmath.exp(2j * math.pi / 3)
    rnd = random.Random(1)
    worst = 0.0
    for _ in range(1000):
        s, t = rnd.uniform(-3, 3), rnd.uniform(-3, 3)
        A = complex(rnd.uniform(-2, 2), 0), complex(rnd.uniform(-2, 2), 0)
        B = complex(rnd.uniform(-2, 2), 0), complex(rnd.uniform(-2, 2), 0)
        lhs = [(s + t * w) * (A[k] + w * B[k]) for k in range(2)]
        rhs = [(s * A[k] - t * B[k]) + w * (t * A[k] + (s - t) * B[k]) for k in range(2)]
        worst = max(worst, max(abs(lhs[k] - rhs[k]) for k in range(2)))
    eig = []
    for zeta in (w, w.conjugate()):
        for _ in range(200):
            th = rnd.uniform(0, 2 * math.pi)
            a = (math.cos(th), math.sin(th))
            b = (math.cos(th + 2 * math.pi / 3), math.sin(th + 2 * math.pi / 3))   # pairing -1/2
            lam = complex(rnd.uniform(-2, 2), rnd.uniform(-2, 2))
            S = [lam * (a[k] + zeta * b[k]) for k in range(2)]
            norm = sum(abs(x) ** 2 for x in S)
            M = [[(S[i] * S[j].conjugate()).real / norm for j in range(2)] for i in range(2)]
            u = ((a[0] + b[0]) / math.hypot(a[0] + b[0], a[1] + b[1]), (a[1] + b[1]) / math.hypot(a[0] + b[0], a[1] + b[1]))
            v = (-u[1], u[0])
            qu = sum(u[i] * M[i][j] * u[j] for i in range(2) for j in range(2))
            qv = sum(v[i] * M[i][j] * v[j] for i in range(2) for j in range(2))
            quv = sum(u[i] * M[i][j] * v[j] for i in range(2) for j in range(2))
            eig.append((abs(qu - 0.1), abs(qv - 0.9), abs(quv)))
    return worst, max(max(e) for e in eig)


if __name__ == "__main__":
    seen = profiles()
    print("equal positive profile, zero-difference patterns (counts over the box):")
    for k, n in sorted(seen.items()):
        print(f"  {k}: {n}")
    assert not any(k.startswith("OTHER") for k in seen)
    w1, w2 = algebra()
    print(f"(s+tw)(A+wB) expansion: max error {w1:.2e}; eigen-check 1/10, 9/10 (and off-diagonal 0): max error {w2:.2e}")
    assert w1 < 1e-12 and w2 < 1e-12
