"""Referee's check of PART3 section 5: images of the 43-adic physical discs on the sextic chart.

Genuine 43-adic boards (not residues): a point of the referee's plane factor F_c(d,s) (m = 1) is
Hensel-lifted in each physical disc, the nine cells are 43-adic squares, the marks on
E_D : y^2 = x^3 - D^2 x (D = d) get ordinates = products of cell roots, and every sign pattern is
tested exactly (3Q = S - R and 2Q = R - T' to the working precision) after Q = S + T' - 2R.
Then t = D^2/x(Q)^2, u = x(R)/x(Q) are reduced mod 43, and F_b(t,u) is checked to vanish
43-adically (the point really lies on the genus-25 model).  Several lifts per disc.
Usage: python3 -B part3_discs_ref.py
"""

from itertools import product
from pathlib import Path
import sys

from cypari2 import Pari

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plane import multiples, plane
from part3_hw import model

pari = Pari()
pari.default("nbthreads", 1)
p, PREC = 43, 30


def padic(x):
    return pari(x) + pari(f"O({p}^{PREC})")


def F_eval(terms, d, s):
    return sum(c*d**i*s**j for (i, j), c in terms.items())


def lift_point(terms, fixed, value, residue):
    """solve F(fixed coordinate = value) = 0 for the other coordinate near residue."""
    X = pari("X")
    if fixed == "d":
        poly = sum(c*pari(value)**i*X**j for (i, j), c in terms.items())
    else:
        poly = sum(c*X**i*pari(value)**j for (i, j), c in terms.items())
    roots = pari.polrootspadic(poly, p, PREC)
    sel = [r for r in roots if int(pari.lift(pari.Mod(pari.truncate(r), p))) == residue % p]
    assert len(sel) == 1, (fixed, value, residue, len(sel))
    return sel[0]


def sqrt_p(a):
    r = pari.sqrt(a)
    assert pari.valuation(r**2 - a, p) >= PREC - 2
    return r


def images(b, d, s):
    # positions (first, second, third) = (R+3Q, R, R-2Q)
    order = (-1, 1, 0) if b == -2 else (-1, 0, 1)
    D = d
    E = pari.ellinit([-D**2, 0])
    cellroot = {}
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            c = padic(1) + i*s + j*d
            assert pari.valuation(c, p) == 0, "cells are units in these discs"
            cellroot[(i, j)] = sqrt_p(c)
    marks = {i: (padic(1) + i*s, cellroot[(i, -1)]*cellroot[(i, 0)]*cellroot[(i, 1)]) for i in (-1, 0, 1)}
    for i, (x, y) in marks.items():
        assert pari.valuation(y**2 - (x**3 - D**2*x), p) >= PREC - 3
    found = set()
    for signs in product((1, -1), repeat=3):
        S, R, T = [[marks[i][0], e*marks[i][1]] for i, e in zip(order, signs)]
        Q = E.elladd(E.elladd(S, T), E.ellmul(R, -2))
        lhs3, rhs3 = E.ellmul(Q, 3), E.elladd(S, E.ellneg(R))
        lhs2, rhs2 = E.ellmul(Q, 2), E.elladd(R, E.ellneg(T))
        ok = all(pari.valuation(a - b_, p) >= 8 for a, b_ in zip(list(lhs3) + list(lhs2), list(rhs3) + list(rhs2)))
        if not ok:
            continue
        xq = Q[0]
        tt = D**2/xq**2
        uu = R[0]/xq
        found.add((int(pari.lift(pari.Mod(pari.truncate(tt), p))) if pari.valuation(tt, p) >= 0 else None,
                   int(pari.lift(pari.Mod(pari.truncate(uu), p))) if pari.valuation(uu, p) >= 0 else None,
                   tt, uu))
    return found


def main():
    mult = multiples(5)
    plane_terms = {}
    for prof in ((2, 3, 5), (2, 5, 3)):
        _, fac = plane(prof, mult).factor()
        f, = [g for g, e in fac if g.total_degree() > 1]
        plane_terms[prof] = {(int(i), int(j)): int(c) for (i, j), c in f.terms()}
    U = {-2: model(-2), 1: model(1)}
    cases = [((2, 3, 5), -2, "d", [43, 5*43, 7*43], 3),          # disc (d,s) = (0,3)
             ((2, 5, 3), 1, "s", [20, 20 + 43, 20 + 9*43], 20),    # disc (20,20): solve d near 20
             ((2, 5, 3), 1, "s", [20, 20 + 2*43, 20 + 11*43], 23)]  # disc (23,20)
    for prof, b, fixed, values, residue in cases:
        res = set()
        for val in values:
            other = lift_point(plane_terms[prof], fixed, val, residue)
            d, s = (padic(val), other) if fixed == "d" else (other, padic(val))
            for t0, u0, tt, uu in images(b, d, s):
                # the image lies on the referee's sextic model F_b(t,u) = 0
                vF = pari.valuation(sum(c*tt**i*uu**j for (i, j), c in U[b].items()), p)
                res.add((t0, u0, vF >= 10))
        print(f"profile {prof}, board disc with {fixed} in {values} (other coordinate ~ {residue}):"
              f" images (t,u) mod 43 and on-model test: {sorted(res)}", flush=True)


if __name__ == "__main__":
    main()
