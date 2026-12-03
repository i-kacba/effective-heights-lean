"""Run exact PARI checks, optionally adding archived eight-cube grids as JSON."""

import argparse
import json
import os
from pathlib import Path
import subprocess


# An eight-cube control from the same owner's earlier attacks.
CONTROL = [
    [373248, 4492125, 236029032],
    [1520875, 5639752, 237176659],
    [307546875, 311665752, 543202659],
]


def gp_matrix(grid):
    if len(grid) != 3 or any(len(row) != 3 for row in grid):
        raise ValueError("a grid must contain three rows of three integers")
    return "[" + ";".join(",".join(str(int(value)) for value in row) for row in grid) + "]"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default=os.environ.get("GP", "gp"))
    parser.add_argument("--grids", type=Path, help="JSON array with an M matrix in each object")
    args = parser.parse_args()
    grids = [CONTROL]
    if args.grids:
        grids = [row["M"] for row in json.loads(args.grids.read_text())]

    commands = ["run();", f"fullcheck({gp_matrix(CONTROL)});"]
    commands.extend(f"check_eight({gp_matrix(grid)});" for grid in grids)
    commands.append("summary();")
    result = subprocess.run(
        [args.gp, "-fq", str(Path(__file__).with_name("check.gp"))],
        input="\n".join(commands) + "\n",
        text=True,
        capture_output=True,
        check=True,
    )
    # Interactive GP can continue and exit successfully after an assertion error.
    if result.stderr:
        raise SystemExit(result.stderr)
    print(result.stdout, end="")


if __name__ == "__main__":
    main()
