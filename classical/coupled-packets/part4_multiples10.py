"""One-variable certificate for the two final determinant-ten orbits."""
from math import gcd
from sys import stdin

from cypari2 import Pari
from sympy import Poly, QQ, ZZ, symbols

from part4_boundary import PACKETS, raw_rows
from real_log_screen import get_basis, det


def identify(board):
    """Find (R,R,-5V) and (R,4V,2V) as actual packets."""
    for line in PACKETS:
        values = [board[i] for i in line]
        if len(set(values)) != 2:
            continue
        r = next(v for v in values if values.count(v)==2)
        five = next(v for v in values if v!=r)
        if any(c % 5 for c in five):
            continue
        v = tuple(-c//5 for c in five)
        if not det(r,v):
            continue
        other = {r, tuple(4*c for c in v), tuple(2*c for c in v)}
        if any({board[i] for i in l} == other for l in PACKETS):
            return r,v
    return None


def polynomials():
    t = symbols("t")
    field = QQ.frac_field(t)
    y = field.gens[0]
    def double(r,s):
        return r*(s*s-9)/(4*s*s),(s**4+18*s*s-27)/(8*s**3)
    r2,s2 = double(field.one,y)
    r4,s4 = double(r2,s2)
    slope = (s4-y)/(r4-1)
    r5 = slope*slope/(y*y-1)-r4-1
    s5 = slope*(1-r5)-y
    w2,w4,w5 = ((s+1)/(s-1) for s in (s2,s4,s5))
    result = w5*w4**2*w2**2-field.one
    numerator = Poly(result.numer.as_expr(),t,domain=QQ).clear_denoms()[1]
    factors = numerator.factor_list()[1]
    assert len(factors)==1 and factors[0][0].degree()==48 and factors[0][1]==1, factors
    primitive = factors[0][0].clear_denoms()[1].set_domain(ZZ).primitive()[1]
    assert primitive.degree() == 48 and primitive.LC() == 269
    pari = Pari()
    assert pari.Pol([int(a) for a in primitive.all_coeffs()]).polisirreducible() == 1
    reduced = primitive.set_modulus(5)
    assert reduced.degree() == 48
    assert reduced.gcd(Poly(t**25-t,t,modulus=5)).degree() == 0
    print("degree",primitive.degree(),"irreducible over Q (SymPy and PARI), modular certificate at 5")
    print(primitive.as_expr())


if __name__ == "__main__":
    boards = list(raw_rows(l for l in stdin if " open " in l or l.rstrip().endswith("))")))
    assert len(boards)==2
    for raw in boards:
        board = get_basis(raw)
        d = max(abs(det(u,v)) for u in board for v in board)
        assert d == 10 and gcd(*(det(u,v) for u in board for v in board)) == 1
        witness = identify(board)
        assert witness is not None
        print("packets",witness)
    polynomials()
