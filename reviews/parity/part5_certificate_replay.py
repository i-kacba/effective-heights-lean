"""Replay of the author's certificate_for_point (exotic/parity/cube_part5.py) from the recorded point
before saturation, on a sample of the 78 classes; compare with cube-part5-generators.jsonl."""
import json, random, sys
from fractions import Fraction
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "exotic" / "parity"))
from cube_part5 import certificate_for_point
gp = sys.argv[1]
rows = [json.loads(l) for l in open(ROOT / "exotic/parity/cube-part5-generators.jsonl")]
rows = [r for r in rows if r["status"] == "saturated_generator"]
random.seed(5)
top = sorted(rows, key=lambda r: -float(Fraction(r["height_upper"])))[:5]
sample = {r["d"]: r for r in top + random.sample(rows, 15)}
keys = ("generator", "height_lower", "height_upper", "initial_index_upper", "packet_survivors",
        "positive_scalene_packets", "h0")
same = 0
for d, r in sorted(sample.items(), key=lambda kv: abs(kv[0])):
    new = certificate_for_point(gp, 16 * d, tuple(map(Fraction, r["point_before_saturation"])), None)
    ok = all(new[k] == r[k] for k in keys)
    same += ok
    print(json.dumps({"d": d, "identical": ok, "h0": new["h0"], "index_bound": new["initial_index_upper"]}), flush=True)
print(f"identical: {same} of {len(sample)}")
