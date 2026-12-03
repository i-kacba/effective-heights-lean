"""Compare the referee's surviving residue footprints (part5_verify.out, SURV lines) with the keys of the
author's certificate transcript (classical/rank2-uniform/part5_certificates.txt). Standard library only.
Run from the repository root:  python3 -B reviews/rank2-uniform/part5_compare.py
"""
from ast import literal_eval
from pathlib import Path

mine = set()
for line in Path("reviews/rank2-uniform/part5_verify.out").read_text().splitlines():
    if line.startswith("SURV "):
        _, row, model, i, j = line.split()
        mine.add((int(row), model, int(i), int(j)))
theirs = set()
for line in Path("classical/rank2-uniform/part5_certificates.txt").read_text().splitlines():
    if not line[:1].isdigit():
        continue
    row, rest = line.split(" ", 1)
    cert = literal_eval(rest)
    for model in ("bad-two", "bad-flex", "good-square", "good-nonsquare"):
        for (i, j), _ in cert[model]:
            theirs.add((int(row), model, i, j))
print(f"referee footprints {len(mine)}, author's certificate footprints {len(theirs)}, "
      f"only mine {sorted(mine - theirs)}, only theirs {sorted(theirs - mine)}")
assert mine == theirs
