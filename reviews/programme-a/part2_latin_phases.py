"""Count the root phase lifts of the circulant Latin value curve lying on the three conics.

PART2 section 5 claims exactly nine geometric Latin components (the row phases).
Cells (r,c) of the Latin grid g_rc = L[(c-r) mod 3], L = (t(t+1), t^2+t+1, t(t^2+t+1)),
are multiplied by omega^e_rc for every e in (Z/3)^9 modulo a common phase, and the three
diagonal-designated mixed conics c(a+b) = a^2+ab+b^2 are tested identically in t.
Work in F_p with p = 1 mod 3 and test 30 random t (each conic has t-degree <= 24).
Exact up to the probability that a nonzero polynomial of degree <= 24 vanishes at 30
random points of F_p, which is zero here because 30 > 24.
"""

import random
from itertools import product

P = 1000003  # prime, = 1 mod 3
assert P % 3 == 1
g = next(x for x in range(2, P) if pow(x, (P - 1)//3, P) != 1)
OMEGA = pow(g, (P - 1)//3, P)
random.seed(7)
TS = random.sample(range(2, P), 30)


def grid(t):
    Q = (t*t + t + 1) % P
    L = (t*(t + 1) % P, Q, t*Q % P)
    return [[L[(c - r) % 3] for c in range(3)] for r in range(3)]


def conics_vanish(g):
    for r in range(3):
        i, j = [k for k in range(3) if k != r]
        prod = [g[i][c]*g[j][c] % P for c in range(3)]
        a, b, c = prod[(r + 1) % 3], prod[(r - 1) % 3], prod[r]
        if (c*(a + b) - a*a - a*b - b*b) % P:
            return False
    return True


grids = [grid(t) for t in TS]
powers = [1, OMEGA, OMEGA*OMEGA % P]
hits = []
for e in product(range(3), repeat=8):
    exps = (0,) + e                      # common phase fixed by e_00 = 0
    ok = True
    for G in grids:
        H = [[G[r][c]*powers[exps[3*r + c]] % P for c in range(3)] for r in range(3)]
        if not conics_vanish(H):
            ok = False
            break
    if ok:
        hits.append(exps)
print("phase patterns (mod common phase) on the three conics:", len(hits))
row_phase = all(all(h[3*r] == h[3*r + 1] == h[3*r + 2] for r in range(3)) for h in hits)
print("all of them are row phases:", row_phase)
