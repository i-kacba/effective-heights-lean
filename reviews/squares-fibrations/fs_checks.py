"""Referee's check of claim (ii) of squares/fibrations/FULL-SUPPORT.md on a sample of profiles,
with own code (plane equations from fs_plane.py; nothing imported from the subject).

Per profile (a, b, c):
* the list of the 29 full-support residual profiles of norm <= 10 is recounted from the
  refereed residual table;
* the plane polynomial has removed factor exactly d^2 s^beta and degree 2Q - 2 - beta;
* absolute irreducibility: irreducible over F_p, of full degree, with a smooth F_p-point
  (a Galois-conjugate factorisation over the algebraic closure would make every F_p-point
  singular), hence absolutely irreducible over Q;
* the indicators beta, f, p of the report from their definitions;
* the polar tangent directions are distinct (the quartic v^2w^2 - 2u^2w^2 + u^2v^2 on the
  plane au + bv + cw = 0, the diagonal direction removed when balanced);
* h = 0 exactly: every admissible root of the eliminant of the two squared gradient
  equations gives a nonzero value of the plane polynomial, computed in the number field
  of that root (PARI), so no off-diagonal critical point lies on the curve;
* the genera of the report's formula with these indicators.
Needs python-flint and cypari2.  Run: python3 -I fs_checks.py
"""
import sys
import csv
import gzip
import os
from fractions import Fraction
from math import gcd

import cypari2
from flint import fmpz_mod_mpoly_ctx

sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from fs_plane import plane

pari = cypari2.Pari()
pari.allocatemem(600 * 10**6)
HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "..", "..", "squares", "profiles", "residual-74.csv.gz")


def residual_29():
    with gzip.open(TABLE, "rt") as f:
        rows = [r for r in csv.DictReader(f)]
    out = []
    for r in rows:
        prof = tuple(int(r[k]) for k in ("left", "middle", "right"))
        if all(prof) and max(abs(v) for v in prof) <= 10:
            out.append(tuple(abs(v) for v in prof))
    return out


def indicators(a, b, c):
    beta = int(2*max(a, b, c) == a + b + c)
    f = int(b*b == 2*(a*a + c*c))
    p = 0
    # (a, b, c) = (A^3, 2 B^3, C^3) with A^2 + C^2 = 2 B^2
    A, C = round(a ** (1/3)), round(c ** (1/3))
    if A**3 == a and C**3 == c and b % 2 == 0:
        B = round((b // 2) ** (1/3))
        if B**3 == b // 2 and A*A + C*C == 2*B*B:
            p = 1
    return beta, f, p


def abs_irreducible(K, deg):
    terms = K.to_dict()
    for p in (101, 103, 107, 109, 113, 127):
        R = fmpz_mod_mpoly_ctx.get(("d", "s"), p)
        f = R.from_dict({k: int(v) % p for k, v in terms.items()})
        if f.total_degree() != deg:
            continue
        _, fac = f.factor()
        if len(fac) != 1 or fac[0][1] != 1:
            continue
        fd, fs = f.derivative(0), f.derivative(1)
        for d0 in range(1, p):
            for s0 in range(p):
                if int(f(d0, s0)) == 0 and (int(fd(d0, s0)) or int(fs(d0, s0))):
                    return p, (d0, s0)
    return None


def polar_ok(a, b, c, beta):
    u = pari("u")
    w = -(a*u + b)/c                                   # v = 1
    q = pari.numerator(1*w*w - 2*u*u*w*w + u*u*1)
    q = pari.Pol(q, "u")
    if beta:
        # signed diagonal (e1, e2, e3) with a e1 + b e2 + c e3 = 0, direction u/v = e1/e2
        for e1 in (1, -1):
            for e3 in (1, -1):
                if (a*e1 + b + c*e3) == 0:
                    root = Fraction(e1, 1)
        assert pari.subst(q, "u", root.numerator) == 0          # the diagonal is a tangent
        q = pari.divrem(q, u - root.numerator)[0]
        assert pari.subst(q, "u", root.numerator) != 0          # residual tangents differ from it
    return int(pari.poldegree(q, "u")), pari.poldisc(q) != 0


def h_certificate(profile, K):
    """True if no admissible root of the eliminant lies on the plane curve."""
    a, b, c = profile
    t = pari("t")
    Am = b*b*(1 - t)**3 - 4*a*a
    Bm = 4*a*a - b*b*(1 - t)
    Ap = b*b*(1 + t)**3 - 4*c*c
    Bp = 4*c*c - b*b*(1 + t)
    elim = Am*Bp - Ap*Bm
    terms = K.to_dict()
    checked = 0
    F = pari.factor(elim)
    for k in range(int(pari.matsize(F)[0])):
        fac = F[k, 0]
        if pari.poldegree(fac) == 0 or pari.subst(fac, "t", 0) == 0:
            continue                                   # the step-zero factor s = 0
        s = pari.Mod(t, fac)
        Bv = pari.subst(Bm, "t", s)
        Av = pari.subst(Am, "t", s)
        if Av == 0:
            if Bv == 0:
                raise ValueError("both coefficients vanish")
            continue                                   # A V + B = 0 has no solution
        V = -Bv / Av
        if V == 0 or V == 1:
            continue                                   # x_0 two-torsion: the diagonal case
        T = 1 / V                                      # T = d^2 = 1/M^2
        val = 0
        for (i, j), cf in terms.items():
            val += int(cf) * T**(i//2) * s**j
        checked += 1
        if val == 0:
            return False, checked
    return True, checked


def genera(Q, beta, f, p, h):
    deg = 2*Q - 2 - beta
    gC = 3*Q - 5 - 4*f - 2*p - 4*h
    gB = Fraction(3*Q - 12 + 2*beta - 2*f - 2*p, 2) - 2*h
    gU = Fraction(3*Q - 18 + 4*beta, 4) - h
    gR = 24*Q - 63 + 4*beta - 32*f - 16*p - 32*h
    return deg, gC, gB, gU, gR


def main(sample):
    profs = residual_29()
    print(f"full-support residual profiles of norm <= 10: {len(profs)}")
    assert len(profs) == 29
    for prof in sample:
        assert prof in profs, prof
        a, b, c = prof
        Q = a*a + b*b + c*c
        beta, f, p = indicators(a, b, c)
        K, removed = plane(prof)
        deg = max(i + j for i, j in K.to_dict())
        assert removed == [2, beta], (prof, removed)
        assert deg == 2*Q - 2 - beta
        cert = abs_irreducible(K, deg)
        assert cert, prof
        pdeg, distinct = polar_ok(a, b, c, beta)
        hok, nfac = h_certificate(prof, K)
        degf, gC, gB, gU, gR = genera(Q, beta, f, p, 0)
        print(f"{prof}: Q={Q} beta={beta} f={f} p={p}; removed d^2 s^{beta}, degree {deg}; "
              f"absolutely irreducible (F_{cert[0]}, smooth point {cert[1]}); polar directions "
              f"{pdeg} distinct={distinct}; h=0 certified on {nfac} eliminant factor(s): {hok}; "
              f"genera C,B,U,R = {gC},{gB},{gU},{gR}", flush=True)
        assert distinct and hok and degf == deg
    print("ALL PASS")


if __name__ == "__main__":
    main([(2, 3, 5), (2, 5, 3), (1, 10, 7), (4, 7, 7), (6, 5, 7), (1, 3, 8)])
