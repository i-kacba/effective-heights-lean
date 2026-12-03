#!/usr/bin/env python3
"""Compare the two independent three-column replays profile by profile."""

from collections import Counter
import csv
from math import isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"sector23"))
import part3_discs


def main():
    with (HERE/"two-support-74.csv").open(newline="", encoding="ascii") as file:
        rows = list(csv.DictReader(file))
    keys = ("left", "middle", "right")
    assert len(rows) == 206
    assert all(tuple(first[k] for k in keys) == tuple(second[k] for k in keys)[::-1]
               for first, second in zip(rows[::2], rows[1::2]))
    base = {tuple(int(r[key]) for key in keys): r for r in rows[::2]}
    for prefix, all_columns in (("middle", False), ("three", True)):
        other = dict(part3_discs.classify(limit=307, all_columns=all_columns))
        mine = {q: int(r[f"first_{prefix}_column_obstruction_prime"] or 0) for q, r in base.items()}
        assert set(mine) == set(other)
        differences = [(q, mine[q], other[q]) for q in sorted(mine) if mine[q] != other[q]]
        assert not differences, differences
        print(prefix, "column replays agree on every first obstruction:",
              sorted(Counter(mine.values()).items()), flush=True)
    print("Canonical profiles compared:", len(mine))
    def square(z):
        return z >= 0 and isqrt(z)**2 == z
    actual, either = set(), set()
    for q, r in base.items():
        c, o = (q[1], q[2]) if q[1] else (q[0], q[2])
        at_zero = 2*c*c-o*o if q[1] else (c*c+o*o)//2
        at_infinity = 2*o*o-c*c if q[1] else at_zero
        assert square(at_zero) == bool(int(r["everywhere_local_boundary"]))
        assert square(at_infinity) == bool(int(r["alternate_boundary_square"]))
        if square(at_zero):
            actual.add(q)
        if square(at_infinity):
            either.add(q)
    either.update(actual)
    surviving = {q for q in mine if not mine[q]}
    assert actual <= surviving <= either
    assert either-surviving == {(0, 1, 29), (0, 47, 37)}
    assert all(mine[q] == 2 for q in either-surviving)
    print("Actual square d=0 boundary:", len(actual))
    print("Surviving with only the alternate expression square:", sorted(surviving-actual))
    print("Excluded despite an alternate square expression:", sorted(either-surviving))
    print("Surviving:", sorted(surviving))
    classes = [q for q in range(1, 28, 2)
               if part3_discs.residue_charts((0, q, 1), 7, part3_discs.entries)[1]]
    assert classes == [1, 5, 13, 15, 23, 27]
    print("Independent check of allowed (0,q,1) classes modulo 28 at 7:", classes)


if __name__ == "__main__":
    main()
