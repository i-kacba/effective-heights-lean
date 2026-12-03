#!/usr/bin/env python3
"""Profile tests from two-square descents on the two-support curves."""

import csv
from functools import lru_cache
from math import isqrt
from pathlib import Path

from two_support import curve, square, boundary_middle, xmap

HERE = Path(__file__).resolve().parent
LIMIT = 307
PRIMES = tuple(p for p in range(5, LIMIT+1, 2)
               if all(p % d for d in range(2, isqrt(p)+1)))


def twist(A, B, outer):
    """Dyadic square class, or None when no global unit fits."""
    if outer:
        U, V = (A+B)//2, (B-A)//2
        rotation = U % 2 == 0
        if rotation:
            U, V = V, -U
        if V % 4:
            return None
        target = 1-(V//2)**2
        return rotation if (U-target) % 8 == 0 or (U+target) % 8 == 0 else None
    target = 1+2*((A-B)//2)**2
    return next((d for d in (1, -1) if (d*(2*B-A)-target) % 8 == 0), None)


@lru_cache(maxsize=80)
def squared_coordinates(index, p, column=0):
    F, G = xmap(index, p)
    if column:
        from flint import nmod_poly
        d = nmod_poly([0, column], p)
        F, rem = divmod(F+d*G, 1+d)
        assert not rem
    A, B = F.sqrt(), G.sqrt()
    assert A*A == F and B*B == G and A(0)
    if int(A(0)) != 1:
        A = -A
    if int(B.leading_coefficient()) != (-1)**((index-1)//2) % p:
        B = -B
    assert int(A(0)) == 1 and int(B(0)) == index % p
    return A, B


def split_test(A, B, unit, outer, root, squares, p):
    if outer:
        U = (A+B)*pow(2, -1, p) % p
        V = (B-A)*pow(2, -1, p) % p
        if unit:
            U, V = V, -U
        return (U+root*V) % p in squares and (U-root*V) % p in squares
    return all((A+r*B)*pow(unit*(1+r) % p, -1, p) % p in squares
               for r in (root, -root))


def chart_images(p):
    # t=infinity gives d=0. The value None denotes d=infinity.
    images = {0}
    for t in range(p):
        c = 1+t*t
        if c % p:
            images.add(4*t*(1-t*t)*pow(c*c, -1, p) % p)
        else:
            images.add(None)
    return images


def disc_passes(q, p, unit, all_columns):
    """All three square ratios and the chosen unit tests at split primes."""
    a, b, _, _, _ = curve(q)
    outer = q[1] == 0
    squares = {i*i % p for i in range(p)}
    root = next((r for r in range(p) if (r*r-(-1 if outer else 2)) % p == 0), None)
    # At d=0 all three square ratios and their unit conditions agree.
    A, B = (b, a) if outer else (a, b)
    Z = A*A+B*B if outer else 2*B*B-A*A
    if (2*Z if outer else Z) % p in squares and (
            root is None or split_test(A, B, unit, outer, root, squares, p)):
        return True
    pairs = [(squared_coordinates(a, p, j), squared_coordinates(b, p, j))
             for j in (-1, 0, 1)]
    for d in chart_images(p)-{0}:
        for column, ((X1, Y1), (X2, Y2)) in zip((-1, 0, 1), pairs):
            if d is None:
                loop_a, loop_b = (a*a-1)//2, (b*b-1)//2
                A = int(X1[loop_a]*Y2[loop_b])
                B = int(Y1[loop_a]*X2[loop_b])
            else:
                A, B = int(X1(d)*Y2(d)), int(Y1(d)*X2(d))
            if not (A or B):
                raise ArithmeticError(("square-ratio pair vanished", q, p, d))
            if not outer:
                A, B = B, A
            value = 2*(A*A+B*B) if outer else 2*B*B-A*A
            if value % p not in squares:
                break
            if root is not None and (all_columns or column == 0) and not split_test(
                    A, B, unit, outer, root, squares, p):
                break
        else:
            return True
    return False


def classify(canonical):
    units = {}
    for q in canonical:
        a, b, *_ = curve(q)
        units[q] = twist(b, a, True) if q[1] == 0 else twist(a, b, False)
    middle = {q: 2 for q, u in units.items() if u is None}
    three = middle.copy()
    for p in PRIMES:
        for q, u in units.items():
            if q not in three and not disc_passes(q, p, u, all_columns=True):
                three[q] = p
            if q not in middle and q in three and not disc_passes(q, p, u, all_columns=False):
                middle[q] = p
    return units, middle, three


def main():
    source = HERE/"two-support-74.csv"
    with source.open(encoding="ascii", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        appended = ("descent_unit", "first_middle_column_obstruction_prime",
                    "first_three_column_obstruction_prime")
        fields = [f for f in reader.fieldnames if f not in appended]
    assert len(rows) == 206
    canonical = [tuple(int(r[n]) for n in ("left", "middle", "right")) for r in rows[::2]]
    units, middle, three = classify(canonical)
    for i, row in enumerate(rows):
        q = canonical[i//2]
        unit = units[q]
        unit_name = ""
        if unit is not None:
            unit_name = ("i" if unit else "1") if q[1] == 0 else ("+epsilon" if unit == 1 else "-epsilon")
        row.update(descent_unit=unit_name, first_middle_column_obstruction_prime=middle.get(q, ""),
                   first_three_column_obstruction_prime=three.get(q, ""))
    with source.open("w", encoding="ascii", newline="") as file:
        output = csv.DictWriter(file, fieldnames=fields+list(appended), lineterminator="\n")
        output.writeheader()
        output.writerows({k:r[k] for k in output.fieldnames} for r in rows)
    for q in canonical:
        if q[0] == 0 and q[2] == 1:
            print("051-shape", q, "mod28", q[1]%28, "middle", middle.get(q), "three", three.get(q))
        if square(boundary_middle(q)):
            assert q not in middle and q not in three
    classes7 = []
    allowed7 = []
    squares = {0, 1, 2, 4}
    for q in range(1, 28, 2):
        s = (-1)**((q-1)//2)
        zero_twist = all((1+r*q)*s*(1+r) % 7 in squares for r in (3,-3))
        end_twist = all((q+r)*(1+r) % 7 in squares for r in (3,-3))
        if q*q % 7 == 4 and not zero_twist:
            classes7.append(q)
        if ((2*q*q-1) % 7 in squares and zero_twist or
                (2-q*q) % 7 in squares and end_twist):
            allowed7.append(q)
    assert classes7 == [9,19]
    print("q only: classes excluded mod28 by this p=7 argument", classes7)
    assert allowed7 == [1, 5, 13, 15, 23, 27]
    print("q only: all classes allowed mod28 at p=7 with three columns", allowed7)
    from collections import Counter
    print("Middle-column first obstructions", sorted(Counter(middle.get(q, 0) for q in canonical).items()))
    print("Three-column first obstructions", sorted(Counter(three.get(q, 0) for q in canonical).items()))
    print("Three-column survivors:", [q for q in canonical if q not in three])
    print("Survivors without square boundary:", [q for q in canonical
                                                  if q not in three and not square(boundary_middle(q))])


if __name__ == "__main__":
    main()
