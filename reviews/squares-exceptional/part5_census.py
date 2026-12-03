#!/usr/bin/env python3
"""Independent direct census of low-genus root curves over plane lines and smooth conics (PART5 §3).

    nice -n 19 python3 part5_census.py lines            > part5_census_lines.out
    nice -n 19 python3 part5_census.py conics SINGULAR [START STEP] > part5_census_conics_START.out

Written from the definitions; shares no code with root_genus.py / root_conic_*.py.

Setting.  Cell forms L_ij = r + i t + j z, (i,j) in {-1,0,1}^2; L_00 = r.  Over an integral plane curve B
not contained in a cell line, the nine-root cover adjoins sqrt(L_ij/r).  On B^nu = P^1 the square class of
a function is its divisor mod 2, so the cover of a line or a smooth conic has
    b = number of points of B where some cell form has odd intersection multiplicity,
    rank = F2-rank of the parity vectors of the eight ratios, n = 2^rank,
    genus = 1 - n + n b / 4  (Riemann-Hurwitz, inertia 2 at each branch point),  components = 256/n.
Low genus (<= 1) is equivalent to b <= 4.

Lines: every line through two crossings, plus the nine cell lines (there the root of the vanishing
form is forgotten).  A line through at most one crossing meets the nine forms in >= 9 - 2 = 7 points.

Conics: for a smooth conic C let T = cell lines tangent to C, Q = crossings on C.  Then exactly
    b = |Q| + sum_{L not in T} (2 - |L cap Q|),
because a non-tangent line meets C in two distinct points, transversally, and a point of C on two cell
lines is a crossing.  We enumerate ALL pairs (T, Q) with |Q| <= 4 and this count <= 4 (no symmetry
reduction, no rank screen, no tangency-concurrence rule) and hand every pair to Singular: the ideal of
conic coefficients through Q and tangent (adj(M) evaluated on the line) to every line of T, saturated by
det(M).  Every low-genus smooth conic satisfies the system of its own exact (T, Q); so if every
saturated ideal defines the empty projective set, no smooth conic has a low-genus root cover.
"""
import subprocess
import sys
from fractions import Fraction
from itertools import combinations, product

CELLS = [(1, i, j) for i, j in product((-1, 0, 1), repeat=2)]


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


def norm(v):
    v = [Fraction(c) for c in v]
    k = next(c for c in v if c != 0)
    return tuple(c / k for c in v)


def crossings():
    pts = {}
    for a, b in combinations(range(9), 2):
        P = norm(cross(CELLS[a], CELLS[b]))
        pts.setdefault(P, set()).update((a, b))
    for P, s in pts.items():
        s.update(k for k in range(9) if sum(c*p for c, p in zip(CELLS[k], P)) == 0)
    return pts


def f2_rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                break
    return len(basis)


