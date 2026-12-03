"""Harness: run the author's unchanged join binary at a shorter key prefix, for comparison with part3_direct.py.

The production driver (squares/classes/axis_search.py) always uses all nine key levels; at small radii
that leaves no survivors and the comparison would be empty.  This harness builds the binary's input
with the author's own input_row (2- and 3-adic logs, seven good primes, the two large primes) and
passes a key count of 2..9 to the binary.  Usage: part3_author_prefix.py BINARY RADIUS PREFIX N...
"""
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "squares" / "classes"))
import axis_search as A  # noqa: E402
from search import rank_rows  # noqa: E402


def main():
    binary, radius, prefix, *classes = sys.argv[1:]
    classes = [int(n) for n in classes]
    rows = {r["n"]: r for r in rank_rows(A.Path(A.__file__).parent / "ranks-20000.jsonl", 3) if r["n"] in classes}
    assert set(rows) == set(classes)
    inp = "\n".join(A.input_row(r, [p for p in A.SMALL if n % p][:7], A.LARGE) for n, r in rows.items())
    run = subprocess.run([binary, radius, prefix], input=inp, text=True, capture_output=True, check=True)
    for line in run.stdout.splitlines():
        if line.startswith("case"):
            _, n, size, *counts = line.split()
            print("class", n, "labels", size, "prefix", prefix, "stages", *counts)


if __name__ == "__main__":
    main()
