"""Compare replayed PART4 rows with the committed table (all fields except times)."""
import csv, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
table = {r["d"]: r for r in csv.DictReader(open(ROOT / "exotic/parity/cube-class-table-3000.csv"))}
skip = {"wall_seconds", "prefilter_seconds"}
for path in sys.argv[1:]:
    rows = list(csv.DictReader(open(path)))
    diffs = [(r["d"], k, table[r["d"]][k], r[k]) for r in rows for k in r if k not in skip and table[r["d"]].get(k, r[k]) != r[k]]
    print(f"{path}: {len(rows)} rows; differing fields (times ignored): {len(diffs)} {diffs[:6]}")
    print("   grids found:", sum(int(r["survivors"] or 0) for r in rows),
          "; statuses:", sorted({r["status"] for r in rows}))