def line_cover(line, skip=None):
    forms = [k for k in range(9) if k != skip]
    points = [norm(cross(line, CELLS[k])) for k in forms]
    distinct = sorted(set(points))
    idx = {P: n for n, P in enumerate(distinct)}
    base = forms[0]
    vectors = [(1 << idx[points[n]]) ^ (1 << idx[points[0]]) for n in range(1, len(forms))]
    b = len(distinct)
    rank = f2_rank(vectors)
    n = 2**rank
    genus = Fraction(4 - 4*n + n*b, 4)
    total = 2**(len(forms) - 1)
    return dict(b=b, rank=rank, genus=genus, components=total // n, root_degree=Fraction(n, 2))


def lines():
    pts = crossings()
    mult = sorted(len(s) for s in pts.values())
    print(f"crossings: {len(pts)}; lines through them: {mult.count(2)} double, {mult.count(3)} triple, "
          f"max {max(mult)}")
    cell = {norm(c) for c in CELLS}
    through = {}
    for P, Q in combinations(sorted(pts), 2):
        through.setdefault(norm(cross(P, Q)), set()).update((P, Q))
    noncell = sorted(set(through) - cell)
    print(f"lines through two crossings: {len(through)}, of which non-cell: {len(noncell)}")
    table = {}
    for L in noncell:
        d = line_cover(L)
        key = (d["b"], d["genus"], d["components"], d["root_degree"])
        table.setdefault(key, []).append(L)
    for (b, g, comp, deg), Ls in sorted(table.items()):
        show = ", ".join("[" + ":".join(str(c) for c in L) + "]" for L in Ls[:6])
        print(f"  b={b} genus={g} components={comp} root degree={deg}: {len(Ls)} lines, e.g. {show}")
    low = [L for L in noncell if line_cover(L)["b"] <= 4]
    print("non-cell lines with b <= 4 (genus <= 1):", low)
    for k, L in enumerate(CELLS):
        d = line_cover(L, skip=k)
        print(f"  cell line L{L[1:]}: b={d['b']} genus={d['genus']} components={d['components']} "
              f"root degree={d['root_degree']}")


def conic_systems():
    pts = crossings()
    plist = sorted(pts)
    on = [{P for P in plist if k in pts[P]} for k in range(9)]
    systems = []
    for qsize in range(0, 5):
        for Q in combinations(plist, qsize):
            Qs = set(Q)
            meet = [len(on[k] & Qs) for k in range(9)]
            for tmask in range(512):
                T = [k for k in range(9) if tmask >> k & 1]
                b = qsize + sum(2 - meet[k] for k in range(9) if not tmask >> k & 1)
                if b <= 4 and all(meet[k] <= 2 for k in range(9)):
                    systems.append((Q, T, b))
    return systems


SINGULAR_HEAD = r"""
LIB "elim.lib";
option(redSB);
ring R = 0, (a,b,c,d,e,f), dp;
// conic a r^2 + b r t + c r z + d t^2 + e t z + f z^2, matrix [[2a,b,c],[b,2d,e],[c,e,2f]] and its adjugate
poly A00 = 4*d*f - e^2; poly A11 = 4*a*f - c^2; poly A22 = 4*a*d - b^2;
poly A01 = c*e - 2*b*f; poly A02 = b*e - 2*c*d; poly A12 = b*c - 2*a*e;
poly D = 8*a*d*f - 2*a*e^2 - 2*b^2*f + 2*b*c*e - 2*c^2*d;
int nonempty = 0;
"""


def tangent(l):
    l0, l1, l2 = l
    return (f"({l0*l0})*A00 + ({l1*l1})*A11 + ({l2*l2})*A22 + ({2*l0*l1})*A01 + ({2*l0*l2})*A02"
            f" + ({2*l1*l2})*A12")


def through(P):
    p0, p1, p2 = P
    return (f"({p0*p0})*a + ({p0*p1})*b + ({p0*p2})*c + ({p1*p1})*d + ({p1*p2})*e + ({p2*p2})*f")


def singular_script(systems):
    out = [SINGULAR_HEAD]
    for n, (Q, T, b) in enumerate(systems):
        gens = [through(P) for P in Q] + [tangent(CELLS[k]) for k in T]
        if not gens:
            gens = ["0"]
        out.append(f"ideal I = {', '.join(gens)};")
        out.append("ideal J = sat(I, D);")
        out.append("int dd = dim(std(J));")
        out.append(f'if (dd > 0) {{ nonempty++; "system {n} nonempty, affine dimension", dd; J; }}')
        out.append("kill I, J, dd;")
    out.append('"systems checked:", ' + str(len(systems)) + ';')
    out.append('"systems with a nondegenerate conic:", nonempty;')
    out.append("quit;")
    return "\n".join(out)


def controls(singular):
    """Positive and negative controls of the solver: expected nonempty, nonempty, empty, nonempty."""
    pts = sorted(crossings())
    P = [p for p in pts if p[0] != 0][:4]
    fake = [(tuple(P), [], 0),            # pencil through four points: affine dimension 2
            ((), [0, 1, 5, 6, 8], 0),     # five tangents, no three concurrent: one conic
            ((), [0, 1, 5, 6, 8, 2], 0),  # six tangents: none
            (tuple(P[:2]), [0, 1, 5], 0)] # two points and three tangents: finitely many
    res = subprocess.run([singular, "-q"], input=singular_script(fake), capture_output=True, text=True)
    lines_ = [l for l in res.stdout.splitlines() if not l.startswith("J[")]
    print("controls (expect systems 0,1,3 nonempty; 2 empty):", " | ".join(lines_))


def conics(singular, start=0, step=1):
    controls(singular)
    systems = conic_systems()[start::step]
    from collections import Counter
    print(f"(T,Q) pairs with |Q| <= 4, b-count <= 4 in this slice [{start}::{step}]: {len(systems)}")
    print("  by (|Q|, |T|):", dict(sorted(Counter((len(Q), len(T)) for Q, T, _ in systems).items())))
    script = singular_script(systems)
    res = subprocess.run([singular, "-q"], input=script, capture_output=True, text=True)
    print(res.stdout)
    if res.returncode or res.stderr.strip():
        print("SINGULAR STDERR:", res.stderr[:2000])


if __name__ == "__main__":
    if sys.argv[1] == "lines":
        lines()
    else:
        conics(sys.argv[2], *map(int, sys.argv[3:5]))
