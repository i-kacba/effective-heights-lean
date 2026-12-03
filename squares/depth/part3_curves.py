#!/usr/bin/env python3
"""The relation curve of a word and its three sides (squares/depth/PART3.md, section 1).

For a word c = (c_-, c_0, c_+) the boards with  c_- P_- + c_0 P_0 + c_+ P_+ = O  (for some choice of
the signs of the three ordinates) are the points (m : D : S) of a plane curve Gamma_c.  In the chart
m = 1, d = D/m, s = S/m it is the factor of largest degree of the Kummer relation built in
squares/effective/curves.py.  With W = c_-^2 + c_0^2 + c_+^2, signed sums C = c_0 +- c_- +- c_+ and
z the number of signed sums equal to zero, this script checks, by exact polynomial arithmetic:

  degree    deg Gamma_c = 2W - 2 - z
  side S=0  F(d, 0) = const * (d^2 - 1)^(2-z) * prod over the nonzero signed sums C of T_C(d),
            T_C(d) = d^deg * Psi_C(1/d), Psi_C the polynomial of degree (C^2 - 4)/2 (C even) whose roots
            are the abscissae of the points of E_1 of order dividing C and larger than 2;
            the missing degree 2 - z is the point m = S = 0
  side D=0  F(0, s) = const * (s - 1)^(2(c_-^2 - 1)) * (s + 1)^(2(c_+^2 - 1)) * k_c(s),
            s^z k_c(s) = ((c_0^2 (1 - s^2) - c_-^2 (1 + s) - c_+^2 (1 - s))^2 - 4 c_-^2 c_+^2 (1 - s^2));
            the missing degree 2(c_0^2 - 1) is the point m = D = 0
  side m=0  the form of top degree is const * d^u * s^(2-z) * G(d, s)^2 with G squarefree and
            c_0 odd:   u = 2(c_0^2 - 1),  deg G = c_-^2 + c_+^2 - 1
            c_0 even:  u = 2 c_0^2,       deg G = c_-^2 + c_+^2 - 2
            (the points of G are the boards with m = 0 on which (c_+ +- i c_-) P_+ = c_0 (0,0);
             the curve is tangent to the line m = 0 there, the local parameter being the root of m)

and prints the factor degrees of G over Q, and the integer constants A, B in
            F(d, 0) = A (d^2 - 1)^(2-z) prod T_C(d),      F(0, s) = B (s - 1)^(..) (s + 1)^(..) k_c(s)
with T_C and k_c made primitive.  F is even in d.  The progression word (1,2,1) is not a board word
(its zero phase has Delta = 0) and is left out.

Run from the repository root with a Python that has cypari2 and python-flint:
    python3 -B squares/depth/part3_curves.py                 # words up to (1,3,4): seconds
    python3 -B squares/depth/part3_curves.py --five          # adds (2,3,5) and (2,5,3): minutes
"""
from argparse import ArgumentParser
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "effective"))
import curves  # noqa: E402
from fractions import Fraction  # noqa: E402
from functools import reduce  # noqa: E402
from math import gcd  # noqa: E402

from flint import fmpq_poly, fmpz_poly  # noqa: E402

PARI = curves.PARI
E1 = curves.E


def zeros(c):
    a, b, e = c
    return sum(1 for em in (1, -1) for ep in (1, -1) if b + em * a + ep * e == 0)


def nonzero_sums(c):
    a, b, e = c
    return [abs(b + em * a + ep * e) for em in (1, -1) for ep in (1, -1) if b + em * a + ep * e != 0]


def main_factor(c):
    best = None
    for f, k in curves.components(tuple(c)):
        if best is None or f.total_degree() > best.total_degree():
            best = f
    return best


def univariate(f, var, other_value):
    """Restrict f(d, s) to the line other = other_value; return an fmpz_poly in var."""
    out = {}
    for (ed, es), coeff in f.to_dict().items():
        ev, eo = (ed, es) if var == "d" else (es, ed)
        if eo and other_value == 0:
            continue
        out[ev] = out.get(ev, 0) + int(coeff)
    n = max(out) if out else 0
    return fmpz_poly([out.get(i, 0) for i in range(n + 1)])


