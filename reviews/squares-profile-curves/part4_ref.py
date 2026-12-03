"""Referee's light checks for PART4 (the Pell index 29) and for the branch data used in PART3 section 2.

Route independent of the author's (no square roots A_q, B_q): the branch polynomial of
H_q : Y^2 = f_q(T) = 2 B_q^2 - A_q^2 is read off x([q]P) = 2 x(P).  With R_q = num/den,
g(x) = (num - 2 x den)/x is even of degree q^2 - 1, g(x) = h(x^2), and f_q(T) = c T^deg(h) h(1/T).
1. Mod 3 and mod 17, with the referee's own chord-and-tangent law over GF(p)(x): degree and
   squarefreeness (good reduction at 3), and the factor degrees of f_29 mod 17.
2. Over Q (PARI ellxn): real roots of f_29 on the four T-intervals cut by -1, 0, 1, via Sturm
   counts of h on the corresponding X = 1/T intervals.
3. PART3 section 2: at the roots of every repeated discriminant factor of the sextic F_b(t,u)
   (other than t, t-1), the multiple roots are ordinary nodes with non-vertical tangents modulo
   two primes, i.e. no branching of the sextic cover outside t in {0, 1, inf} and the private D_b.
Usage: python3 -B part4_ref.py
"""

from collections import Counter
from pathlib import Path
import sys

from cypari2 import Pari
from flint import fmpz_mpoly_ctx, nmod_poly

pari = Pari()
pari.default("nbthreads", 1)
pari.allocatemem(512 << 20, silent=True)


# ---------------- 1. own group law over GF(p)(x) ----------------
def xmult(q, p):
    X = nmod_poly([0, 1], p)
    one = nmod_poly([1], p)
    fx = X**3 - X

    def red(n, d):
        g = n.gcd(d)
        n, d = n // g, d // g
        c = pow(int(d.coeffs()[-1]), -1, p)
        return n*c, d*c

    def sub(a, b):
        return red(a[0]*b[1] - b[0]*a[1], a[1]*b[1])

    def mul(a, b):
        return red(a[0]*b[0], a[1]*b[1])

    def div(a, b):
        return red(a[0]*b[1], a[1]*b[0])

    def k(c):
        return (nmod_poly([c % p], p), one)
    base = ((X, one), k(1))                     # (x, w) with y = Y w

    def add(P, Q):
        (x1, w1), (x2, w2) = P, Q
        F = (fx, one)
        if x1 == x2:
            mu = div(sub(mul(k(3), mul(x1, x1)), k(1)), mul(k(2), mul(F, w1)))
            x3 = sub(mul(F, mul(mu, mu)), mul(k(2), x1))
        else:
            mu = div(sub(w2, w1), sub(x2, x1))
            x3 = sub(sub(mul(F, mul(mu, mu)), x1), x2)
        return x3, sub(mul(mu, sub(x1, x3)), w1)
    cur = base
    for n in range(2, q + 1):
        cur = add(base, base) if n == 2 else add(cur, base)
    return cur[0]


def branch_h(num, den, p):
    X = nmod_poly([0, 1], p)
    g, r = divmod(num - X*den*2, X)
    assert r == 0
    cs = g.coeffs()
    assert all(int(c) == 0 for c in cs[1::2]), "g is even"
    return nmod_poly(cs[0::2], p)               # h(X) with g(x) = h(x^2)


def modular(q, p):
    num, den = xmult(q, p)
    assert num.degree() == q*q and den.degree() == q*q - 1
    h = branch_h(num, den, p)
    n = (q*q - 1)//2
    sqf = h.gcd(h.derivative()).degree() == 0
    degs = sorted(f.degree() for f, e in h.factor()[1]) if p == 17 else None
    return h.degree(), int(h(0)) != 0, sqf, degs


