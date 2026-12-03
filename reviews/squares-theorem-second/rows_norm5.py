#!/usr/bin/env python3
"""Section 3 of squares/THEOREM.md, "one-axis norm at least five": enumeration of
the finite part, written from the referee's own reading of the local conditions.

A primitive relation c = (c_-, c_0, c_+) on one axis of a primitive board must satisfy
  (P)  c_- + c_0 + c_+ even                                   (parity, section 2)
  (S)  its magnitudes are not a permutation of (0,1,1) or (1,1,2)   (section 2)
and there must exist alignment signs eps_-, eps_+ at 3 (relative to the middle mark),
and values chi_i = chi_12(d_i) in {+1,-1} with chi_i = +1 whenever |c_i| is 1 or 3,
such that, with the alignment at 2 given by eta_i = eps_i * chi_i * chi_0:
  (3)  C3 = eps_- c_- + c_0 + eps_+ c_+ is divisible by 3, and if C3 = 0 then
       3 | (eps_+ c_+ - eps_- c_-)
  (2)  C2 = eta_- c_- + c_0 + eta_+ c_+ is divisible by 4.
The script lists the magnitude shapes that survive.  Run: python3 rows_norm5.py
"""
from math import gcd
from itertools import product

def survives(c):
    cm, c0, cp = c
    if (cm + c0 + cp) % 2:
        return False
    mags = tuple(sorted(map(abs, c)))
    if mags in ((0, 1, 1), (1, 1, 2)):
        return False
    for em, ep, xm, x0, xp in product((1, -1), repeat=5):
        chi = {(-1): xm, 0: x0, 1: xp}
        if any(abs(v) in (1, 3) and chi[i] != 1 for i, v in zip((-1, 0, 1), c)):
            continue
        C3 = em * cm + c0 + ep * cp
        if C3 % 3:
            continue
        if C3 == 0 and (ep * cp - em * cm) % 3:
            continue
        C2 = em * xm * x0 * cm + c0 + ep * xp * x0 * cp
        if C2 % 4:
            continue
        return True
    return False

B = 6
shapes = {}
for c in product(range(-B, B + 1), repeat=3):
    if c == (0, 0, 0) or gcd(gcd(c[0], c[1]), c[2]) != 1:
        continue
    if survives(c):
        shapes.setdefault(max(map(abs, c)), set()).add(tuple(sorted(map(abs, c))))
for n in sorted(shapes):
    print("norm", n, ":", len(shapes[n]), "surviving magnitude shapes:", sorted(shapes[n]))
ok = min(shapes) >= 5
print("PASS  no primitive row of norm <= 4 survives" if ok else "FAIL")
print("ALL PASS" if ok else "SOME CHECK FAILED")
raise SystemExit(0 if ok else 1)
