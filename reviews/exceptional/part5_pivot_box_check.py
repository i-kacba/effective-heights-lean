"""Referee check (part 5): direct cross-check of the unit-pivot box enumeration.

The norm-seven certificates (PART3 and PART4 section 4) test, for every unit
pivot, the labels of all rows of entry norm <= B written in pivot coordinates
("boxes", `pivot_boxes.image_boxes`).  Completeness of that list carries the
proof, so here it is recomputed from the definition on a small range of B,
with no shared code:

  * rows x = (x1, x2) of Eisenstein integers with N(x1), N(x2) <= B, x != 0;
  * every ordered pair of rows (u, v) with unit determinant (no symmetry
    reduction), optionally with the reference row m u + n v of entry norm <= B;
  * the box of (u, v) is the set of pivot coordinates (a, b), x = a u + b v,
    of all rows x, each label taken modulo the simultaneous cubic rotation.

The distinct boxes must coincide with the author's list (projected to the
coefficient pair; on the flex menu each label carries all three shifts).

Usage: part5_pivot_box_check.py <directory containing the author's pivot_boxes.py> [B,B,...]
"""

import sys
from itertools import product


def norm(z):
    a, b = z
    return a*a - a*b + b*b


def mul(z, w):
    a, b = z
    c, d = w
    return (a*c - b*d, a*d + b*c - b*d)


def sub(z, w):
    return (z[0] - w[0], z[1] - w[1])


def add(z, w):
    return (z[0] + w[0], z[1] + w[1])


UNITS = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)]
INVERSE = {u: next(w for w in UNITS if mul(u, w) == (1, 0)) for u in UNITS}


def rot(z):
    return mul(z, (0, 1))


def canon(a, b):
    return min((a, b), (rot(a), rot(b)), (rot(rot(a)), rot(rot(b))))


def direct_boxes(B, reference):
    cap = 4
    scalars = [z for z in product(range(-cap, cap + 1), repeat=2) if norm(z) <= B]
    rows = [(x, y) for x in scalars for y in scalars if (x, y) != ((0, 0), (0, 0))]
    boxes = set()
    for u, v in product(rows, repeat=2):
        d = sub(mul(u[0], v[1]), mul(u[1], v[0]))
        if d not in INVERSE:
            continue
        if reference is not None:
            m, n = reference
            if any(norm(add(mul(m, p), mul(n, q))) > B for p, q in zip(u, v)):
                continue
        di = INVERSE[d]
        box = set()
        for x in rows:
            a = mul(sub(mul(x[0], v[1]), mul(x[1], v[0])), di)
            b = mul(sub(mul(u[0], x[1]), mul(u[1], x[0])), di)
            assert add(mul(a, u[0]), mul(b, v[0])) == x[0] and add(mul(a, u[1]), mul(b, v[1])) == x[1]
            box.add(canon(a, b))
        boxes.add(frozenset(box))
    return boxes


def author_boxes(B, reference):
    import pivot_boxes
    rainbow = False if reference is None else (True if reference == ((1, 0), (1, 0)) else reference)
    out = set()
    for box in pivot_boxes.image_boxes(B, rainbow, 'flex'):
        labels = {(a, b) for a, b, _ in box}
        assert {(a, b, s) for a, b in labels for s in range(3)} == set(box)
        out.add(frozenset(labels))
    return out


if __name__ == '__main__':
    sys.path.insert(0, sys.argv[1])
    for B in (map(int, sys.argv[2].split(',')) if len(sys.argv) > 2 else (1, 3, 4)):
        for reference in (None, ((1, 0), (1, 0)), ((-2, 0), (-1, 0)), ((1, -1), (-1, 0))):
            mine, theirs = direct_boxes(B, reference), author_boxes(B, reference)
            print(f'B = {B}, reference {reference}: {len(mine)} distinct boxes directly, '
                  f'{len(theirs)} from pivot_boxes; equal: {mine == theirs}', flush=True)
            assert mine == theirs
    print('all assertions passed')