def torsion_poly(C):
    """T_C(d) = d^deg Psi_C(1/d) as an fmpz_poly (coefficients of Psi_C reversed), C >= 3."""
    psi = PARI.elldivpol(E1, C)
    if C % 2 == 0:
        psi = psi / PARI("4*(x^3-x)")
    co = [int(a) for a in PARI.Vec(psi)]          # leading coefficient first
    assert len(co) - 1 == ((C * C - 4) // 2 if C % 2 == 0 else (C * C - 1) // 2)
    return primitive(fmpz_poly(co))                # reversed polynomial: constant term = leading coefficient


def primitive(f):
    co = [int(x) for x in f.coeffs()]
    g = reduce(gcd, co)
    return fmpz_poly([x // g for x in co])


def constant(f, g):
    """The rational constant with f = constant * g."""
    return Fraction(int(f.coeffs()[-1]), int(g.coeffs()[-1]))


def proportional(f, g):
    """f = const * g for a nonzero rational constant?"""
    if f.degree() != g.degree():
        return False
    F, G = fmpq_poly(f), fmpq_poly(g)
    return F * G.leading_coefficient() == G * F.leading_coefficient()


def k_poly(c):
    a, b, e = c
    s = fmpz_poly([0, 1])
    one = fmpz_poly([1])
    q = (b * b * (one - s * s) - a * a * (one + s) - e * e * (one - s)) ** 2 - 4 * a * a * e * e * (one - s * s)
    z = zeros(c)
    co = [int(x) for x in q.coeffs()]
    assert all(x == 0 for x in co[:z]) and co[z] != 0
    return fmpz_poly(co[z:])


def check(c):
    t0 = time.time()
    a, b, e = c
    W, z = a * a + b * b + e * e, zeros(c)
    f = main_factor(c)
    n = f.total_degree()
    ok = [n == 2 * W - 2 - z]
    # even in d
    ok.append(all(ed % 2 == 0 for (ed, es) in f.to_dict()))
    # side S = 0
    fs = univariate(f, "d", 0)
    pred = fmpz_poly([-1, 0, 1]) ** (2 - z)
    for C in nonzero_sums(c):
        if C > 2:
            pred = pred * torsion_poly(C)
    ok.append(proportional(fs, pred) and fs.degree() == n - (2 - z))
    A = constant(fs, pred) if ok[-1] else None
    # side D = 0
    fd = univariate(f, "s", 0)
    k = primitive(k_poly(c))
    pred = fmpz_poly([-1, 1]) ** (2 * (a * a - 1)) * fmpz_poly([1, 1]) ** (2 * (e * e - 1)) * k
    ok.append(proportional(fd, pred) and fd.degree() == n - 2 * (b * b - 1))
    B = constant(fd, pred) if ok[-1] else None
    # side m = 0: top form, as a polynomial in d at s = 1
    top = {}
    for (ed, es), coeff in f.to_dict().items():
        if ed + es == n:
            top[ed] = int(coeff)
    low_d = min(top)
    low_s = n - max(top)
    g = fmpz_poly([top.get(i, 0) for i in range(low_d, max(top) + 1)])
    _, facs = g.factor()
    u = 2 * (b * b - 1) if b % 2 else 2 * b * b
    ok.append(low_d == u and low_s == 2 - z and all(mult == 2 for _, mult in facs)
              and sum(h.degree() for h, _ in facs) == a * a + e * e - (1 if b % 2 else 2))
    gdeg = sorted(h.degree() for h, _ in facs)
    kco = [int(x) for x in k.coeffs()]
    print(f"{c}: W = {W}, z = {z}, degree {n} (predicted {2 * W - 2 - z}); even in d: {ok[1]}; "
          f"S = 0: {ok[2]}; D = 0: {ok[3]}; m = 0: {ok[4]} (orders in d, s: {low_d}, {low_s}; factors of G, each squared, of degrees {gdeg}); "
          f"k_c coefficients (constant first): {kco}; A = {A}, B = {B}; F(0,0) = {int(fd.coeffs()[0])}; "
          f"{time.time() - t0:.1f} s", flush=True)
    return all(ok)


def main():
    ap = ArgumentParser()
    ap.add_argument("--five", action="store_true")
    ap.add_argument("--words", default="", help="further words, as 1,6,5;1,7,6")
    args = ap.parse_args()
    words = [(1, 1, 2), (1, 2, 3), (1, 3, 2), (2, 1, 3), (1, 1, 4), (1, 4, 1), (1, 3, 4), (1, 4, 3), (2, 3, 1)]
    if args.five:
        words += [(2, 3, 5), (2, 5, 3)]
    if args.words:
        words += [tuple(int(x) for x in w.split(",")) for w in args.words.split(";")]
    bad = [c for c in words if not check(c)]
    print("failures:", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
