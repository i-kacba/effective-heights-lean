"""Replay the exact conversion of completed rank-three boxes into centre bounds."""

import argparse
import csv
from fractions import Fraction as Q
from itertools import combinations
import json
from pathlib import Path
import sys

from centre_bounds import LOG2, LOG10_UPPER, canonical
from search import add


def product(*intervals):
    lo = hi = Q(1)
    for a, b in intervals:
        ends = (lo*a, lo*b, hi*a, hi*b)
        lo, hi = min(ends), max(ends)
    return lo, hi


def square(interval):
    a, b = interval
    return (0 if a <= 0 <= b else min(a*a, b*b)), max(a*a, b*b)


def centre(n, basis, radius):
    points = [tuple(map(Q, p)) for p in basis]
    diagonal = [canonical(n, point[0]) for point in points]
    off_diagonal = []
    for i, j in combinations(range(3), 2):
        lo, hi = canonical(n, add(n, points[i], points[j])[0])
        a, b = diagonal[i], diagonal[j]
        off_diagonal.append(((lo-a[1]-b[1])/2, (hi-a[0]-b[0])/2))
    a, b, c = diagonal
    x, y, z = off_diagonal  # g12, g13, g23
    minors = [product(b,c)[1]-square(z)[0], product(a,c)[1]-square(y)[0],
              product(a,b)[1]-square(x)[0]]
    det = (product(a,b,c)[0] + 2*product(x,y,z)[0]
           - product(a,square(z))[1] - product(b,square(y))[1] - product(c,square(x))[1])
    assert det > 0 and min(minors) > 0
    slope = det/max(minors)
    lower = 4*(radius+1)**2*slope-LOG2[1]/2
    assert lower > 0
    exponent = lower//LOG10_UPPER
    intervals = [bound for pair in diagonal + off_diagonal for bound in pair]
    return [n, radius, 2*radius, *intervals, slope, exponent]


def read_box(path):
    first, *cases, last = path.read_text().splitlines()
    header = first.split()
    assert (header[0], header[2], *header[4:]) == (
        "radius", "classes", "prefix", "9", "large", "1000000007", "1000000009")
    radius, classes = int(header[1]), int(header[3])
    assert len(cases) == classes > 0
    totals = [0, 0, 0]
    covered = set()
    for line in cases:
        fields = line.split()
        assert fields[0] == "class" and fields[2] == "labels" and fields[4] == "stages"
        assert fields[8:] == ["exact", "0"] and int(fields[3]) == ((2*radius+1)**3-1)//2
        n = int(fields[1])
        assert n not in covered
        covered.add(n)
        for i, count in enumerate(fields[5:8]):
            totals[i] += int(count)
    assert last.split() == ["total", *map(str, totals), "direct", "0"]
    return radius, covered


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("logs", nargs="+", type=Path)
    args = parser.parse_args()
    root = Path(__file__).parent
    bases = {r["n"]:r["basis"] for line in (root/"ranks-20000.jsonl").read_text().splitlines()
             if (r := json.loads(line))["rank"] == 3}
    with (root/"census-20000.csv").open() as stream:
        census = list(csv.DictReader(stream))
    assert all(int(r["rank_upper"]) < 3 or r["rank_upper"] == "3" == r["rank_lower"]
               for r in census)
    assert set(bases) == {int(r["n"]) for r in census if r["rank_upper"] == "3" == r["rank_lower"]}
    radii = {}
    for log in args.logs:
        radius, covered = read_box(log)
        for n in covered:
            radii[n] = max(radius, radii.get(n, 0))
    assert set(radii) == set(bases)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    bounds = [f"g{i}{j}_{end}" for i,j in [(1,1),(2,2),(3,3),(1,2),(1,3),(2,3)]
              for end in ("lower","upper")]
    writer.writerow(["n","half_radius","marked_radius",*bounds,"outside_slope_lower","X"])
    for n in sorted(bases):
        writer.writerow(centre(n,bases[n],radii[n]))


if __name__ == "__main__":
    main()
