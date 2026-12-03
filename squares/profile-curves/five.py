"""The fixed hyperelliptic quotients and square classes for the profile (0,5,1)."""

from itertools import product
from pathlib import Path
import sys

from cypari2 import Pari
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "effective"))
from curves import D, S, components, division_map

T, x = sp.symbols("T x")
A = (5*T**2-2*T+1)*(T**4-12*T**3-26*T**2+52*T+1)
B = (T**2-2*T+5)*(T**4+52*T**3-26*T**2-12*T+1)
H = 2*B**2-A**2


def root_cover():
    N, Q = division_map(5, 0)
    def as_flint(g):
        return sum(int(c)*D**(2*i) for (i,), c in sp.Poly(g, T).terms())
    assert N*D*as_flint(B)**2 == Q*as_flint(A)**2
    f, = [g for g, k in components((0,5,1)) if g.total_degree() > 1]
    assert f == (1+S)*as_flint(B)**2-as_flint(A)**2

    numer = A.subs(T, x*x)**2
    denom = B.subs(T, x*x)**2
    classes = []
    for i, j in product((-1, 0, 1), repeat=2):
        value = sp.Poly((1+j*x-i)*denom+i*numer, x)
        row = {q.monic() for q, e in value.factor_list()[1] if e % 2}
        if value.degree() % 2:
            row.add(None)
        classes.append(row)
    divisors = set.union(*classes)
    span = {frozenset()}
    for row in classes:
        span |= {a ^ row for a in span}
    places = sum(1 if q is None else q.degree() for q in divisors)
    assert len(span) == 32 and places == 75
    print("051 plane degree 25, cover degree 32, components 8, places", places,
          "genus", 1-len(span)+len(span)*places//4)


def descent():
    assert sp.resultant(A, B, T) == -2**75
    assert sp.discriminant(H, T) == 2**288*89*91842593
    pari = Pari()
    pari.allocatemem(128 << 20, silent=True)
    pari.default("nbthreads", 1)
    p = lambda f: pari(str(sp.expand(f)).replace("**", "^").replace("T", "x"))
    for prime, polynomial in ((5, H), (7, (A+3*B)*2)):
        # At the prime sqrt(2)=3 mod 7, (1+sqrt(2))^-1 is 2.
        eq = p(polynomial)*pari.Mod(1, prime)
        assert pari.poldegree(pari.gcd(eq, eq.deriv())) == 0
        frob = pari.hyperellcharpoly(eq)
        assert pari.polisirreducible(frob)
        z, w = sp.symbols("z w")
        poly = sum(int(v)*z**i for i,v in enumerate(frob.Vecrev()))
        ratios = sp.Poly(sp.resultant(poly,poly.subs(z,z*w),z),w)
        assert [(f.as_expr(),e) for f,e in ratios.factor_list()[1] if f.is_cyclotomic] == [(w-1,sp.degree(poly,z))]
        print("Frobenius", prime, frob, "only cyclotomic ratio 1")
    red = pari.polredbest(p(H))
    nf = pari.bnfinit(red, 1)
    assert pari.bnfcertify(nf) == 1 and int(nf.bnf_get_no()) == 1
    print("certified branch-field class number 1, reduced polynomial", red)


if __name__ == "__main__":
    root_cover()
    descent()

