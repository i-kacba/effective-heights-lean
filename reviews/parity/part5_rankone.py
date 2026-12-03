"""Referee's own packet search over n G, |n| <= 74, on the 78 PART5 generators (trivial torsion).
Uses check() from part4_rankone.py (two primes below 2^31, numpy screen, exact packet identity),
with the generators of exotic/parity/cube-part5-generators.jsonl, whose saturation was verified
independently in part5_saturation.out."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from part4_rankone import check
ROOT = Path(__file__).resolve().parents[2]
rows = [json.loads(l) for l in open(ROOT / "exotic/parity/cube-part5-generators.jsonl")]
total = 0
for r in rows:
    if r["status"] != "saturated_generator":
        continue
    G = r["generator"]
    res = check(r["d"], [r["d"], 1, 1, "author_part5", G, 1, "0", 0, []])
    total += res["positive_scalene_packets"]
    print(json.dumps({k: res[k] for k in ("d", "torsion", "modular_triples", "exact_packets", "positive_scalene_packets")}), flush=True)
print("classes:", sum(1 for r in rows if r["status"] == "saturated_generator"), "; positive scalene packets in total:", total)
