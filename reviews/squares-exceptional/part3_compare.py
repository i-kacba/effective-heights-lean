#!/usr/bin/env python3
"""Compare per-orbit bounds of the author's boundary_sections.out with part3_orbits.py.

    nice -n 19 python3 -I part3_compare.py ../../squares/exceptional/boundary_sections.out
"""
import json
import sys
from fractions import Fraction as Fr
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import io
import contextlib

spec = spec_from_file_location("orb", Path(__file__).with_name("part3_orbits.py"))
mod = module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(mod)
mine = {}
for a, b in mod.orbits:
    w = mod.best_witness(a, b)
    mine[(a, b)] = None if w is None else 2 * w[0] + 1
theirs = {}
for line in open(sys.argv[1]):
    d = json.loads(line)
    if "a" not in d:
        continue
    key = (tuple(d["a"]), tuple(d["b"]))
    theirs[key] = Fr(d["log_e_over_log_2"]) if "log_e_over_log_2" in d else None


def canon(a, b):
    ra = min(a, a[::-1]); rb = min(b, b[::-1])
    return tuple(sorted((ra, rb)))


m2 = {canon(*k): v for k, v in mine.items()}
t2 = {canon(*k): v for k, v in theirs.items()}
print("orbits: mine", len(m2), "author", len(t2), "same keys:", set(m2) == set(t2))
diff = [k for k in m2 if m2[k] != t2.get(k)]
print("orbits with a different certified bound:", len(diff), diff[:5])
