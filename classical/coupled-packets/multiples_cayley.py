"""Use Cayley relations among marks in a single free-lattice direction."""
from ast import literal_eval
from collections import Counter, defaultdict
from math import gcd
import sys

from sympy import Matrix, Poly, ZZ, cancel, ilcm, symbols
from sympy.matrices.normalforms import hermite_normal_form

from real_log_screen import get_basis
from uniform_cayley import certificate as first_certificate, matrix


Y, W = symbols("Y W")
X2 = (Y**2-9)/(4*Y**2)  # x(2P)/x(P) on y²=x³+1
Y2 = (Y**4+18*Y**2-27)/(8*Y**3)
slope_times_x = cancel((Y2-Y)/(X2-1))
X3 = cancel(slope_times_x**2/(Y**2-1)-X2-1)
Y3 = cancel(slope_times_x*(1-X3)-Y)
MAPS = {
    n: cancel(((b+1)/(b-1)).subs(Y,(W+1)/(W-1)))
    for n,b in enumerate((Y,Y2,Y3),1)
}
DEGENERATE = {Poly(f,W,domain=ZZ) for f in
              (W,W-1,W+1,W**2+1,W**2+W+1,W**2-W+1)}


def certificate(board):
    labels,M = matrix(tuple(get_basis(board)))
    groups = defaultdict(list)
    for i,(a,b) in enumerate(labels):
        n = gcd(a,b)
        if n <= max(MAPS):
            groups[a//n,b//n].append((n,i))
    basis = M.nullspace()
    characters = (Matrix.hstack(*basis).T if basis else Matrix.zeros(0,len(labels)))
    lattice = None
    for direction,group in groups.items():
        if len(group) < 2:
            continue
        powers,indices = zip(*sorted(group))
        for relation in characters[:,indices].nullspace():
            exponents = [int(x*ilcm(*[v.q for v in relation])) for x in relation]
            v = Matrix.zeros(len(labels),1)
            for i,k in zip(indices,exponents):
                v[i] = k
            if lattice is None:
                lattice = hermite_normal_form(M.T)
            coords = lattice.gauss_jordan_solve(v)[0]
            order = ilcm(*[c.q for c in coords])
            # Raising to 'order' is necessary even when the Cayley torus is disconnected.
            f = 1
            for n,k in zip(powers,exponents):
                f *= MAPS[n]**(k*order)
            num = Poly(cancel(f-1).as_numer_denom()[0],W,domain=ZZ)
            assert not num.is_zero
            factors = num.factor_list()[1]
            if all(p.degree()>2 or p in DEGENERATE for p,_ in factors):
                return direction, tuple(zip(powers,exponents)), order, [
                    (p.degree(), multiplicity) for p,multiplicity in factors
                ]
    return None


if __name__ == "__main__":
    counts = Counter()
    for row in sys.stdin:
        if row.startswith("("):
            board = literal_eval(row)
            kind, witness = "multiples", None
            if "--all" in sys.argv:
                _, kind, witness = first_certificate(board)
            if witness is None:
                witness = certificate(board)
                kind = "multiples" if witness is not None else "undecided"
            counts[kind] += 1
            if "--witnesses" in sys.argv:
                print(board, kind, witness)
        elif row.startswith("delta "):
            print(row.strip(), sorted(counts.items()), flush=True)
            counts.clear()
    if counts:
        raise ValueError("input ended before a complete delta block")
