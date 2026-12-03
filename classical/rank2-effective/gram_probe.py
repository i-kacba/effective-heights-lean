"""Emit bounded algebraic controls for gram_probe.gp, with an optional archive sample."""
import argparse
from itertools import combinations, islice
import json
from math import gcd, prod
from pathlib import Path


def discriminant(values):
    p = values[::3]
    q = [values[0] - value for value in values[:3]]
    e2 = lambda v: sum(a * b for a, b in combinations(v, 2))
    return (e2(p) - e2(q)) ** 2 - 4 * (sum(p) - sum(q)) * (prod(p) - prod(q))


def make_controls():
    pairs = list(combinations(range(1, 27), 2))
    sixth_powers = {k**6 for k in range(1, 40)}
    count = 0
    small_class = []
    for a, b in pairs:
        for c, d in pairs:
            if (a, b) > (c, d):
                continue
            offsets = [i + j for i in (0, a, b) for j in (0, c, d)]
            if len(set(offsets)) != 9:
                continue
            for t in range(1, 51):
                if gcd(t, a, b, c, d) != 1:
                    continue
                count += 1
                values = [t + offset for offset in offsets]
                if abs(discriminant(values)) in sixth_powers:
                    small_class.append(values)
    assert count == 1_747_698 and len(small_class) == 96
    return small_class


def gp_array(rows):
    return "[" + ",".join("[" + ",".join(map(str, row)) + "]" for row in rows) + "]"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="optional primitive eight-cube JSONL archive")
    parser.add_argument("--limit", type=int, default=32)
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("--limit must be nonnegative")
    print("algebraic_controls=" + gp_array(make_controls()) + ";")
    archive = []
    if args.archive is not None:
        with args.archive.open() as stream:
            for record in map(json.loads, islice(stream, args.limit)):
                roots = record["roots"]
                assert len(roots) == 9 and roots.count(0) == 1 and gcd(*roots) == 1
                m = [root**3 if root else record["hole_value"] for root in roots]
                assert len(set(m)) == 9 and min(m) > 0
                assert all(m[3*i+j]+m[0] == m[3*i]+m[j] for i in range(3) for j in range(3))
                assert record["floor"]**3 < record["hole_value"] < (record["floor"]+1)**3
                archive.append(m)
    print("archive_controls=" + gp_array(archive) + ";")


if __name__ == "__main__":
    main()
