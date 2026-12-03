"""Independent elimination of identity-target rank-two fibres on the nine-mark fourfold (referee code).

Given nine integer labels v_i = (a_i, b_i), consider points U, V on E_0: y^2 = x^3 + 16 and the marks
P_i = a_i U + b_i V (no torsion offset).  A point of the fourfold chart is a tuple with all nine marks affine and
not flexes (y_i != +-4) such that the six packet equations y_i y_j + y_i y_k + y_j y_k + 16 = 0 hold (geometry
report, (1)); any cube roots of the abscissae lie on the full Kummer cover.  The marks are built by explicit
chord-tangent chains with auxiliary variables.  The ideal is saturated by every chord denominator (x_B - x_A),
every doubled ordinate, and prod (y_i^2 - 16).  On the rank-two chart no chord denominator vanishes (that would
be an End-relation between U and V), so an empty saturated scheme proves an empty rank-two chart.

Modes: --prime p (Singular over F_p, quick), or characteristic 0 (default prime 0).  Labels are reduced to a
basis of the lattice they generate (Hermite normal form) first; the image of E^2 does not depend on the basis.
This does not use the Cayley plane chart or any code of fibre_plane.py.
Run: python part4_fibres.py [--prime p] [--board witness|survivor|"((a,b),...)"] (SINGULAR env var)
"""
import argparse
import os
import subprocess
from ast import literal_eval
from math import gcd

SING = os.environ.get("SINGULAR", "Singular")
PACKETS = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8))
BOARDS = {
    "witness": ((0, 1), (0, 2), (1, 0), (1, 3), (2, 2), (1, 1), (2, 4), (2, 3), (1, 2)),
    "survivor": ((-4, -2), (-2, -3), (-2, 1), (0, -4), (-2, -3), (2, 1), (4, 0), (-4, 2), (0, 4)),
    "part3": ((2, -2), (2, -2), (2, 0), (1, -1), (0, -2), (1, 0), (0, 2), (-2, 0), (0, 1)),
}


def basis_labels(board):
    """Coordinates of the labels in a basis of the lattice they generate (via a unimodular reduction)."""
    from fractions import Fraction
    vecs = [list(v) for v in board]
    # Hermite basis of the generated lattice
    a = [v for v in vecs if v != [0, 0]]
    # gcd-combine first coordinates
    basis = []
    rows = [r[:] for r in a]
    while True:
        rows = [r for r in rows if r != [0, 0]]
        nz = [r for r in rows if r[0] != 0]
        if len(nz) <= 1:
            break
        nz.sort(key=lambda r: abs(r[0]))
        piv = nz[0]
        new = [piv]
        for r in rows:
            if r is piv:
                continue
            if r[0] != 0:
                q = r[0] // piv[0]
                r = [r[0] - q*piv[0], r[1] - q*piv[1]]
            new.append(r)
        rows = new
    first = [r for r in rows if r[0] != 0]
    second = [r for r in rows if r[0] == 0]
    g2 = 0
    for r in second:
        g2 = gcd(g2, r[1])
    b1 = first[0]
    b2 = [0, g2]
    det = b1[0]*b2[1]
    out = []
    for v in vecs:
        # solve v = s b1 + t b2
        s = Fraction(v[0], b1[0])
        t = Fraction(v[1] - s*b1[1], b2[1])
        assert s.denominator == 1 and t.denominator == 1, (v, b1, b2)
        out.append((int(s), int(t)))
    # check the coordinates generate Z^2 (2x2 minors have gcd 1)
    g = 0
    for i in range(9):
        for j in range(i + 1, 9):
            g = gcd(g, out[i][0]*out[j][1] - out[i][1]*out[j][0])
    assert g == 1, g
    return tuple(out)


