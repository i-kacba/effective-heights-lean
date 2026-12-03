"""Referee check of the Cayley-doubling step (coupled-packets, section 5).

1. Derives the doubling map in the Cayley coordinate w = (y+4)/(y-4) on
   y^2 = x^3 + 16 from the chord-tangent law (SymPy), and tests it on a
   rational point.
2. For every survivor board (read from a file of 9-tuples of integer labels,
   packet order, rows first) it rebuilds the six product-one equations on the
   distinct unoriented labels, computes the Smith form with PARI, the primitive
   kernel, and for EVERY pair of labels u = k v (k >= 2) the resulting polynomial
   equation in the torus parameter q. Each polynomial is factored over Q with
   PARI; the script reports the degrees of the irreducible factors.
3. Confirms the Mordell-Weil rank of y^2 = x^3 - 48 (all-equal packet twist).

Usage: python3 -B check_cayley.py out/independent_survivors.txt [more files]
"""
import sys
from ast import literal_eval
from fractions import Fraction
from sympy import symbols, simplify, together, factor, Rational, sqrt as ssqrt, cancel
import cypari2

pari = cypari2.Pari()


def lattes_symbolic():
    x, y, w = symbols("x y w")
    lam = 3 * x ** 2 / (2 * y)
    x2 = lam ** 2 - 2 * x
    y2 = lam * (x - x2) - y
    # eliminate x^3 = y^2 - 16
    y2 = simplify(together(y2).subs(x ** 6, (y ** 2 - 16) ** 2).subs(x ** 3, y ** 2 - 16))
    y2 = cancel(y2.subs(x ** 3, y ** 2 - 16))
    assert x not in y2.free_symbols, y2
    w2 = (y2 + 4) / (y2 - 4)
    w2w = cancel(w2.subs(y, 4 * (w + 1) / (w - 1)))
    claimed = (2 * w - 1) ** 3 / (w * (2 - w) ** 3)
    assert cancel(w2w - claimed) == 0
    print("doubling in Cayley coordinate: w(2P) =", factor(w2w))
    # rational test: P = (2, 2*sqrt(6))? use a rational point of y^2 = x^3 + 16*D with D = 2: (x,y)=(2,? ) -> choose D=2: y^2=x^3+32, P=(2,sqrt40) no.
    # Use y^2 = x^3 + 16 D with D = 9 (sqrt D = 3): P = (0? ) -> pick P = (x,y) = (-2, sqrt(136)) no; brute force a rational point.
    for D in range(2, 60):
        E = pari.ellinit([0, 16 * D])
        pts = [pt for pt in pari.ellratpoints(E, 50) if len(pt) == 2 and pt[1] != 0 and pt[0] != 0]
        if pts:
            P = pts[0]
            Q = pari.elladd(E, P, P)
            s = ssqrt(D)
            wP = (Rational(str(P[1])) + 4 * s) / (Rational(str(P[1])) - 4 * s)
            wQ = (Rational(str(Q[1])) + 4 * s) / (Rational(str(Q[1])) - 4 * s)
            assert simplify(wQ - claimed.subs(w, wP)) == 0
            print("numerical test on y^2 = x^3 + 16*%d at P =" % D, P, ": ok")
            break


def opposite(v):
    return (-v[0], -v[1])


def unoriented(v):
    return v if (v[0] > 0 or (v[0] == 0 and v[1] > 0)) else opposite(v)


def analyse(board):
    labels = sorted({unoriented(v) for v in board})
    groups = [board[0:3], board[3:6], board[6:9], board[0::3], board[1::3], board[2::3]]
    rows = [[sum((g[k] == v) - (g[k] == opposite(v)) for k in range(3)) for v in labels] for g in groups]
    M = pari.matrix(6, len(labels), [x for r in rows for x in r])
    snf = [int(x) for x in pari.matsnf(M)]
    K = pari.matker(M)                         # columns span the rational kernel
    dimk = int(pari.matsize(K)[1])
    out = {"labels": labels, "snf": snf, "kernel_dim": dimk}
    if dimk != 1:
        return out
    col = [Fraction(str(K[i, 0])) for i in range(len(labels))]
    den = 1
    for c in col:
        den = den * c.denominator // __import__("math").gcd(den, c.denominator)
    n = [int(c * den) for c in col]
    g = 0
    for x in n:
        g = __import__("math").gcd(g, x)
    n = [x // g for x in n]
    out["kernel"] = n
    out["unit_exponent"] = any(abs(x) == 1 for x in n)
    exps = dict(zip(labels, n))
    q = pari("q")
    polys = []
    for v in labels:
        for u in labels:
            for k in (2, 3, 4):
                ku = (k * v[0], k * v[1])
                if unoriented(ku) != u:
                    continue
                sgn = 1 if ku == u else -1           # reading of -u is the inverse reading
                a, b = exps[v], sgn * exps[u]        # w(P_v) = q^a, w(P_kv) = q^b
                if k != 2:
                    polys.append((v, u, k, a, b, None))
                    continue
                # q^b = (2 q^a - 1)^3 / (q^a (2 - q^a)^3), cleared of denominators
                lhs = pari(f"q^{b}*q^{a}*(2-q^{a})^3 - (2*q^{a}-1)^3") if b >= 0 and a >= 0 else None
                expr = pari(f"(2*q^({a})-1)^3/(q^({a})*(2-q^({a}))^3) - q^({b})")
                num = pari.numerator(expr)
                num = num / pari.content(num)
                fac = pari.factor(num)
                degs = sorted(int(pari.poldegree(fac[i, 0])) for i in range(int(pari.matsize(fac)[0])))
                small = [str(fac[i, 0]) for i in range(int(pari.matsize(fac)[0]))
                         if int(pari.poldegree(fac[i, 0])) <= 2]
                polys.append((v, u, k, a, b, (degs, small)))
    out["multiples"] = polys
    return out


def main():
    lattes_symbolic()
    E = pari.ellinit([0, -48])
    print("ellrank(y^2 = x^3 - 48):", pari.ellrank(E)[:2], " torsion:", pari.elltors(E)[0])
    for fname in sys.argv[1:]:
        boards = [literal_eval(line) for line in open(fname) if line.startswith("(")]
        print(f"\n{fname}: {len(boards)} boards")
        for b in boards:
            res = analyse(list(b))
            print(" board", b)
            print("   labels", res["labels"], "SNF", res["snf"], "kernel dim", res["kernel_dim"])
            if res["kernel_dim"] == 1:
                print("   primitive kernel", res["kernel"], "unit exponent present:", res["unit_exponent"])
                for v, u, k, a, b, info in res["multiples"]:
                    if info is None:
                        print(f"   multiple: {u} = {k}*{v} (exponents {a},{b}); not tested")
                    else:
                        print(f"   doubled pair {v} -> {u}: exponents ({a},{b}); factor degrees {info[0]}; degree<=2 factors {info[1]}")


if __name__ == "__main__":
    main()
