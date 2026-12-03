#!/usr/bin/env python3
"""Zero contact patterns of PART6 §1 (mixed blocks), checked on this folder's own quartic lists.

    python3 part6_zero_patterns.py > part6_zero_patterns.out      (sympy)

A zero pattern needs eight or nine square cell restrictions AND square restrictions to both step-zero
lines t = 0 and z = 0.  Every quartic with eight or nine square cell restrictions is in the lists of
part6_pure_quartics_*.out / part6_omit_quartics_*.out (isolated quartics, all images under the plane
symmetries) or in a one-parameter family.  We test both step restrictions for each isolated quartic
(square over Q-bar <=> every square-free factor has even multiplicity) and solve the square conditions
on the families' parameter.
"""
import json
from pathlib import Path

import sympy as sp

r, t, z, l0, l1, p = sp.symbols("r t z l0 l1 p")
LOC = {"r": r, "t": t, "z": z, "l0": l0, "l1": l1}


def is_square(G, x, y):
    if G == 0:
        return True
    return all(e % 2 == 0 for _, e in sp.sqf_list(sp.Poly(G, x, y))[1])


def exact_square(G, x, y):
    """Exact square test of a binary quartic with algebraic-number coefficients."""
    P = sp.Poly(sp.expand(G), x, y)
    A, B, C, D, E = (sp.simplify(P.coeff_monomial(x**(4 - j) * y**j)) for j in range(5))
    if sp.simplify(A) != 0:
        return sp.simplify(8*A*A*D - B*(4*A*C - B*B)) == 0 and sp.simplify(64*A**3*E - (4*A*C - B*B)**2) == 0
    return sp.simplify(B) == 0 and sp.simplify(D*D - 4*C*E) == 0


def square_conditions(F):
    """Parameters p (roots of explicit polynomials) at which both step restrictions are squares."""
    from functools import reduce
    candidates = set()
    for G, (x, y) in ((F.subs(t, 0), (r, z)), (F.subs(z, 0), (r, t))):
        P = sp.Poly(G, x, y)
        A, B, C, D, E = (P.coeff_monomial(x**(4 - j) * y**j) for j in range(5))
        eqs = [sp.expand(8*A*A*D - B*(4*A*C - B*B)), sp.expand(64*A**3*E - (4*A*C - B*B)**2), sp.expand(A)]
        for e in eqs:
            if e != 0 and sp.Poly(e, p).degree() > 0:
                candidates |= set(sp.solve(e, p))
    good = []
    for c in candidates:
        Fc = sp.expand(F.subs(p, c))
        if exact_square(Fc.subs(t, 0), r, z) and exact_square(Fc.subs(z, 0), r, t):
            good.append(str(c))
    return sorted(good)


def main():
    here = Path(__file__).parent
    isolated, families = set(), set()
    for name in [f"part6_pure_quartics_{k}.out" for k in range(4)] + \
                [f"part6_omit_quartics_{k}.out" for k in (0, 1, 4)]:
        path = here / name
        if not path.exists() or not path.read_text().startswith("{"):
            print(json.dumps({"missing": name}))
            continue
        for line in path.read_text().splitlines():
            if line.startswith("{"):
                d = json.loads(line)
                isolated |= set(d["irreducible_quartics"])
                families |= set(d["families"])
    passing = []
    for s in sorted(isolated):
        F = sp.sympify(s, locals=LOC)
        if is_square(F.subs(t, 0), r, z) and is_square(F.subs(z, 0), r, t):
            passing.append(s)
    print(json.dumps({"isolated quartics tested (all images)": len(isolated),
                      "with both step restrictions square": passing}))
    for fam in sorted(families):
        F = sp.expand(sp.sympify(fam, locals=LOC).subs({l0: 1, l1: p}))
        inf = sp.expand(sp.sympify(fam, locals=LOC).subs({l0: 0, l1: 1}))
        print(json.dumps({"family": fam[:100] + "...",
                          "parameters with both step restrictions square": square_conditions(F),
                          "p = oo passes": exact_square(inf.subs(t, 0), r, z) and exact_square(inf.subs(z, 0), r, t)}))


if __name__ == "__main__":
    main()
