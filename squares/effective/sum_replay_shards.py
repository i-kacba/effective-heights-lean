#!/usr/bin/env python3
"""Check that compact replay logs tile the row range and reproduce all stage counts."""

from argparse import ArgumentParser
import json
from pathlib import Path
import re


def require(ok, message):
    if not ok:
        raise ValueError(message)


def main():
    parser = ArgumentParser()
    parser.add_argument("certificate", type=Path)
    parser.add_argument("logs", nargs="+", type=Path)
    args = parser.parse_args()
    cert = json.loads(args.certificate.read_text())
    n = cert["profiles"]
    stages = cert["stages"]
    totals = [0] * len(stages)
    ranges = []
    for path in args.logs:
        header, *rows, footer = path.read_text().splitlines()
        match = re.fullmatch(r"bound (\d+) rows (\d+):(\d+) of (\d+)", header)
        require(match is not None, f"bad header in {path}")
        bound, start, stop, profiles = map(int, match.groups())
        require(bound == cert["bound"] and profiles == n and 0 <= start < stop <= n,
                f"invalid row range in {path}")
        ranges.append((start, stop))
        require(len(rows) == len(stages), f"wrong stage count in {path}")
        require(footer.startswith(f"verified {(stop-start)*n} ordered pairs in "),
                f"missing replay completion in {path}")
        for i, (row, stage) in enumerate(zip(rows, stages)):
            p, families, survivors = map(int, row.split())
            require((p, families) == (stage["p"], stage["configurations"]),
                    f"wrong stage or family count in {path}: {p}")
            require(0 <= survivors <= stage["survivors"], f"wrong survivor count in {path}: {p}")
            totals[i] += survivors

    end = 0
    for start, stop in sorted(ranges):
        require(start == end, f"gap or overlap at row {end}")
        end = stop
    require(end == n, f"row cover stops at {end} of {n}")
    for total, stage in zip(totals, stages):
        require(total == stage["survivors"], f"summed count mismatch at {stage['p']}")
    require(totals[-1] == 0, "last stage has survivors")
    print(f"verified {n*n} ordered pairs, {len(stages)} summed stages, zero survivors")


if __name__ == "__main__":
    main()
