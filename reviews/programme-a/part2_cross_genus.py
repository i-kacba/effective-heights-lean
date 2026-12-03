"""Emit Singular inputs computing the genera of all sign-compatible crossing shape curves.

Independent of the author's derivation: each branch is given by a rational (or, for F,
genus-one) parametrisation of its packet shape; the shared-mark invariant
z = x^3/(64 D) is recomputed from x_a = 4bc and D = (a^3-b^3-c^3)^2 - 4 b^3 c^3.
A crossing pair with shared slots (i, j) is the curve z_X(slot i) = z_Y(slot j) in the
product of the two shape curves (B and E carry t with q = t^3; F carries a cube root
w^3 = (1-r+r^2)^2).  Same-type pairs are left out where the screen excludes them,
except the surviving role pairs B_b/B_c and E_b/E_c.

Usage: python3 part2_cross_genus.py OUTDIR CHAR   (CHAR = 0 for Q, or a prime)
then run each OUTDIR/*.sing with Singular -q.  This is a partial cross-check of
part2_fibre_genus.gp: Singular's normalisation is slow on the larger curves (the referee
used a 900 s cap per curve, modulo 32003).  Absolute irreducibility is tested separately
in part2_cross_factor.py.
"""

import sys
from pathlib import Path

from sympy import Poly, cancel, expand, fraction, symbols

x, y, w = symbols("x y w")


def invariants(shape, cube_of_c=None):
    """z at slots a,b,c. If cube_of_c is given, c is a formal cube root of it."""
    a, b, c = shape
    a3, b3 = a**3, b**3
    c3 = cube_of_c if cube_of_c is not None else c**3
    D = (a3 - b3 - c3)**2 - 4*b3*c3
    return [cancel(b3*c3/D), cancel(a3*c3/D), cancel(a3*b3/D)]


def branch(name, var):
    if name == "A":
        return invariants((var, 1 - var, 1 - var + var**2)), None, {"a": -1, "b": -1, "c": 1}
    if name == "B":
        return invariants((var**3 + 2, 3*var, var**3 - 1)), None, {"a": 1, "b": -1, "c": -1}
    if name == "C":
        return invariants((var + 1, var, 1)), None, {"a": 1, "b": -1, "c": -1}
    if name == "D":
        return invariants((2*var - 1, 1 - var**2, var**2 - var + 1)), None, {"a": -1, "b": -1, "c": 1}
    if name == "E":
        return invariants((var**3 + 1, 2*var, var**3 - 1)), None, {"a": 1, "b": -1, "c": -1}
    if name == "F":
        return (invariants((var, 1 - var, None), (1 - var + var**2)**2),
                w**3 - (1 - var + var**2)**2, {"a": -1, "b": -1, "c": 1})
    raise ValueError(name)


SLOTS = "abc"
PAIRS = []
names = "ABCDEF"
negative_d = set("AB")
for i, X in enumerate(names):
    for Y in names[i:]:
        if (X in negative_d) != (Y in negative_d):
            continue
        for sx in SLOTS:
            for sy in SLOTS:
                PAIRS.append((X, sx, Y, sy))


REPRESENTATIVE = {"A": "ac", "B": "abc", "C": "ab", "D": "ac", "E": "abc", "F": "ac"}


def wanted(X, sx, Y, sy):
    """Sign-compatible role pairs, one representative per symmetric off-slot pair.
    For A/B all role pairs are kept (the author treats sign-mismatched ones too)."""
    if sx not in REPRESENTATIVE[X] or sy not in REPRESENTATIVE[Y]:
        return False
    _, _, signs_x = branch(X, x)
    _, _, signs_y = branch(Y, y)
    if X == "A" and Y == "B":
        return True
    if signs_x[sx] != signs_y[sy]:
        return False
    if X == Y:
        return X in "BE" and (sx, sy) == ("b", "c")
    return True


def emit(outdir, char):
    outdir.mkdir(parents=True, exist_ok=True)
    made = []
    for X, sx, Y, sy in PAIRS:
        if not wanted(X, sx, Y, sy):
            continue
        zx, relx, _ = branch(X, x)
        zy, rely, _ = branch(Y, y)
        nx, dx = fraction(zx[SLOTS.index(sx)])
        ny, dy = fraction(zy[SLOTS.index(sy)])
        eq = Poly(expand(nx*dy - ny*dx), x, y).clear_denoms()[1].as_expr()
        rel = relx if relx is not None else (rely.subs(x, y) if rely is not None else None)
        if rely is not None:
            rel = w**3 - (1 - y + y**2)**2
        gens = [str(eq).replace("**", "^")]
        if rel is not None:
            gens.append(str(expand(rel)).replace("**", "^"))
        tag = f"{X}{sx}_{Y}{sy}"
        text = [
            'LIB "normal.lib";',
            f"ring R={char},(x,y,w),dp;",
            f"ideal I={','.join(gens)};",
        ]
        if rel is None:
            text.append("I=I,w;")
        text += [
            'list P=minAssGTZ(I);',
            f'"PAIR {tag}: rational components",size(P);',
            'for(int i=1;i<=size(P);i++){ideal K=P[i];',
            '  "component",i,"dim",dim(std(K)),"genus",genus(K);',
            '}',
            "quit;",
        ]
        (outdir/f"{tag}.sing").write_text("\n".join(text) + "\n")
        made.append(tag)
    print(" ".join(made))


if __name__ == "__main__":
    emit(Path(sys.argv[1]), int(sys.argv[2]))
