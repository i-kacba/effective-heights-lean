#!/usr/bin/env python3
"""Independent direct census of low-genus root lifts over singular plane cubics (PART6 §2, degree 3).

    nice -n 19 python3 part6_cubic_census.py SINGULAR > part6_cubic_census.out

Shares no code with root_cubic_contacts.py / root_cubic_elimination.py / cubic_incidence.py.

Reduction (re-derived in REVIEW-PART6.md §3).  A singular integral cubic B has genus 0; a root
component has genus <= 1 iff b <= 4 branch places, a place being a branch place iff some cell line has
odd valuation there.  Each cell line meets B with total multiplicity 3, so it has an odd number of odd
places; at most three cell lines pass through a point, so with b <= 4 there is at most one place whose
odd set is a single line, and all other branch places have odd sets of size >= 2.  Such a place lies
over a crossing P and is a smooth branch (a cuspidal branch is odd only on its tangent): either all
lines through P are transverse (contact >= 1; a flex tangent of contact 3 is included), or, at a triple
crossing, exactly one line is tangent with contact 2.  Two recorded places over the same point make it a
node.  We enumerate every multiset of 3 or 4 recorded places with
  - at most two places over a point, and at most one such point;
  - every line odd an odd number of times among the recorded places, except at most one line when
    three places are recorded (the line carrying the possible single-line place);
  - per line, sum of lower contact bounds <= 3,
with no symmetry reduction, and for each the necessary conditions on the 10 cubic coefficients:
  - F(P) = 0; contact >= 2 along a tangent cell line; F singular at a node;
  - on every line odd exactly once with recorded contact 1, the residual binary quadratic is a square;
then Singular saturates by "F vanishes on L" for the nine cell lines and the two step-zero lines (whole
ideal, not its first generator) and decides emptiness.
"""
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product

CELLS = [(1, i, j) for i, j in product((-1, 0, 1), repeat=2)]
STEPS = [(0, 1, 0), (0, 0, 1)]
MONS = [(a, b, 3 - a - b) for a in range(3, -1, -1) for b in range(3 - a, -1, -1)]


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


def norm(v):
    v = [Fraction(c) for c in v]
    g = next(c for c in v if c)
    return tuple(c / g for c in v)


def crossings():
    pts = {}
    for a, b in combinations(range(9), 2):
        pts.setdefault(norm(cross(CELLS[a], CELLS[b])), set()).update((a, b))
    return {P: tuple(sorted(s)) for P, s in pts.items()}


def place_options(pts):
    """(P, odd set, tangent line or None) for a smooth recorded branch at a crossing."""
    out = []
    for P, ls in pts.items():
        out.append((P, ls, None))
        if len(ls) == 3:
            for tline in ls:
                out.append((P, tuple(l for l in ls if l != tline), tline))
    return out


def admissible(places, pts):
    at = Counter(P for P, _, _ in places)
    if max(at.values()) > 2 or sum(v == 2 for v in at.values()) > 1:
        return False
    odd = Counter(l for _, O, _ in places for l in O)
    even_lines = [l for l in range(9) if odd[l] % 2 == 0]
    if len(places) == 4 and even_lines:
        return False
    if len(places) == 3 and len(even_lines) > 1:
        return False
    low = Counter()
    for P, O, tl in places:
        for l in pts[P]:
            low[l] += 1 if l in O else 2
    return max(low.values()) <= 3


def taylor(P, D, k):
    """Coefficient of s^k in F(P + s D), as a row over the cubic monomials."""
    from math import comb
    row = []
    for e in MONS:
        # product over coordinates of (P_c + s D_c)^e_c, coefficient of s^k
        total = Fraction(0)
        for k0 in range(e[0] + 1):
            for k1 in range(e[1] + 1):
                k2 = k - k0 - k1
                if 0 <= k2 <= e[2]:
                    total += (comb(e[0], k0)*P[0]**(e[0] - k0)*D[0]**k0 *
                              comb(e[1], k1)*P[1]**(e[1] - k1)*D[1]**k1 *
                              comb(e[2], k2)*P[2]**(e[2] - k2)*D[2]**k2)
        row.append(total)
    return row


