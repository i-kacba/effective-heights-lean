"""Replay of the author's finite_exclusion (exotic/parity/cube_part5.py) for d = 2739, 2887."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "exotic" / "parity"))
from cube_part5 import finite_exclusion
committed = {r["d"]: r for r in map(json.loads, open(ROOT / "exotic/parity/cube-part5-finite.jsonl"))}
for d in (2739, 2887):
    new = finite_exclusion(sys.argv[1], d)
    print(json.dumps({"d": d, "identical": new == committed[d], "cap": new["cover_height_cap"], "status": new["status"]}))
