"""Referee check of REPORT section 2 (cubes): which layout carries the common invariant D,
and what D is on the 'three identical rows' grid used in the local existence proof.

H(A,B,C) = (A+B+C)^2 - 4(AB+BC+CA).
Semi-magic order from the additive table L: M[i][j] = L[(1-i-j) % 3][(i-j+2) % 3]
(the reindexing of the earlier attack's dictionary, reviewed in reviews/prior-cubes).
"""

from fractions import Fraction as Q
from itertools import product
import random


def H(a, b, c):
    return (a + b + c) ** 2 - 4 * (a * b + b * c + c * a)


def pair_ds(T):
    rows = [H(*(T[i][j] * T[k][j] for j in range(3))) for i, k in ((0, 1), (0, 2), (1, 2))]
    cols = [H(*(T[i][j] * T[i][l] for i in range(3))) for j, l in ((0, 1), (0, 2), (1, 2))]
    return rows + cols


def semimagic(L):
    return [[L[(1 - i - j) % 3][(i - j + 2) % 3] for j in range(3)] for i in range(3)]


def additive(u, v):
    return [[ui + vj for vj in v] for ui in u]


random.seed(1)
print("1. Generic additive tables (values need not be cubes; H-identities are polynomial):")
for _ in range(3):
    u = [random.randint(-50, 50) for _ in range(3)]
    v = [random.randint(-50, 50) for _ in range(3)]
    L = additive(u, v)
    M = semimagic(L)
    assert len({sum(r) for r in M} | {sum(M[i][j] for i in range(3)) for j in range(3)}) == 1
    print("   additive-layout row/col pair D's:", pair_ds(L))
    print("   semi-magic-layout row/col pair D's:", pair_ds(M))

print("2. The REPORT's start grid: three identical additive rows (x, y, z) = (1, p^3, 1+p^3), p = 5")
x, y, z = 1, 125, 126
L = [[x, y, z]] * 3
M = semimagic(L)
print("   semi-magic order:", M)
print("   common D (semi-magic pairs):", set(pair_ds(M)))
print("   H(yz, zx, xy) =", H(y * z, z * x, x * y))
print("   REPORT's H(x^2, y^2, z^2) =", H(x * x, y * y, z * z), "(not the invariant of this grid)")

def D_rows(x, y, z):
    return H(y * z, z * x, x * y)


print("3. Real place: x = y = 1, z = 3 (z > x + y, where the REPORT predicts D > 0):", D_rows(1, 1, 3))
print("   x = y = 1, z = 1/5 (needs sqrt(xy) > sqrt(z)(sqrt(x)+sqrt(y))):", D_rows(1, 1, Q(1, 5)))
print("   x = 1, y = 10, z = 10 (a strict triangle, where the REPORT predicts D < 0):", D_rows(1, 10, 10))

print("4. Repaired local start: x = 1, y = p^6, z0 = p^6/(1+p^3)^2 is a zero of D(z) = H(yz, zx, xy)")
for p in (2, 3, 5, 7):
    x, y = Q(1), Q(p ** 6)
    z0 = y / (1 + p ** 3) ** 2
    Dz = lambda z: H(y * z, z * x, x * y)
    deriv = 2 * (x - y) ** 2 * z0 - 2 * x * y * (x + y)
    print(f"   p={p}: D(z0)={Dz(z0)}, D'(z0)={deriv} (nonzero), 1+p^3={1 + p ** 3}")
