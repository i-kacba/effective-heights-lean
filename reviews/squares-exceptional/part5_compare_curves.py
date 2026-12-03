#!/usr/bin/env python3
"""Compare the base curves derived here (part5_profiles_equations.out) with the sibling's curves.py.

    nice -n 19 python3 -B part5_compare_curves.py > part5_compare_curves.out   (sympy, flint, cypari2)

curves.py works in d = z/r, s = t/r; we homogenize its non-boundary factors and test equality up to a
constant with our factor of the same profile."""
import json
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "squares" / "effective"))
from curves import boundary_factor, components   # noqa: E402

r, t, z = sp.symbols("r t z")
mine = {}
import itertools
for line in itertools.chain(open("part5_profiles_equations.out"), open("part6_profiles_equations.out")):
    if line.startswith("{") and '"F"' in line:
        d = json.loads(line)
        mine[tuple(d["profile"])] = sp.Poly(sp.sympify(d["F"], locals={"r": r, "t": t, "z": z}), r, t, z)
for prof, F in mine.items():
    theirs = [f for f, _ in components(prof) if not boundary_factor(f)]
    same = []
    for f in theirs:
        deg = int(f.total_degree())
        G = sum(int(c) * z**int(i) * t**int(j) * r**(deg - int(i) - int(j)) for (i, j), c in f.terms())
        G = sp.Poly(sp.expand(G), r, t, z)
        same.append(G.total_degree() == F.total_degree() and
                    sp.Poly(sp.expand(G.as_expr() * F.LC() - F.as_expr() * G.LC()), r, t, z).is_zero)
    print(json.dumps({"profile": prof, "my_degree": F.total_degree(),
                      "sibling_factor_degrees": [int(f.total_degree()) for f in theirs],
                      "equal_up_to_constant": same}))
