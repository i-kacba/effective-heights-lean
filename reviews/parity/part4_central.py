"""Replay of the author's rigorous central-value certificate (exotic/parity/cube_class_search.py,
nonzero_central_value) on the 32 classes whose 2-descent gave [0,2], with 32,768 and 262,144 terms."""
import json, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "exotic" / "parity"))
from cube_class_search import nonzero_central_value
gp = sys.argv[1]
J = [json.loads(l) for l in open(ROOT / "exotic/parity/cube-class-ranks-3000.jsonl")]
ds = sorted((j[0] for j in J if j[2][0] != j[2][1]), key=abs)
for d in ds:
    out = {"d": d}
    for m in (32768, 262144):
        t = time.time()
        out[str(m)] = nonzero_central_value(16 * d, gp, m)
        out[f"s{m}"] = round(time.time() - t, 2)
    print(json.dumps(out), flush=True)
