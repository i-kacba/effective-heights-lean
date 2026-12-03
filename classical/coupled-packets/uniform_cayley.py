"""Cayley tests using all signed equality and inversion relations."""
from ast import literal_eval
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement
import sys

from sympy import Matrix, ZZ, Poly, Rational, cancel, invert, symbols, rem
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form


def opposite(v):
    return (-v[0], -v[1])


def matrix(board):
    labels = sorted({max(v, opposite(v)) for v in board})
    groups = [board[:3], board[3:6], board[6:], board[0::3], board[1::3], board[2::3]]
    M = Matrix([[group.count(v) - group.count(opposite(v)) for v in labels]
                for group in groups])
    return labels, M


def certificate(board):
    labels, M = matrix(board)
    basis = M.nullspace()
    n = len(basis)
    columns = [tuple(v[i] for v in basis) for i in range(len(labels))]
    for v, column in zip(labels, columns):
        if not any(column):
            return n, "root-of-unity", v
    indices = {v: i for i, v in enumerate(labels)}
    for v in labels:
        w = (2*v[0], 2*v[1])
        if w not in indices:
            continue
        a, b = columns[indices[v]], columns[indices[w]]
        k = next(i for i, t in enumerate(a) if t)
        if all(x*b[k] == y*a[k] for x,y in zip(a,b)):
            ratio = b[k] / a[k]
            return n, "monomial-double", (v, int(ratio.q), int(ratio.p))
    for i, a in enumerate(columns):
        for j in range(i + 1, len(columns)):
            b = columns[j]
            if a == b or a == tuple(-x for x in b):
                diagonal = smith_normal_form(M, domain=ZZ).diagonal()
                if all(abs(x) <= 1 for x in diagonal):
                    return n, "unlabelled-equality", (labels[i], labels[j])
    # The powerful product condition uses all available negated points,
    # including pairs not contained in an actual packet.
    readings = dict(zip(labels, columns))
    readings.update({opposite(v): tuple(-x for x in a) for v,a in zip(labels,columns)})
    lattice = None
    diagonal = None
    pairs = defaultdict(list)
    for u,v in combinations_with_replacement(sorted(readings),2):
        s = (u[0]+v[0],u[1]+v[1])
        if s not in readings:
            continue
        if any(a+b+2*c for a,b,c in zip(readings[u],readings[v],readings[s])):
            continue
        if diagonal is None:
            diagonal = smith_normal_form(M, domain=ZZ).diagonal()
        if any(abs(x)>1 for x in diagonal):
            if lattice is None:
                lattice = hermite_normal_form(M.T)
            target = Matrix([int(w==u)-int(opposite(w)==u)
                             +int(w==v)-int(opposite(w)==v)
                             +2*int(w==s)-2*int(opposite(w)==s) for w in labels])
            coords = lattice.gauss_jordan_solve(target)[0]
            if any(not x.is_Integer for x in coords):
                continue
        pairs[s].append((u,v))
        if len(pairs[s])==2:
            return n, "two-chord", (s, tuple(pairs[s]))
    return n, "undecided", None


def trace_check():
    """Finite valuation cases in the imaginary quadratic doubling proof."""
    r = symbols("r")
    outputs = []
    for A in (-3,-1,1,3):
        curve = 2*r**2 - A*r + 2
        k = ((5+A) & -(5+A)).bit_length()
        x = rem(r**k*(2*r+1), curve, r)
        for sign in (-1,1):
            if rem(sign*x-r-2, curve, r) == 0:
                outputs.append(("unit-denominator-shift",A,k,sign))
        j = ((5-A) & -(5-A)).bit_length()
        y = rem(r**j*(2*r-1), curve, r)
        for sign in (-1,1):
            if rem(sign*y+r-2, curve, r) == 0:
                outputs.append(("ramified-doubling",A,j,sign))
    assert len(outputs) == 8
    expected_traces = set()
    for case, A, _, _ in outputs:
        curve = 2*r**2 - A*r + 2
        w = (r+2)/(2*r+1) if case == "unit-denominator-shift" else r
        top, bottom = cancel(w + 1/w).as_numer_denom()
        expected_traces.add(rem(top*invert(bottom, curve, r), curve, r))
    assert expected_traces == {Rational(a,b) for a,b in
                               ((-3,2),(-1,2),(1,2),(3,2),(1,4),(11,8),(7,4),(31,16))}
    return outputs


def algebra_checks():
    v, w = symbols("v w")
    for sign in (-1, 1):
        # v and b are scaled by sqrt(-3B). Divide the discriminant
        # by a strictly positive factor before checking its sign.
        b = (v-3*sign)/(1+sign*v)
        t = v-b
        D = t**4 + 2*(v**2+3)*t**2 - 3*(v**2+3)**2 + 8*(v**2+3)*t*b
        expected = -4*(v**2+3)**2*(v+3*sign)*(3*v+sign)/(v+sign)**4
        assert cancel(D-expected) == 0
    p = Poly((2*w-1)**3*(1-w) - w*(2-w)**3, w, domain=ZZ)
    assert p == Poly(-7*w**4+14*w**3-6*w**2-w-1, w, domain=ZZ)
    assert all(p.eval(a) != 0 for a in (1, -1, Fraction(1,7), Fraction(-1,7)))
    a,b,c,s = symbols("a b c s")
    multiplication = Matrix([[c,a*s,b*s],[b,c,a*s],[a,b,c]])
    assert cancel(multiplication.det()-(c**3+b**3*s+a**3*s**2-3*a*b*c*s)) == 0
    f = Poly((2*w**7-1)**3-w**4*(2-w**7)**3,w,domain=ZZ)
    g = f.exquo(Poly(w-1,w,domain=ZZ))
    assert g.LC() == 1 and g.is_irreducible
    reduced = g.set_modulus(2)
    assert reduced == Poly(sum(w**i for i in range(25)),w,modulus=2)
    assert reduced.gcd(Poly(w**4-w,w,modulus=2)).degree() == 0
    print("two discriminants, cubic norm, and translated doubling quartic verified")
    print("degree 24 residual irreducible over Q; no linear or quadratic factor modulo 2")


def twists():
    from cypari2 import Pari
    gp = Pari()
    assert gp.ellinit([0,1]).ellrank()[1] == 0
    curve_data = [
        (-4,2,2), (-48,4,4), (-432,12,36), (-100,10,30), (-21168,84,756),
        (-28,4,6), (-2160,24,108), (-13500,60,450),
        (-343,14,49), (-343,28,147), (-135,6,9), (-375,10,25), (-7,2,1)
    ]
    for b,x,y in curve_data:
        assert y*y==x**3+b
        E = gp.ellinit([0,b])
        rr = E.ellrank()
        assert rr[1] <= 1
        print("twist", b, "rank bounds", rr[:2], "trace", str(
              Fraction(2*(y*y+b),x**3)))


def scan(stream, witnesses=False):
    counts = Counter()
    for line in stream:
        if line.startswith("("):
            board = literal_eval(line)
            n, kind, witness = certificate(board)
            counts[n, kind] += 1
            if witnesses:
                print(board, n, kind, witness)
        elif line.startswith("delta "):
            print(line.strip(), sorted(counts.items()))
            counts.clear()
    if counts:
        raise ValueError("input ended before a complete delta block")


if __name__ == "__main__":
    if "--scan" in sys.argv:
        scan(sys.stdin, "--witnesses" in sys.argv)
    else:
        for record in trace_check():
            print(record)
        algebra_checks()
        twists()
