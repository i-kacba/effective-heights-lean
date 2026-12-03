#!/usr/bin/env python3
"""Compare this folder's independent quartic enumerations with PART6's lists.

    python3 part6_quartic_compare.py > part6_quartic_compare.out      (sympy)

Pure case: union of the irreducible quartics found in part6_pure_quartics_{0..3}.out must equal the set
of images, under the eight plane symmetries, of the five equations of quartic_linear_verify.out; the
orbit-representative counts must add up to the author's 131,976 and 96,168.  Omission cases: the set of
irreducible quartics in part6_omit_quartics_K.out, up to the symmetries preserving the kept lines, must
equal the author's quartic_reconstruct_K.out list, and the families are listed side by side.
"""
import json
from collections import Counter
from itertools import product
from pathlib import Path

import sympy as sp

r, t, z = sp.symbols("r t z")
AUTHOR = Path(__file__).resolve().parents[2] / "squares" / "exceptional"
CELLS = [(i, j) for i, j in product((-1, 0, 1), repeat=2)]


def monic(F):
    P = sp.Poly(sp.expand(F), r, t, z)
    return sp.expand(P.as_expr() / P.coeff_monomial(r**4)) if P.coeff_monomial(r**4) else None


def images(F, kept=None):
    out = set()
    for swap, st, sz in product((False, True), (1, -1), (1, -1)):
        if kept is not None:
            perm = {CELLS.index((i, j)): CELLS.index((st*(j if swap else i), sz*(i if swap else j)))
                    for i, j in CELLS}
            if {perm[k] for k in kept} != set(kept):
                continue
        G = F.subs({t: st*(z if swap else t), z: sz*(t if swap else z)}, simultaneous=True)
        out.add(sp.sstr(monic(G)))
    return out


def load(name):
    for line in (Path(__file__).parent / name).read_text().splitlines():
        if line.startswith("{"):
            yield json.loads(line)


def main():
    counts, found = Counter(), set()
    for k in range(4):
        for d in load(f"part6_pure_quartics_{k}.out"):
            counts.update(d["counts"])
            found.update(d["irreducible_quartics"])
            assert not d["families"]
    author = [sp.sympify(json.loads(l)["equation"], locals={"r": r, "t": t, "z": z})
              for l in (AUTHOR / "quartic_linear_verify.out").read_text().splitlines()]
    expected = set().union(*(images(F) for F in author))
    found = {sp.sstr(monic(sp.sympify(s, locals={"r": r, "t": t, "z": z}))) for s in found}
    print("pure: orbit representatives", counts["orbit representatives"],
          "of which full value rank", counts["orbit representatives with full value rank"],
          "(author: 131976, 96168)")
    print("pure: all classes with full value rank", counts["full value rank"])
    print("pure: distinct irreducible quartics found", len(found), "= images of the author's five:",
          found == expected, "(images:", len(expected), ")")
    print("pure: leaf dimensions", {k: v for k, v in counts.items() if k.startswith("leaves")})
    for omit in (0, 1, 4):
        try:
            (d,) = list(load(f"part6_omit_quartics_{omit}.out"))
        except (FileNotFoundError, ValueError):
            print(f"omit {omit}: no output")
            continue
        kept = [k for k in range(9) if k != omit]
        # the author's canonical forms are taken under all eight symmetries (quartic_linear_verify.canonical),
        # so compare orbits under the full group: that identifies the four corners (or sides) with each other
        mine = set().union(*(images(sp.sympify(s, locals={"r": r, "t": t, "z": z}))
                             for s in d["irreducible_quartics"]))
        theirs = [sp.sympify(json.loads(l)["equation"], locals={"r": r, "t": t, "z": z})
                  for l in (AUTHOR / f"quartic_reconstruct_{omit}.out").read_text().splitlines()
                  if '"equation"' in l]
        theirs_all = set().union(*(images(F) for F in theirs))
        print(f"omit {omit}: orbit representatives {d['counts']['orbit representatives']}, "
              f"irreducible quartics {len(mine)}, author's list up to symmetry {len(theirs)} "
              f"(all images {len(theirs_all)}), equal: {mine == theirs_all}")
        if mine != theirs_all:
            print("   only mine:", sorted(mine - theirs_all)[:5])
            print("   only author's:", sorted(theirs_all - mine)[:5])
        print(f"   families with irreducible generic member: {len(d['families'])}")
        for f in d["families"]:
            print("     ", f[:300])


if __name__ == "__main__":
    main()
