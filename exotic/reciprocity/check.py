"""Replay the Hilbert calculations and check discriminant strata on the controls."""

import argparse
from ast import literal_eval
from collections import Counter
from itertools import combinations
import json
import os
from pathlib import Path
import subprocess

import fan


CONTROLS = [
    [[373248, 4492125, 236029032],
     [1520875, 5639752, 237176659],
     [307546875, 311665752, 543202659]],
    [[132651, 4251528, 235788435],
     [373248, 4492125, 236029032],
     [1520875, 5639752, 237176659]],
]


def check_profiles():
    assert len(fan.type_profiles([(0,1),(1,2),(0,2)])) == 5
    assert len(fan.type_profiles([(0,1),(2,3)])) == 4


def gp_matrix(grid):
    if len(grid) != 3 or any(len(row) != 3 for row in grid):
        raise ValueError("expected a 3x3 matrix")
    return "[" + ";".join(",".join(str(int(v)) for v in row) for row in grid) + "]"


def check_fan(p, absolute, weights):
    w = dict(zip(combinations(range(6), 2), weights))
    levels = sorted(set(weights))
    partitions = []
    for level in reversed(levels):
        remaining = set(range(6))
        groups = []
        while remaining:
            i = min(remaining)
            group = tuple(j for j in sorted(remaining) if i == j or w[i,j] > level)
            groups.append(group)
            remaining.difference_update(group)
        partitions.append(tuple(groups))
    partitions.append((tuple(range(6)),))
    leaves, levels_of_gaps, terms = fan.row(tuple(partitions))
    gaps = [w[tuple(sorted((i, j)))] for i,j in zip(leaves, leaves[1:])]
    assert [levels[index] for index in levels_of_gaps] == gaps
    for i, j in combinations(range(6), 2):
        assert w[tuple(sorted((leaves[i], leaves[j])))] == min(gaps[i:j])
    delta = [b-a for a,b in zip(levels, levels[1:])]

    def score(s):
        return s[0]+sum(a*b for a,b in zip(s[1:],delta))

    valid = [(s,r,lift) for s,r,lift in fan.chambers(terms, levels_of_gaps, p)
             if all(score(k)==score(s[0]) for k in s)
             and all(score(k)>score(s[0]) for k in r)]
    assert len(valid) == 1, (p, weights, valid)
    tied, _, lift = valid[0]
    minimum = score(tied[0])+4*levels[0]
    assert absolute >= minimum and (absolute == minimum or lift), (p, absolute, weights)
    return "above minimum" if absolute > minimum else "at minimum"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default=os.environ.get("GP", "gp"))
    parser.add_argument("--grids", type=Path, help="JSON array with an M matrix in each object")
    args = parser.parse_args()
    check_profiles()
    grids = [row["M"] for row in json.loads(args.grids.read_text())] if args.grids else CONTROLS
    commands = ["audit_basis();", "quartic_obstructions();", "transversal_obstructions();", "find_parity();",
                "foreach([7,13,19,31,37,43,73],p,unit_chart_census(p));"]
    for matrix in CONTROLS:
        commands.append(f"fullcubic({gp_matrix(matrix)});")
    for matrix in grids:
        m = gp_matrix(matrix)
        commands += [f"eight({m});", f"fan_records({m});"]
    commands.append("summary();")
    result = subprocess.run(
        [args.gp, "-fq", str(Path(__file__).with_name("symbols.gp"))],
        input="\n".join(commands) + "\n", text=True, capture_output=True, check=True,
    )
    if result.stderr:
        raise SystemExit(result.stderr)
    tested = Counter()
    for line in result.stdout.splitlines():
        if line.startswith("FAN "):
            tested[check_fan(*literal_eval(line[4:]))] += 1
        else:
            print(line)
    print("discriminant atlas checks", dict(sorted(tested.items())))


if __name__ == "__main__":
    main()
