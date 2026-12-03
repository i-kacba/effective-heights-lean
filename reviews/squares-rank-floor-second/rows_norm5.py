#!/usr/bin/env python3
"""Enumeration check of the norm-five lemma (PROOF-REWRITTEN.md, Lemma 4.4), written
from the case analysis of the rewritten proof.

A primitive relation c = (c_-, c_0, c_+) between the three marks of one axis of a
primitive board must pass, for SOME admissible choice of the unknown signs:

  * parity: c_- + c_0 + c_+ even                                   (Lemma 6.1 of the main proof)
  * no unit pair (0,1,1) and no group progression (1,1,2)            (Lemmas 6.2, 6.3)
  * at p = 3 (c taken aligned at 3): C = sum != 0  =>  3 | C;  C = 0  =>  3 | Delta = c_+ - c_-
  * at p = 2 (aligned at 2, c2_i = eps_i c_i):  C2 != 0 => 4 | C2;  C2 = 0 => 2 | Delta2
  * link between the alignments: eps_0 = 1, eps_i = chi12(y_i) chi12(y_0); chi12(y_i) = 1
    whenever |c_i| in {1,3}; the other chi12 values are unknown signs.

The weakest valuations s_3 = 1, s_2 = 3 are used (larger ones only add conditions).
The script lists the survivors; the lemma says none has sup-norm <= 4.
It also checks the two-support sub-case on its own (c_- = 0, only two rational marks).

Run:  python3 rows_norm5.py
"""
from math import gcd
from itertools import product
import sys

NFAIL = 0


def check(tag, cond, info=""):
    global NFAIL
    if not cond:
        NFAIL += 1
    print(("PASS " if cond else "FAIL ") + tag + (("   [" + info + "]") if info else ""))


def shape(c):
    return tuple(sorted(abs(x) for x in c))


def passes(c):
    cm, c0, cp = c
    if (cm + c0 + cp) % 2:
        return False
    if shape(c) in ((0, 1, 1), (1, 1, 2)):
        return False
    # p = 3
    C3 = cm + c0 + cp
    if C3 != 0 and C3 % 3:
        return False
    if C3 == 0 and (cp - cm) % 3:
        return False
    # p = 2 : enumerate the unknown chi12 values
    for chi0, chim, chip in product((1, -1), repeat=3):
        if abs(c0) in (1, 3) and chi0 != 1:
            continue
        if abs(cm) in (1, 3) and chim != 1:
            continue
        if abs(cp) in (1, 3) and chip != 1:
            continue
        em, ep = chim * chi0, chip * chi0
        c2 = (em * cm, c0, ep * cp)
        C2 = sum(c2)
        if C2 != 0 and C2 % 4:
            continue
        if C2 == 0 and (c2[2] - c2[0]) % 2:
            continue
        return True
    return False


def primitive_rows(N):
    seen = set()
    for c in product(range(-N, N + 1), repeat=3):
        if c == (0, 0, 0) or gcd(gcd(c[0], c[1]), c[2]) != 1:
            continue
        if max(abs(x) for x in c) != N:
            continue
        key = max(c, tuple(-x for x in c))      # up to a global sign
        if key in seen:
            continue
        seen.add(key)
        yield key


for N in range(1, 7):
    rows = list(primitive_rows(N))
    surv = [c for c in rows if passes(c)]
    shapes = sorted(set(shape(c) for c in surv))
    print("sup-norm %d: %4d primitive rows up to sign, %3d survive; shapes: %s" % (N, len(rows), len(surv), shapes))
    if N <= 4:
        check("no primitive row of sup-norm %d survives" % N, len(surv) == 0)
    if N == 5:
        check("some rows of sup-norm 5 survive (the lemma is not vacuous at 5)", len(surv) > 0)
        print("   survivors at norm 5 (c_-, c_0, c_+):", surv)
        # reflection c_- <-> c_+ is a symmetry of the setting (S -> -S); count up to it
        red = set(min(c, (c[2], c[1], c[0]), tuple(-x for x in c), (-c[2], -c[1], -c[0])) for c in surv)
        print("   up to sign and reflection: %d rows; magnitude shapes: %d" % (len(red), len(shapes)))

# two-support rows only: c_- = 0 (or any one coordinate zero)
for N in range(1, 8):
    two = [c for c in primitive_rows(N) if 0 in c and passes(c)]
    if N <= 4:
        check("no two-support row of sup-norm %d survives" % N, len(two) == 0)
    else:
        print("two-support survivors at sup-norm %d: %s" % (N, sorted(set(shape(c) for c in two))))

print("ALL PASS" if NFAIL == 0 else "SOME CHECK FAILED")
sys.exit(1 if NFAIL else 0)
