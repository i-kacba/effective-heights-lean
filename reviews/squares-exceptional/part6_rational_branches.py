#!/usr/bin/env python3
"""Branch places of the nine-root cover over the two rational eight-line quartics (PART6 §2).

    nice -n 19 python3 part6_rational_branches.py SINGULAR > part6_rational_branches.out    (sympy)

Uses this folder's Hamburger-Noether code (part5_branches.py): every place over a crossing and every
odd contact elsewhere on a cell line.  A root component over a rational base has genus 1 - n + n b / 4,
so b >= 5 forces genus 1 + n(b - 4)/4 >= 2 for every Kummer rank with n >= 2 (n = 1 needs b = 0).
"""
import json
import subprocess
import sys

import sympy as sp

import part5_branches as PB

r, t, z = sp.symbols("r t z")
QUARTICS = {
    "corner omission": "3*r**4 - 10*r**2*t**2 - 10*r**2*t*z - 10*r**2*z**2 - 8*r*t**3 - 12*r*t**2*z + 12*r*t*z**2"
                       " + 8*r*z**3 - t**4 - 2*t**3*z - 3*t**2*z**2 - 2*t*z**3 - z**4",
    "centre omission": "4*r**4 - 8*r**2*t**2 - 3*r**2*z**2 + 4*t**4 + 12*t**2*z**2",
}


def main(singular):
    for name, s in QUARTICS.items():
        F = sp.sympify(s, locals={"r": r, "t": t, "z": z})
        script, _ = PB.singular_script(F, None)
        res = subprocess.run([singular, "-q"], input=script, capture_output=True, text=True, timeout=1800)
        genus, branch, detail = None, 0, []
        for line in res.stdout.splitlines():
            if line.startswith("GENUS"):
                genus = int(line.split()[-1])
            if line.startswith("POINT"):
                head, *brs = line.split(" | ")
                for br in brs:
                    contacts = br.split("contacts")[1].split()
                    assert not any(c.endswith("?") for c in contacts)
                    branch += any(int(c) % 2 for c in contacts)
                detail.append(line)
        odd, sing = PB.noncrossing(F)
        print(json.dumps({"quartic": name, "plane_genus": genus, "branch_places_at_crossings": branch,
                          "odd_smooth_noncrossing_places": odd,
                          "singular_noncrossing_points": [e[:3] for e in sing],
                          "b_at_least": branch + odd}))
        for line in detail:
            print("   ", line)


if __name__ == "__main__":
    main(sys.argv[1])
