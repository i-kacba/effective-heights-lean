#!/usr/bin/env python3
"""Two small checks for PART4 (standard library):
1. the per-B distribution of the best bounds on the original 393 orbits (PART4 section 1, weighted line);
2. the remark that the weight-(1,1) construction has no solution with loads in (1/6)Z for any of the 72.
    nice -n 19 python3 -I part4_extra.py ../../squares/exceptional/weighted_boundary.out
"""
import io, contextlib, sys, json
from collections import Counter
from fractions import Fraction as Fr
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
spec = spec_from_file_location("p4", Path(__file__).with_name("part4_checks.py"))
m = module_from_spec(spec)
sys.argv = [sys.argv[0], sys.argv[1]]
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(m)
dist = Counter(m.B_best[k] for k in m.orig393)
print("weighted-line distribution on the original 393:", sorted(dist.items()))
claimed = [(0,3),(3,12),(4,23),(5,54),(6,50),(7,46),(8,30),(9,58),(10,26),(11,9),(12,12),(13,14),(14,6),
           (16,6),(17,2),(18,3),(19,12),(21,6),(22,6),(24,9),(25,6)]
print("   equals the list printed in PART4:", sorted(dist.items()) == claimed)
def feasible_sixths(a, b):
    cr = m.cr
    A = [Fr(v*v - 1) for v in a]; B = [Fr(v*v - 1) for v in b]
    T = sum(A) + sum(B)
    for X in range(6*cr(b), 6*int(T) + 1):
        x = Fr(X, 6)
        for Y in range(6*cr(a), 6*int(T) + 1):
            y = Fr(Y, 6)
            p = T - x - y
            if p < 0:
                break
            if sum(max(0, v - x) for v in A) <= p and sum(max(0, v - y) for v in B) <= p:
                return True
    return False
seventy2 = [k for k in m.Ho if m.Ho[k] is None]
print("72 originally failing orbits:", len(seventy2), " feasible with loads in (1/6)Z:",
      sum(feasible_sixths(*k) for k in seventy2))
