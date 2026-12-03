"""Independently check the high-rank cutoff and odd-prime basis saturation."""

import argparse
import csv
from fractions import Fraction as Q
import json
from pathlib import Path
import re
import subprocess

from search import is_prime


ROOT = Path(__file__).parent


def independent_upper(mwrank, selected):
    models = {n*n:n for n in selected}
    curves = "".join(f"[0,0,0,{-a},0]\n" for a in models)
    run = subprocess.run([mwrank, "-q", "-v", "1", "-s", "-S", "0"], input=curves,
                         text=True, capture_output=True, check=True)
    rows = {}
    n = None
    for line in run.stdout.splitlines():
        if match := re.match(r"^Curve \[0,0,0,-(\d+),0\]", line):
            n = models[int(match[1])]
        if match := re.fullmatch(r"upper bound on rank = (\d+)", line.strip()):
            assert n is not None and n not in rows
            rows[n] = int(match[1])
    assert set(rows) == set(selected)
    return rows


def add_mod(n, p, a, b):
    if a is None:
        return b
    if b is None:
        return a
    x,y = a
    z,w = b
    if x == z and (y+w)%p == 0:
        return None
    u,v = (3*x*x-n*n,2*y) if x == z else (w-y,z-x)
    slope = u*pow(v%p,-1,p)%p
    t = (slope*slope-x-z)%p
    return t, (slope*(x-t)-y)%p


def reduce_point(point, p):
    if point[0].denominator%p == 0:
        return None
    return tuple(x.numerator*pow(x.denominator,-1,p)%p for x in point)


def saturation_witness(n, basis, ell):
    rows, primes = {}, []
    for p in range(4*ell-1, 20000, 4*ell):
        if n%p == 0 or not is_prime(p):
            continue
        images = []
        for g in basis:
            reduced = reduce_point(g,p)
            point = None
            for bit in bin((p+1)//ell)[2:]:
                point = add_mod(n,p,point,point)
                if bit == "1":
                    point = add_mod(n,p,point,reduced)
            images.append(point)
        if all(point is None for point in images):
            continue
        generator = next(point for point in images if point is not None)
        logs, point = {}, None
        for k in range(ell):
            logs[point] = k
            point = add_mod(n,p,point,generator)
        assert point is None and len(logs) == ell
        row = [logs[image] for image in images]
        for pivot, other in sorted(rows.items()):
            scale = row[pivot]
            row = [(a-scale*b)%ell for a,b in zip(row,other)]
        if any(row):
            pivot = next(i for i,v in enumerate(row) if v)
            rows[pivot] = [v*pow(row[pivot],-1,ell)%ell for v in row]
            primes.append(p)
        if len(rows) == 3:
            return primes
    raise ValueError(f"No saturation witness for n={n}, ell={ell}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mwrank", default="mwrank")
    parser.add_argument("--unresolved", action="store_true")
    parser.add_argument("--derivatives", type=Path, default=ROOT/"cassels-derivatives-20000.jsonl")
    args = parser.parse_args()
    with (ROOT/"census-20000.csv").open() as stream:
        rows = {int(row["n"]):row for row in csv.DictReader(stream)}
    selected = {n:row for n,row in rows.items()
                if int(row["monsky"]) >= 3 and int(row["rank_upper"]) < 3 and int(row["cassels"])}
    checked = independent_upper(args.mwrank,selected)
    unresolved = [n for n in selected if checked[n] > 2]
    assert all(selected[n]["sign"] == "-1" for n in unresolved)
    if args.unresolved:
        print(*unresolved)
        return
    derivatives = [json.loads(line) for line in args.derivatives.read_text().splitlines()]
    assert [row["n"] for row in derivatives] == unresolved
    assert all(row["root_number"] == -1 and row["derivative_lower_times_1e9"] > 0
               and row["direct_coefficient_count"] == 256 for row in derivatives)
    for n in selected:
        assert checked[n] >= int(selected[n]["rank_lower"])
        print("upper",n,checked[n],1 if n in unresolved else checked[n])

    for line in (ROOT/"ranks-20000.jsonl").read_text().splitlines():
        row = json.loads(line)
        n = row["n"]
        assert row["monsky"] == 3 and row["cassels"] == 0
        points = [tuple(map(Q,point)) for point in row["basis"]]
        limit = Q(row["index_sq_upper"])
        for ell in (3,5,7,11,13,17,19,23,29):
            if ell*ell <= limit:
                print("saturation",n,ell,*saturation_witness(n,points,ell))


if __name__ == "__main__":
    main()