def build(labels, prime, method="rabinowitsch", offsets=None, r2=None):
    vars_, eqs, sats = ["xU", "yU", "xV", "yV"], ["yU^2 - xU^3 - 16", "yV^2 - xV^3 - 16"], []
    cnt = [0]

    def new():
        cnt[0] += 1
        n = cnt[0]
        vars_.extend([f"X{n}", f"Y{n}", f"L{n}"])
        return f"X{n}", f"Y{n}", f"L{n}"

    def add(A, B):
        X, Y, L = new()
        eqs.append(f"{L}*(({B[0]})-({A[0]})) - (({B[1]})-({A[1]}))")
        eqs.append(f"{X} - {L}^2 + ({A[0]}) + ({B[0]})")
        eqs.append(f"{Y} - {L}*(({A[0]})-{X}) + ({A[1]})")
        sats.append(f"(({B[0]})-({A[0]}))")
        return (X, Y)

    def dbl(A):
        X, Y, L = new()
        eqs.append(f"2*({A[1]})*{L} - 3*({A[0]})^2")
        eqs.append(f"{X} - {L}^2 + 2*({A[0]})")
        eqs.append(f"{Y} - {L}*(({A[0]})-{X}) + ({A[1]})")
        sats.append(f"({A[1]})")
        return (X, Y)

    memo = {}
    def mult(P, name, k):
        """k*P for k >= 1 by doubling and adding, memoised."""
        if (name, k) in memo:
            return memo[(name, k)]
        if k == 1:
            res = P
        elif k % 2 == 0:
            res = dbl(mult(P, name, k // 2))
        else:
            res = add(mult(P, name, k - 1), P)
        memo[(name, k)] = res
        return res

    U, V = ("xU", "yU"), ("xV", "yV")
    marks = []
    for a, b in labels:
        terms = []
        if a:
            p = mult(U, "U", abs(a))
            terms.append(p if a > 0 else (p[0], f"(-({p[1]}))"))
        if b:
            p = mult(V, "V", abs(b))
            terms.append(p if b > 0 else (p[0], f"(-({p[1]}))"))
        assert terms, "zero label"
        m = terms[0] if len(terms) == 1 else add(terms[0], terms[1])
        marks.append(m)
    if offsets:
        # add the order-two point T2 = (r2, 0), r2^3 = -16, to the marked slots
        marks = [add(m, (str(r2), "0")) if e else m for m, e in zip(marks, offsets)]
    for i, j, k in PACKETS:
        yi, yj, yk = marks[i][1], marks[j][1], marks[k][1]
        eqs.append(f"({yi})*({yj}) + ({yi})*({yk}) + ({yj})*({yk}) + 16")
    flex = "*".join(f"(({m[1]})^2-16)" for m in marks)
    script = [f"ring R = {prime},({','.join(vars_)}),dp;", 'option(redSB);',
              "ideal I = " + ",\n ".join(eqs) + ";"]
    if method == "sat":
        for s in sats + [flex]:
            script.append(f"I = sat(I, {s});")
    else:
        # Rabinowitsch: one extra variable inverts every open condition at once
        script[0] = script[0].replace(f"({','.join(vars_)})", f"({','.join(vars_ + ['RINV'])})")
        script.append("I = I, RINV*" + "*".join(sats + [flex]) + " - 1;")
    script += ["I = std(I);", 'print("DIM " + string(dim(I)));', "quit;"]
    return 'LIB "elim.lib";\n' + "\n".join(script) + "\n", len(vars_)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prime", type=int, default=0)
    ap.add_argument("--board", default="witness")
    ap.add_argument("--timeout", type=int, default=3600)
    ap.add_argument("--method", default="rabinowitsch", choices=["rabinowitsch", "sat"])
    ap.add_argument("--two-torsion", default=None, help="nine 0/1 offsets by T2 (needs a prime p = 2 mod 3)")
    args = ap.parse_args()
    board = BOARDS.get(args.board) or literal_eval(args.board)
    labels = basis_labels(board)
    offsets, r2 = None, None
    if args.two_torsion:
        offsets = literal_eval(args.two_torsion)
        p = args.prime
        assert p and p % 3 == 2, "use a prime p = 2 mod 3 so that -16 has a unique cube root"
        r2 = pow(-16 % p, (2*p - 1)//3, p)
        assert pow(r2, 3, p) == (-16) % p
    script, nv = build(labels, args.prime, args.method, offsets, r2)
    out = subprocess.run([SING, "-q"], input=script, capture_output=True, text=True,
                         timeout=args.timeout).stdout
    dim = [l for l in out.splitlines() if l.startswith("DIM")]
    print(f"board {args.board} offsets {args.two_torsion}: basis labels {labels}; {nv} variables; char {args.prime}: "
          f"{dim[0] if dim else 'no result: ' + out[-500:]}  (DIM -1 = empty open scheme)")


if __name__ == "__main__":
    main()
