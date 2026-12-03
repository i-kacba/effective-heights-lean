#!/usr/bin/env python3
"""Referee's replay of the two-support table of squares/sector23/PART3.md.

Runs the referee's own PARI/GP implementation (part3_table.gp: group law on the Kummer line,
polynomial square roots, no code from either author) on all 103 two-support profiles of the
published residual menu and compares it, row by row, with the published certificate
squares/profiles/two-support-74.csv.

Run from the repository root:  python3 -B reviews/squares-sector23/part3_compare.py [scratch-dir]
The PARI/GP binary is taken from the environment variable GP (default "gp"); JOBS (default 4)
is the number of parallel processes.
"""
import csv
import gzip
import os
import subprocess
import sys
import tempfile
from collections import Counter
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GP = os.environ.get("GP", "gp")
JOBS = int(os.environ.get("JOBS", "4"))


def menu():
    with gzip.open(ROOT / "squares/profiles/residual-74.csv.gz", "rt") as f:
        rows = [tuple(int(r[k]) for k in ("left", "middle", "right")) for r in csv.DictReader(f)]
    assert len(rows) == 14663
    return [r for r in rows if 0 in r]


def run(rows, scratch):
    procs = []
    for k in range(JOBS):
        part = rows[k::JOBS]
        if not part:
            continue
        src, dst = scratch / f"chunk{k}.txt", scratch / f"chunk{k}.out"
        src.write_text("".join(f"[{l},{m},{r}]\n" for l, m, r in part))
        if dst.exists():
            dst.unlink()
        env = dict(os.environ, PART3_IN=str(src), PART3_OUT=str(dst))
        procs.append((dst, subprocess.Popen(
            ["nice", "-n", "19", GP, "-fq", "reviews/squares-sector23/part3_table.gp"],
            cwd=ROOT, env=env, stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL, stderr=(scratch / f"chunk{k}.log").open("w"))))
    result = {}
    for dst, proc in procs:
        assert proc.wait() == 0, "gp failed"
        for line in dst.read_text().split("\n"):
            if line:
                l, m, r, mid, three, rawmid, rawthree = map(int, line.split())
                result[(l, m, r)] = (mid, three, rawmid, rawthree)
    return result


def square(t):
    return t >= 0 and isqrt(t) ** 2 == t


def main():
    scratch = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tempfile.mkdtemp())
    rows = menu()
    assert len(rows) == 103 and all(r[0] == 0 or r[1] == 0 for r in rows)
    mine = run(rows, scratch)
    assert set(mine) == set(rows)
    with (ROOT / "squares/profiles/two-support-74.csv").open() as f:
        cert = {tuple(int(r[k]) for k in ("left", "middle", "right")): r for r in csv.DictReader(f)}
    assert len(cert) == 206
    bad = []
    for row, (mid, three, _, _) in sorted(mine.items()):
        for key in (row, row[::-1]):
            c = cert[key]
            if (int(c["first_middle_column_obstruction_prime"] or 0),
                    int(c["first_three_column_obstruction_prime"] or 0)) != (mid, three):
                bad.append((key, mid, three))
            a, b = [v for v in row if v]
            if int(c["genus"]) != 24 * (a * a + b * b - 1) - 31:
                bad.append((key, "genus"))
    print("profiles:", len(mine), "| certificate rows compared:", 2 * len(mine), "| differences:", bad)
    three = Counter(v[1] for v in mine.values())
    middle = Counter(v[0] for v in mine.values())
    print("three columns, first obstruction:", sorted(three.items()))
    print("middle column, first obstruction:", sorted(middle.items()))
    assert three == {0: 33, 2: 30, 5: 3, 7: 20, 17: 6, 23: 1, 31: 5, 73: 2, 103: 1, 127: 1, 151: 1}
    assert middle[0] == 42 and middle[2] == 30
    rawmid = sum(1 for v in mine.values() if v[0] > 2 and v[2])
    unitmid = sum(1 for v in mine.values() if v[0] > 2 and not v[2])
    print("middle-only run: dyadic", middle[2], "| rational squares alone", rawmid, "| unit test", unitmid,
          "| survive", middle[0])
    assert (rawmid, unitmid) == (2, 29)
    q1 = sorted((r[1], v[0], v[1]) for r, v in mine.items() if r[0] == 0 and r[2] == 1)
    print("(0,q,1): (q, first middle, first three):", q1)
    assert [q for q, _, t in q1 if t == 0] == [5, 29]
    assert q1 == [(5, 0, 0), (29, 0, 0), (31, 0, 7), (35, 31, 7), (59, 31, 7), (61, 127, 127), (71, 281, 151)]
    for q, _, t in q1:
        assert (t == 7) == (q % 28 in (3, 7, 9, 11, 17, 19, 21, 25))
    # the finite equivalence of PART3, section 3
    direct, reversed_only, dyadic_lost = [], [], []
    for (l, m, r), v in sorted(mine.items()):
        adjacent = bool(m)
        a, b = (r, m) if adjacent else (l, r)
        d = square(2 * b * b - a * a) if adjacent else square((a * a + b * b) // 2)
        rev = adjacent and square(2 * a * a - b * b)
        survives = v[1] == 0
        assert survives == (v[1] != 2 and (d or rev)), (l, m, r)
        if survives:
            (direct if d else reversed_only).append((l, m, r))
        elif v[1] == 2 and (d or rev):
            dyadic_lost.append((l, m, r))
    print("survivors with the direct boundary square:", len(direct), "| reversed only:", reversed_only)
    print("square boundary but dyadic failure:", dyadic_lost)
    assert len(direct) == 30 and reversed_only == [(0, 7, 17), (0, 23, 65), (0, 49, 41)]
    assert dyadic_lost == [(0, 1, 29), (0, 47, 37)]
    print("ALL PASS" if not bad else "FAILURES")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
