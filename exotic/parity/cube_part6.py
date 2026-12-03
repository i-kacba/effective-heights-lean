"""Certify saturation of the searched lattices from per-curve height enumerations."""

import argparse
import csv
from fractions import Fraction as Q
import json
from math import gcd, isqrt
from pathlib import Path
import subprocess
import sys

from cube_class_search import GAMMA_POWERS, prepare_forms, torsion_points
from cube_height_search import DATA as PART2_BASES, cube_root_floor, height_interval


DIRECT_CLASS_SAMPLE = {
    -2999, -2917, -2887, -2861, -2197, -1631, -1497, -107, -8, -4, -3,
    2, 3, 5, 6, 9, 17, 23, 32, 68, 181, 199, 229, 257, 361, 564, 985,
    1549, 1901, 2739, 2887, 2917,
}
LIMIT = 2048
HEIGHT_CUTOFF = Q(1, 2)


def small_abscissae(k):
    """Enumerate the x coordinates with H(x^3/k) <= LIMIT, via x=a/b^2."""
    a_max = cube_root_floor(abs(k)*LIMIT)
    b_max = cube_root_floor(isqrt(LIMIT))
    result = set()
    for b in range(1, b_max+1):
        B = k*b**6
        for a in range(-a_max, a_max+1):
            if gcd(a, b) != 1:
                continue
            a3 = a**3
            c2 = a3+B
            if c2 >= 0 and isqrt(c2)**2 == c2:
                if max(abs(a3), abs(B)) <= LIMIT*gcd(a3, B):
                    result.add(Q(a, b*b))
    return result


def direct_abscissae(k):
    """Independently test arbitrary reduced rational x for a rational square."""
    places = 0
    while (places+1)**3 <= LIMIT:
        places += 1
    numerators = 0
    while (numerators+1)**3 <= abs(k)*LIMIT:
        numerators += 1
    result = set()
    for denominator in range(1, places+1):
        for numerator in range(-numerators, numerators+1):
            x = Q(numerator,denominator)
            t = x**3 / k
            if max(abs(t.numerator),t.denominator) > LIMIT:
                continue
            y2 = x**3+k
            if (y2 >= 0 and isqrt(y2.numerator)**2 == y2.numerator
                    and isqrt(y2.denominator)**2 == y2.denominator):
                result.add(x)
    return result


def class_height_floor(k, torsion, explicit_check):
    xs = small_abscissae(k)
    excluded = {p[0] for p in torsion if p is not None}
    heights = {}
    for x in xs-excluded:
        for depth in (4,5,6):
            lo, _ = height_interval(k,x,depth)
            if lo > 0:
                heights[x] = lo
                break
        else:
            raise ValueError(f"{k}: could not separate a nontorsion height from zero")
    mu = min(HEIGHT_CUTOFF, min(heights.values(), default=HEIGHT_CUTOFF))
    cross_check = explicit_check or mu < HEIGHT_CUTOFF
    if cross_check and xs != direct_abscissae(k):
        raise ValueError(f"{k}: independent naive-height enumerations differ")
    return mu, len(xs), len(heights), cross_check


def read_json(path):
    with path.open() as stream:
        return list(map(json.loads,stream))


def basis_inputs(root, classes):
    old = {a[0]:a for a in read_json(root/"cube-class-ranks.jsonl")}
    current = {a[0]:a for a in read_json(root/"cube-class-ranks-3000.jsonl")}
    rank_one = {a["d"]:a for a in read_json(root/"cube-part5-generators.jsonl")
                if a["status"]=="saturated_generator"}
    with (root/"cube-class-table-3000.csv").open() as stream:
        table = {int(row["d"]):row for row in csv.DictReader(stream)}
    for d, row in table.items():
        if int(row["rank"])==0 or d==2887 or (classes and d not in classes):
            continue
        data = current[d]
        if d in rank_one:
            source, basis = "Part5", [rank_one[d]["generator"]]
        elif row["status"]=="bounded_Part2_refereed":
            source, basis = "Part2", PART2_BASES[d][0]
        elif row["status"]=="bounded_Part3_replay":
            source, basis = "Part3", old[d][7]
        else:
            source, basis = "Part4", data[7]
        rank = int(row["rank"])
        if len(basis) != rank or not all(flag==1 for _,flag in data[3]):
            raise ValueError(f"{d}: invalid basis inputs")
        points = [tuple(map(Q,p)) for p in basis]
        if not all(y*y == x**3+16*d for x,y in points):
            raise ValueError(f"{d}: basis point off curve")
        yield d, source, points, torsion_points(*data[4:7])


def certify(d, source, basis, torsion):
    k = 16*d
    mu, xs, nontorsion, checked = class_height_floor(k,torsion,d in DIRECT_CLASS_SAMPLE)
    _, det_upper = prepare_forms(k,basis)
    rank = len(basis)
    index = isqrt((det_upper*GAMMA_POWERS[rank]/mu**rank)//1)
    if not index:
        raise ValueError(f"{d}: inconsistent index bound")
    return {
        "d":d, "rank":rank, "basis_source":source, "height_floor":str(mu),
        "small_abscissae":xs, "nontorsion_abscissae":nontorsion, "direct_check":int(checked),
        "gram_determinant_upper":str(det_upper), "index_upper":index,
        "saturation_primes_below":index+1,
    }


def check_saturation(gp, jobs):
    source = [
        "default(nbthreads,1);",
        "default(parisizemax,384000000);",
        "check(d,P,B)=print([d,ellsaturation(ellinit([0,0,0,0,16*d]),P,B)==P]);",
    ]
    for row, basis in jobs:
        points = "["+",".join(f"[{x},{y}]" for x,y in basis)+"]"
        source.append(f"check({row['d']},{points},{row['saturation_primes_below']});")
    source.append("quit;")
    run = subprocess.run([gp,"-fq"],input="\n".join(source)+"\n",text=True,
                         capture_output=True,check=True,timeout=180)
    errors = [line for line in run.stderr.splitlines() if "***" in line and "Warning:" not in line]
    if errors:
        raise ValueError("\n".join(errors))
    expected = [[row["d"],1] for row,_ in jobs]
    results = list(map(json.loads,run.stdout.splitlines()))
    if results != expected:
        failures = [d for d,unchanged in results if not unchanged]
        raise ValueError(f"saturation changed the listed basis or omitted a class: {failures}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp",default="gp")
    parser.add_argument("--classes",nargs="+",type=int)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    jobs = [(certify(d,source,basis,torsion),basis)
            for d,source,basis,torsion in basis_inputs(root,args.classes)]
    if not jobs:
        raise ValueError("no curves to certify")
    check_saturation(args.gp,jobs)
    writer = csv.DictWriter(sys.stdout,fieldnames=(*jobs[0][0],"unchanged_by_saturation"))
    writer.writeheader()
    for row,_ in jobs:
        writer.writerow(row | {"unchanged_by_saturation":1})


if __name__ == "__main__":
    main()
