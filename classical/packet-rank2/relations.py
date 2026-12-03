"""Exact equations on the open set abcD != 0.

Usage: python relations.py [coefficient_bound] [identity|2|3|6]
Requires SymPy. Python-FLINT accelerates polynomial arithmetic when available.
"""
import sys
from itertools import product
from math import gcd

from sympy import Poly, QQ
from sympy.polys.fields import field

K, a, b, c = field("a,b,c", QQ)
D = (a**3-b**3-c**3)**2 - 4*b**3*c**3
k = 16*D
P = [(4*v*w,4*(u**3-v**3-w**3)) for u,v,w in [(a,b,c),(b,c,a),(c,a,b)]]
symbols = K.symbols

def add(Q, T):
    if Q is None:
        return T
    if T is None:
        return Q
    x, y = Q
    u, v = T
    if x == u:
        if y == -v:
            return None
        slope = 3*x*x/(2*y)
    else:
        slope = (v-y)/(u-x)
    w = slope*slope-x-u
    return w, slope*(x-w)-y

def multiply(n, Q):
    if n < 0:
        return multiply(-n, (Q[0], -Q[1]))
    out = None
    while n:
        if n % 2:
            out = add(out, Q)
        n //= 2
        if n:
            Q = add(Q, Q)
    return out

def canonical(vector):
    return min(tuple(sorted(vector)), tuple(sorted(-v for v in vector)))

boundary = {Poly(g.as_expr(), *symbols).monic() for g in [a,b,c,D]}

def pieces(poly):
    f = Poly(poly.as_expr(), *symbols, domain=QQ)
    return [(g.monic(), e) for g,e in f.factor_list()[1] if g.monic() not in boundary]

def combine(vector):
    terms = [multiply(n, point) for n, point in zip(vector, P) if n]
    # Secant between two original marks simplifies before attaching a doubled mark.
    terms.sort(key=lambda point: max(map(sum, point[0].numer.monoms()),default=0))
    out = None
    for term in terms:
        out = add(out, term)
    return out

def main():
    bound = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    mode = sys.argv[2] if len(sys.argv) > 2 else "identity"
    vectors = sorted({canonical(v) for v in product(range(-bound,bound+1),repeat=3)
                      if gcd(*v)==1},key=lambda v:(sum(n*n for n in v),v))
    for v in vectors:
        Q = combine(v)
        x,y = Q
        if mode == "identity":
            factors = pieces(x.denom)
        elif mode == "2":
            factors = pieces(y.numer)
        elif mode == "3":
            factors = pieces(x.numer)+pieces((x**3+4*k).numer)
        elif mode == "6":
            z = x**3
            factors = pieces((z-8*k).numer)+pieces((z**3+228*k*z**2+48*k**2*z+64*k**3).numer)
        else:
            raise ValueError(mode)
        print(v, "degrees/valuations", [(g.total_degree(),e) for g,e in factors], flush=True)
        for g,e in factors:
            print("   ", e, g.clear_denoms(convert=True)[1].as_expr(), flush=True)

if __name__ == "__main__":
    main()
