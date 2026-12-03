"""Referee check: direct enumeration of transversal packets in a box, from the definitions.

Own code; nothing is shared with sieve.cpp or run_sieve.py.

Definitions used.
* E_d : y^2 = x^3 + 16 d, Mordell-Weil basis A, B (report section 1).  A mark is
  P = aA + bB with label (a, b), |a|, |b| <= r, P != O.
* Prior row residues (report section 3): after transposition and row permutation the
  three rows have constant residues in Lambda / 72 Lambda:
    zero axis:   0, R, -R  with R = iA + jB, (i, j) = (1, 2) mod 3 for d = 68,
                 i - j = 1 mod 3 for d = 181, 199;
    d = 68 without zero axis: (-2B, -2A, -A-B), or all three negated.
  A transversal takes one mark from each row.
* Packet equation: the three ordinates satisfy y1 y2 + y1 y3 + y2 y3 + 16 d = 0.  In
  homogeneous ordinates (Y : Z), with (1 : 0) at O, this is
    Y1 Y2 Z3 + Y1 Y3 Z2 + Y2 Y3 Z1 + 16 d Z1 Z2 Z3 = 0,
  which holds exactly for a rational packet and therefore modulo every prime of good
  reduction at which the generators are integral.  No square root of 16 d and no Cayley
  reading is used, so there is no degenerate case.

The script lists every ordered triple (X, Y, W), X from the zero row, Y from the R row,
W from the -R row (all R, no ordering or sign reduction), and every triple of the second
68 family and of its negative, that satisfies the equation modulo p.  Optionally it runs
the author's compiled sieve at the same prime and compares the two outputs up to
simultaneous negation and order.
"""

import subprocess
import sys
from collections import defaultdict

import numpy as np
from sympy import isprime, sqrt_mod

GENERATORS = {
    68: ((-8, 1, 24, 1), (16, 1, 72, 1)),
    181: ((12, 1, 68, 1), (220, 9, 3572, 27)),
    199: ((249, 4, 3955, 8), (2041, 225, 211589, 3375)),
}


def jac_add(P, Q, p):
    """Affine addition with None for O."""
    if P is None:
        return Q
    if Q is None:
        return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = 3 * x1 * x1 * pow(2 * y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    return x3, (lam * (x1 - x3) - y1) % p


def multiples(gen, r, p, d):
    x, xd, y, yd = gen
    G = (x * pow(xd, -1, p) % p, y * pow(yd, -1, p) % p)
    assert (G[1] ** 2 - G[0] ** 3 - 16 * d) % p == 0
    out = {0: None}
    for k in range(1, r + 1):
        out[k] = jac_add(out[k - 1], G, p)
        out[-k] = None if out[k] is None else (out[k][0], -out[k][1] % p)
    return out


def labels_mod(r, a, b):
    ai = [i for i in range(-r, r + 1) if (i - a) % 72 == 0]
    bj = [j for j in range(-r, r + 1) if (j - b) % 72 == 0]
    return [(i, j) for i in ai for j in bj if (i, j) != (0, 0)]


def run(d, r, p):
    A, B = (multiples(g, r, p, d) for g in GENERATORS[d])
    cache = {}

    def ordinate(label):
        if label not in cache:
            P = jac_add(A[label[0]], B[label[1]], p)
            cache[label] = (1, 0) if P is None else (P[1], 1)
        return cache[label]

    def arrays(labs):
        Y = np.array([ordinate(l)[0] for l in labs], dtype=np.int64)
        Z = np.array([ordinate(l)[1] for l in labs], dtype=np.int64)
        return Y, Z

    k = 16 * d % p

    def solutions(L1, L2, L3):
        if not (L1 and L2 and L3):
            return []
        Y1, Z1 = arrays(L1)
        Y2, Z2 = arrays(L2)
        Y3, Z3 = arrays(L3)
        Y1, Z1 = Y1[:, None, None], Z1[:, None, None]
        Y2, Z2 = Y2[None, :, None], Z2[None, :, None]
        Y3, Z3 = Y3[None, None, :], Z3[None, None, :]
        t = (Y1 * Y2 % p) * Z3 % p
        t = (t + (Y1 * Y3 % p) * Z2) % p
        t = (t + (Y2 * Y3 % p) * Z1) % p
        t = (t + (k * Z1 % p) * (Z2 * Z3 % p)) % p
        return [(L1[i], L2[j], L3[l]) for i, j, l in zip(*np.nonzero(t == 0))]

    found, opposite, tests = [], [], 0
    zero = labels_mod(r, 0, 0)
    for a in range(72):
        for b in range(72):
            admissible = (a % 3, b % 3) == (1, 2) if d == 68 else (a - b) % 3 == 1
            if not admissible:
                continue
            LR, LmR = labels_mod(r, a, b), labels_mod(r, -a, -b)
            tests += len(zero) * len(LR) * len(LmR)
            for X, Y, W in solutions(zero, LR, LmR):
                (opposite if W == (-Y[0], -Y[1]) else found).append((X, Y, W))
    if d == 68:
        for sign in (1, -1):
            res = [((sign * 0) % 72, (-2 * sign) % 72), ((-2 * sign) % 72, 0), ((-sign) % 72, (-sign) % 72)]
            L = [labels_mod(r, *c) for c in res]
            tests += len(L[0]) * len(L[1]) * len(L[2])
            found += solutions(*L)
    return found, opposite, tests


def canon(t):
    s = tuple(sorted(t))
    n = tuple(sorted((-a, -b) for a, b in t))
    return min(s, n)


def author_sieve(binary, d, r, p, root):
    proc = subprocess.run([binary, str(d), str(r), str(p), str(root), "0"],
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if proc.returncode:
        return None, proc.stderr.strip()
    out = set()
    for line in proc.stdout.splitlines():
        v = list(map(int, line.split()))
        out.add(canon(((v[0], v[1]), (v[2], v[3]), (v[4], v[5]))))
    return out, proc.stderr.strip()


if __name__ == "__main__":
    d, r, start = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    binary = sys.argv[4] if len(sys.argv) > 4 else None
    want_nonempty = binary is not None
    p = start
    while True:
        p += 1
        if not isprime(p) or (6 * d) % p == 0:
            continue
        roots = sqrt_mod(16 * d, p, all_roots=True)
        if want_nonempty and not roots:
            continue
        found, opposite, tests = run(d, r, p)
        mine = {canon(t) for t in found}
        line = (f"d={d} r={r} p={p}: {tests} ordered triples tested, {len(found)} solutions "
                f"({len(mine)} up to negation and order), {len(opposite)} with opposite marks")
        if not want_nonempty:
            print(line)
            break
        if not mine:
            continue
        theirs, err = author_sieve(binary, d, r, p, roots[0])
        if theirs is None:
            print(line, "; author's sieve stopped at this prime:", err)
            continue
        print(line, f"; author's sieve: {len(theirs)} triples; identical sets: {mine == theirs}")
        print("   triples:", sorted(mine))
        break