def direction(line, P):
    for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        D = cross(line, e)
        if any(D) and any(cross(D, P)):
            return norm(D)
    raise ValueError


def gradient_rows(P):
    rows = []
    for c in range(3):
        row = []
        for e in MONS:
            if e[c] == 0:
                row.append(Fraction(0))
                continue
            val = Fraction(e[c])
            for d in range(3):
                val *= P[d]**(e[d] - (d == c))
            row.append(val)
        rows.append(row)
    return rows


def poly(row):
    names = "abcdefghij"
    terms = [f"({c})*{n}" for c, n in zip(row, names) if c]
    return "+".join(terms) or "0"


def system(places, pts):
    lin, quad = [], []
    at = Counter(P for P, _, _ in places)
    odd = Counter(l for _, O, _ in places for l in O)
    for P in at:
        lin.append(taylor(P, (1, 0, 0) if P != (1, 0, 0) else (0, 1, 0), 0))   # F(P) = 0
        if at[P] == 2:
            lin.extend(gradient_rows(P))
    for P, O, tl in places:
        if tl is not None:
            D = direction(CELLS[tl], P)
            lin.append(taylor(P, D, 1))
            if at[P] == 2:
                lin.append(taylor(P, D, 2))                                    # tangent to a node branch
    for l in range(9):
        recorded = [(P, O, tl) for P, O, tl in places if l in O]
        if odd[l] == 1 and len(recorded) == 1 and all(l not in pts[P] or l in O
                                                     for P, O, tl in places if P != recorded[0][0]):
            P = recorded[0][0]
            if at[P] != 1:
                continue
            D = direction(CELLS[l], P)
            a1, a2, a3 = (taylor(P, D, k) for k in (1, 2, 3))
            quad.append(f"({poly(a2)})^2-4*({poly(a1)})*({poly(a3)})")
    return lin, quad


HEAD = 'LIB "elim.lib"; option(redSB); ring R=0,(a,b,c,d,e,f,g,h,i,j),dp; int nonempty=0; ideal I;'


def singular_script(systems):
    lines_ = [HEAD]
    sat_lines = []
    for L in CELLS + STEPS:
        P = next(norm(cross(L, e)) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)) if any(cross(L, e)))
        D = direction(L, P)
        sat_lines.append("ideal(" + ",".join(poly(taylor(P, D, k)) for k in range(4)) + ")")
    for n, (lin, quad) in enumerate(systems):
        gens = [poly(r) for r in lin] + quad
        lines_.append(f"I={','.join(gens) or '0'};")
        for s in sat_lines:
            lines_.append(f"I=sat(I,{s});")
        lines_.append(f'if (dim(std(I))>0) {{ nonempty++; "system {n} nonempty"; }}')
    lines_.append(f'"systems checked: {len(systems)}"; "nonempty:", nonempty; quit;')
    return "\n".join(lines_)


def main(singular):
    pts = crossings()
    opts = place_options(pts)
    chosen = []
    for k in (3, 4):
        for places in combinations_with_replacement(opts, k):
            if admissible(places, pts):
                chosen.append(places)
    print("recorded-place assignments (no symmetry reduction):", len(chosen),
          dict(Counter(len(p) for p in chosen)))
    systems = [system(p, pts) for p in chosen]
    # controls: drop the residual-square conditions from the first five systems (expect some nonempty)
    controls = [(lin, []) for lin, _ in systems[:5]]
    for label, batch in (("controls without square conditions", controls), ("census", systems)):
        res = subprocess.run([singular, "-q"], input=singular_script(batch), capture_output=True, text=True)
        print(label + ":", " | ".join(l for l in res.stdout.splitlines() if l.strip())[-400:])
        if res.stderr.strip():
            print("STDERR", res.stderr[:500])


if __name__ == "__main__":
    main(sys.argv[1])
