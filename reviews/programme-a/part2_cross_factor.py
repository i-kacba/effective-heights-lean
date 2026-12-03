"""Emit one Singular input that factors every crossing curve over Q and over Qbar.

The plane curve of a crossing pair X_i / Y_j is N_X(x) M_Y(y) - N_Y(y) M_X(x) = 0 for the
invariants z = N/M of part2_fibre_genus.gp (for F the second coordinate is r, before the
cube root w^3 = (1-r+r^2)^2 is adjoined).  Integer coefficients.
Usage: python3 part2_cross_factor.py > cross_factor.sing ; Singular -q cross_factor.sing
"""

from sympy import Poly, cancel, expand, fraction, symbols

x, y = symbols("x y")


def inv(shape, slot, c3=None):
    a, b, c = shape
    c3 = c**3 if c3 is None else c3
    D = (a**3 - b**3 - c3)**2 - 4*b**3*c3
    pr3 = [b**3*c3, a**3*c3, a**3*b**3][slot]
    return cancel(pr3/D)


def branch(name, slot, t):
    shapes = {
        "A": (t, 1 - t, 1 - t + t**2), "B": (t**3 + 2, 3*t, t**3 - 1),
        "C": (t + 1, t, 1), "D": (2*t - 1, 1 - t**2, t**2 - t + 1),
        "E": (t**3 + 1, 2*t, t**3 - 1),
    }
    if name == "F":
        return inv((t, 1 - t, None), slot, (1 - t + t**2)**2)
    return inv(shapes[name], slot)


PAIRS = [("A", "c", "B", "a"), ("A", "a", "B", "a"), ("A", "a", "B", "b"), ("A", "a", "B", "c"),
         ("A", "c", "B", "b"), ("A", "c", "B", "c"), ("B", "b", "B", "c"),
         ("C", "a", "D", "c"), ("C", "b", "D", "a"), ("C", "a", "E", "a"), ("C", "b", "E", "b"),
         ("C", "b", "E", "c"), ("C", "a", "F", "c"), ("C", "b", "F", "a"), ("D", "a", "E", "b"),
         ("D", "a", "E", "c"), ("D", "c", "E", "a"), ("D", "a", "F", "a"), ("D", "c", "F", "c"),
         ("E", "b", "E", "c"), ("E", "a", "F", "c"), ("E", "b", "F", "a"), ("E", "c", "F", "a")]

print('LIB "absfact.lib";')
print("ring R=0,(x,y),dp;")
for X, sx, Y, sy in PAIRS:
    nx, mx = fraction(branch(X, "abc".index(sx), x))
    ny, my = fraction(branch(Y, "abc".index(sy), y))
    poly = Poly(expand(nx*my - ny*mx), x, y)
    poly = poly.clear_denoms()[1].primitive()[1]
    text = str(poly.as_expr()).replace("**", "^")
    tag = f"{X}{sx}_{Y}{sy}"
    print(f"poly f={text};")
    print(f'"PAIR {tag}: bidegree",deg(f,intvec(1,0)),deg(f,intvec(0,1));')
    print('list L=factorize(f,2); "  factors over Q (with multiplicity)",size(L[1]),L[2];')
    print('for(int i=1;i<=size(L[1]);i++){"   factor",i,"bidegree",'
          'deg(L[1][i],intvec(1,0)),deg(L[1][i],intvec(0,1));}')
    print('def AF=absFactorize(f); setring AF; "  absolute factors listed",size(absolute_factors[1])-1,'
          '"total number of absolute factors over Qbar",absolute_factors[4]; setring R; kill AF; kill L; kill f;')
print("quit;")