# ---------------- 2. real roots over Q ----------------
def real_counts(q):
    E = pari.ellinit([-1, 0])
    num, den = E.ellxn(q)
    x = pari("x")
    g = pari.divrem(num - 2*x*den, x)
    assert g[1] == 0
    g = g[0]
    n = int(pari.poldegree(g))
    assert n == q*q - 1 and all(pari.polcoef(g, j) == 0 for j in range(1, n + 1, 2))
    h = sum(pari.polcoef(g, 2*j)*x**j for j in range(n//2 + 1))
    assert pari.subst(h, x, 0) != 0 and pari.subst(h, x, 1) != 0 and pari.subst(h, x, -1) != 0
    # roots of h at X = 1/T:  T<-1 <-> X in (-1,0);  -1<T<0 <-> X<-1;  0<T<1 <-> X>1;  T>1 <-> X in (0,1)
    cnt = {
        "T<-1": int(pari.polsturm(h, [-1, 0])),
        "-1<T<0": int(pari.polsturm(h, pari("[-oo, -1]"))),
        "0<T<1": int(pari.polsturm(h, pari("[1, +oo]"))),
        "T>1": int(pari.polsturm(h, [0, 1])),
    }
    total = int(pari.polsturm(h))
    return cnt, total, n//2


# ---------------- 3. PART3 branch data ----------------
def branch_types():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from part3_hw import model
    out = []
    for b in (-2, 1):
        F = model(b)
        ctx = fmpz_mpoly_ctx.get(("t", "u"))
        P = ctx.from_dict(F)
        dis = P.discriminant("u")
        _, fac = dis.factor()
        lead = {i: c for (i, j), c in F.items() if j == 6}
        for f, e in fac:
            co = {int(i): int(c) for (i, j), c in f.terms()}
            deg = max(co)
            if e == 1:
                continue
            poly = [co.get(i, 0) for i in range(deg + 1)]
            if deg == 1 and (poly in ([0, 1], [0, -1], [-1, 1], [1, -1])):
                out.append((b, deg, e, "t or t-1 (absorbed by E_Q -> t-line)", None))
                continue
            kinds = Counter()
            primes_used = 0
            for p in (101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173):
                if primes_used == 2:
                    break
                fp = nmod_poly(poly, p)
                if fp.degree() != deg or fp.gcd(fp.derivative()).degree() != 0:
                    continue
                if any(c % p == 0 for c in [sum(lead.get(i, 0)*pow(t0, i, p) for i in range(15)) for t0 in range(p) if fp(t0) == 0]):
                    continue
                roots = [t0 for t0 in range(p) if fp(t0) == 0]
                if not roots:
                    continue
                primes_used += 1
                for t0 in roots:
                    cu = [sum(c*pow(t0, i, p) for (i, j), c in F.items() if j == jj) % p for jj in range(7)]
                    g = nmod_poly(cu, p)
                    for u0 in range(p):
                        if g(u0) != 0:
                            continue
                        def D(a, bb):
                            from math import perm
                            s = 0
                            for (i, j), c in F.items():
                                if i >= a and j >= bb:
                                    s += c*perm(i, a)*perm(j, bb)*pow(t0, i - a, p)*pow(u0, j - bb, p)
                            return s % p
                        if D(0, 1) != 0:
                            continue                       # simple root: unramified
                        if D(1, 0) != 0:
                            kinds["smooth, vertical tangent (ramified)"] += 1
                        else:
                            Htt, Htu, Huu = D(2, 0), D(1, 1), D(0, 2)
                            if (Htu*Htu - Htt*Huu) % p != 0 and Huu != 0:
                                kinds["ordinary node, non-vertical branches"] += 1
                            else:
                                kinds["degenerate singular point"] += 1
            out.append((b, deg, e, dict(kinds), primes_used))
    return out


def infinity_check():
    """The repeated factor t^2+6t-3 divides the leading coefficient: Newton polygon at u = infinity."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from part3_hw import model
    t, w = pari("t"), pari("w")
    q2 = t**2 + 6*t - 3
    out = []
    for b in (-2, 1):
        F = model(b)
        G = sum(c*t**i*w**(6 - j) for (i, j), c in F.items())        # w^6 F(t, 1/w), u = 1/w
        a, bb, c = (pari.polcoef(G, k, w) for k in range(3))
        d = lambda P, k: P if k == 0 else d(pari.deriv(P, t), k - 1)
        at = lambda P: pari.lift(pari.Mod(P, q2))
        assert all(at(d(a, k)) == 0 for k in range(4)) and at(d(a, 4)) != 0    # a = O(eps^4) exactly
        assert at(bb) == 0 and at(d(bb, 1)) == 0                               # b = O(eps^2)
        assert at(c) != 0
        a4, b2, c0 = pari.Mod(d(a, 4)/24, q2), pari.Mod(d(bb, 2)/2, q2), pari.Mod(c, q2)
        disc = b2**2 - 4*a4*c0
        assert pari.lift(disc) != 0                                            # two distinct branches w ~ L eps^2
        out.append(b)
    return out


def main():
    for q in (5, 29):
        for p in (3, 17):
            deg, h0, sqf, degs = modular(q, p)
            print(f"q={q} mod {p}: deg_T f_q = {deg} (full {(q*q-1)//2}), h(0)!=0 {h0}, squarefree {sqf}"
                  + (f", factor degrees {degs}" if degs else ""), flush=True)
            if p == 3:
                assert deg == (q*q - 1)//2 and sqf
    cnt, total, n = real_counts(29)
    print(f"q=29 over Q: deg f = {n}; real roots by T-interval {cnt}; Sturm total {total}", flush=True)
    assert sum(cnt.values()) == total == 70
    for row in branch_types():
        print("PART3 sextic, b, factor degree, multiplicity, local types at its roots (two primes):", row, flush=True)
    print("PART3 sextic at u = infinity over t^2+6t-3: tacnode with two distinct unramified branches for b =",
          infinity_check(), flush=True)


if __name__ == "__main__":
    main()
