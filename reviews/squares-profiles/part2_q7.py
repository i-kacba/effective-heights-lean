#!/usr/bin/env python3
"""Referee: the test at p = 7 alone for the profiles (0,q,1), q odd, from part2_descent.py,
and the d-by-d table for q = 31 (three columns and middle column)."""

from part2_descent import Indices, dvalues, pevals, test_prime, dyadic_unit, placement, column_values

p = 7
qs = list(range(1, 84, 2))
IX = Indices(p, sorted({1} | set(qs)))
dset = dvalues(p)
finite = sorted(x for x in dset if x != "inf")
ev = {}
for n in IX.B:
    ev[("B", n)] = pevals(IX.B[n], finite, p)
    for j in (-1, 0, 1):
        ev[("A", n, j)] = pevals(IX.A[n, j], finite, p)
sq0 = {x * x % p for x in range(p)}
roots = [r for r in range(p) if (r * r - 2) % p == 0]
print("d values reached by t in P^1(F_7):", sorted(dset, key=str), "; roots of 2:", roots)
allowed3, allowedm = set(), set()
for q in qs:
    prof = (0, q, 1)
    u = dyadic_unit("adjacent", 1, q)
    assert u == (-1) ** ((q - 1) // 2), (q, u)          # delta = (-1)^((q-1)/2), forced at 2
    if test_prime(prof, u, IX, ev, dset, sq0, roots, "three"):
        allowed3.add(q % 28)
    if test_prime(prof, u, IX, ev, dset, sq0, roots, "middle"):
        allowedm.add(q % 28)
print("dyadic unit for (0,q,1) is delta = (-1)^((q-1)/2) for every odd q <= 83: verified")
print("q mod 28 allowed at 7 alone, three columns:", sorted(allowed3))
print("q mod 28 allowed at 7 alone, middle column:", sorted(allowedm))

# q = 31 in detail
q = 31
u = dyadic_unit("adjacent", 1, q)
print(f"\n(0,31,1): delta = {u}")
for dbar in sorted(dset, key=str):
    cols = []
    for j in (-1, 0, 1):
        A, B = column_values("adjacent", 1, q, IX, j, dbar, ev)
        rat = (2 * B * B - A * A) % p
        units = [(A + r * B) * pow(u * (1 + r) % p, p - 2, p) % p for r in roots]
        cols.append(f"j={j:+d}: A={A} B={B} 2B^2-A^2={rat}{'' if rat in sq0 else '(nonsq)'} "
                    f"units={units}{'' if all(x in sq0 for x in units) else '(fails)'}")
    print(f"  d={dbar}: " + " | ".join(cols))
