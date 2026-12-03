#!/usr/bin/env python3
"""Assemble the PART5 §4 table from this folder's independent outputs and compare with PART5.

    python3 part5_profile_table.py > part5_profile_table.out

Inputs: part5_branches_*.out (degree, base genus, branch places b), part5_profiles_rank_*.out (Kummer rank
at two primes).  Root genus by Riemann-Hurwitz g = 1 + n (g_B - 1) + n b / 4 with n = 2^rank; components
256 / n; root degree n * deg / 2.
"""
import glob
import json

PART5 = {  # profile: (plane degree, base genus, relative degree, b, components, root degree, root genus)
    "012": (4, 0, 32, 15, 8, 64, 89), "021": (4, 0, 32, 15, 8, 64, 89), "102": (4, 0, 32, 15, 8, 64, 89),
    "111": (4, 1, 8, 4, 32, 16, 9), "112": (9, 4, 16, 9, 16, 72, 85), "121": (8, 3, 16, 6, 16, 64, 57),
    "122": (16, 9, 16, 12, 16, 128, 177), "212": (16, 9, 16, 12, 16, 128, 177),
    "123": (25, 16, 16, 9, 16, 200, 277), "132": (25, 16, 16, 9, 16, 200, 277),
    "213": (25, 16, 16, 9, 16, 200, 277),
}

geo = {}
for f in glob.glob("part5_branches*.out"):
    for line in open(f):
        if line.startswith("{"):
            d = json.loads(line)
            key = "".join(map(str, d["profile"]))
            b = d.get("b", d["branch_places_at_crossings"] + d["odd_smooth_noncrossing_places"])
            if d["singular_noncrossing_points_on_cell_lines"] and "b" not in d:
                continue            # superseded by a run that analysed the non-crossing singular points
            geo[key] = (d["degree"], d["base_genus"], b)
ranks = {}
for f in glob.glob("part5_profiles_rank_*.out"):
    rs = {json.loads(l)["rank"] for l in open(f) if l.startswith("{")}
    assert len(rs) == 1, f
    ranks[f.split("_")[-1][:3]] = rs.pop()
print("profile | deg | g_B | n | b | comps | root deg | root genus | agrees with PART5")
for key in PART5:
    deg, gB, b = geo[key]
    n = 2**ranks[key]
    genus = 1 + n*(gB - 1) + n*b//4
    assert n*b % 4 == 0
    row = (deg, gB, n, b, 256 // n, n*deg // 2, genus)
    print(f"{key} | {deg} | {gB} | {n} | {b} | {256 // n} | {n*deg // 2} | {genus} | {row == PART5[key]}")
