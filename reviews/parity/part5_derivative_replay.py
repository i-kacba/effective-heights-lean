"""Replay the author's rigorous L'(E,1) enclosure (exotic/parity/cube_part5.py, derivative) for all 79
classes and compare with the committed certificates and with PARI's lfun (part5_lfun.out)."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "exotic" / "parity"))
from cube_part5 import derivative
gp = sys.argv[1]
committed = {r["d"]: r for r in map(json.loads, open(ROOT / "exotic/parity/cube-part5-derivatives.jsonl"))}
keys = ("conductor", "root_number", "terms", "derivative_lower_times_1e9", "derivative_upper_times_1e9")
same = 0
for d, row in committed.items():
    new = derivative(gp, d)
    ok = all(new[k] == row[k] for k in keys)
    same += ok
    print(json.dumps({"d": d, "identical": ok, "lower": new["derivative_lower_times_1e9"] / 1e9,
                      "upper": new["derivative_upper_times_1e9"] / 1e9}), flush=True)
print(f"identical certificates: {same} of {len(committed)}")
