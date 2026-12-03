"""Referee's independent checks for PART5 (no GL_2-type or CM structure).

1. H_5 at 5 and 11: own point counts over F_{p^k}, k <= 5 (flint finite fields), Newton
   identities, the Weil polynomial, its irreducibility, the real-trace quintic R with
   P(x) = x^5 R(x + p/x), the subfields of Q(pi) and the quintic field discriminants.
2. H_29: f from x([q]P) = 2x(P) (no square roots; normalised by f(0) = 2q^2-1), Hasse-Witt
   factor degrees at 3, 5, 7 and the subset-sum intersection; the integer M of section 2.
3. Triangles at 179 and 109 with the referee's own sextic model (part3_hw.py) and its own
   discriminant: single double root of D_b, the ordinary node, regularity, cycle types.
Usage: python3 -B part5_ref.py
"""

from itertools import product
from math import gcd
from pathlib import Path
import sys

from cypari2 import Pari
from flint import fmpz_mpoly_ctx, fmpz_poly, fq_default_ctx, nmod_mat, nmod_poly

pari = Pari()
pari.default("nbthreads", 1)
pari.allocatemem(256 << 20, silent=True)

F5 = [49, -1340, 3338, 43940, -100265, -8376, 110060, -124248, 118255, -39820, 1706, 820, -23]  # 2B^2-A^2, low->high


# ---------------- 1. H_5 ----------------
def count(coeffs, p, k):
    K = fq_default_ctx(p, k, "a")
    cs = [K(c % p) for c in reversed(coeffs)]
    total = 0
    for digits in product(range(p), repeat=k):
        x = K(list(digits))
        v = K(0)
        for c in cs:
            v = v*x + c
        total += 1 if v == 0 else (2 if v.is_square() else 0)
    total += 2 if K(coeffs[-1] % p).is_square() else 0     # even degree: points at infinity
    return total


def weil(coeffs, p, g=5):
    Ns = [count(coeffs, p, k) for k in range(1, g + 1)]
    s = [p**k + 1 - n for k, n in enumerate(Ns, 1)]
    c = [1]
    for k in range(1, g + 1):
        v = -sum(c[k - j]*s[j - 1] for j in range(1, k + 1))
        assert v % k == 0
        c.append(v//k)
    full = c + [p**j*c[g - j] for j in range(1, g + 1)]      # x^10 + c1 x^9 + ...
    return Ns, c[1:], full


def h5():
    x, y = pari("x"), pari("y")
    discs = {}
    for p in (5, 11):
        Ns, cs, full = weil(F5, p)
        P = pari.Pol(full)
        assert P == pari.hyperellcharpoly(pari.Polrev(F5)*pari.Mod(1, p))
        irr = bool(pari.polisirreducible(P))
        # real trace quintic: P(x) = x^5 R(x + p/x)
        R = pari.factor(pari.polresultant(P, x**2 - y*x + p, x))[0][0]
        R = pari.subst(R, y, x)
        assert pari.poldegree(R) == 5
        check = x**5*pari.subst(R, x, x + p/x) - P
        quad = len(pari.nfsubfields(P, 2))
        quint = pari.nfsubfields(P, 5)
        disc = int(pari.nfdisc(R))
        same = len(quint) == 1 and pari.nfisisom(quint[0][0], R) != 0
        discs[p] = disc
        print(f"H_5 p={p}: counts {Ns}; c1..c5 {cs}; irreducible {irr}; c1 mod p != 0 {cs[0] % p != 0};"
              f" quadratic subfields {quad}; quintic subfields {len(quint)} (= Q[y]/R: {same}); R = {R};"
              f" field disc {disc}; x^5 R(x+p/x) = P: {pari.simplify(check) == 0}", flush=True)
        assert irr and quad == 0 and same and cs[0] % p
    assert discs[5] != discs[11]
    return discs


# ---------------- 2. H_29 ----------------
def f_pell(q):
    E = pari.ellinit([-1, 0])
    num, den = E.ellxn(q)
    x = pari("x")
    g, r = pari.divrem(num - 2*x*den, x)
    assert r == 0
    n = int(pari.poldegree(g))
    h = [int(pari.polcoef(g, 2*j)) for j in range(n//2 + 1)]        # g(x) = h(x^2)
    f = list(reversed(h))                                              # f(T) ~ T^deg h(1/T)
    c0 = 2*q*q - 1
    from fractions import Fraction
    scale = Fraction(c0, f[0])
    f = [Fraction(v)*scale for v in f]
    assert all(v.denominator == 1 for v in f)
    f = [int(v) for v in f]
    assert f[-1] == 2 - q*q, f[-1]
    return f


def hasse_witt_degrees(f, p, g):
    fp = nmod_poly([v % p for v in f], p)
    assert fp.degree() == len(f) - 1 and fp.gcd(fp.derivative()).degree() == 0
    h = fp**((p - 1)//2)
    mat = nmod_mat([[int(h[p*j - i]) if 0 <= p*j - i <= h.degree() else 0 for i in range(1, g + 1)]
                    for j in range(1, g + 1)], p)
    P = mat.charpoly()
    degs = []
    for fac, e in P.factor()[1]:
        if fac[0] == 0:
            continue
        degs += [fac.degree()]*e
    return sorted(degs)


def homog(f, a, b):
    v, bp = 0, 1
    for c in reversed(f):
        v = v*a + c*bp
        bp *= b
    return v


def h29():
    q, g = 29, 209
    f = f_pell(q)
    assert len(f) - 1 == 420
    want = {3: [1, 2, 2, 2, 9, 12, 35, 56, 90], 5: [1, 2, 18, 29, 36, 37, 86], 7: [23, 41, 145]}
    left = set(range(1, 105))
    for p, w in want.items():
        ds = hasse_witt_degrees(f, p, g)
        sums = {0}
        for d in ds:
            sums |= {s + d for s in sums}
        left &= sums
        print(f"H_29 p={p}: Hasse-Witt nonzero factor degrees {ds} (sum {sum(ds)}; table {ds == w});"
              f" possible d<=104 left {len(left)}", flush=True)
        assert ds == w and sum(ds) == g
    assert not left
    a, b = 4*q*q - 2, q*q - 2
    df = [i*f[i] for i in range(1, len(f))]
    N = gcd(homog(f, a, b), homog(df, a, b))
    assert N % b == 0
    M = N//b
    print(f"H_29 node integer: M has {M.bit_length()} bits; gcd(M, 6q(2q^2-1)(q^2-2)) = "
          f"{gcd(M, 6*q*(2*q*q - 1)*(q*q - 2))}; M > 1: {M > 1}", flush=True)
    assert M > 1 and gcd(M, 6*q*(2*q*q - 1)*(q*q - 2)) == 1
    # the exponent identity behind 'the only repeated root is a/b, of multiplicity two'
    xs = pari("x")
    lhs = 4*(xs**3 - xs) - q*q*((2*xs)**3 - 2*xs)
    assert lhs == -2*xs*(a*xs**2 - b)
    return M.bit_length()


# ---------------- 3. triangles ----------------
def triangles():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from part3_hw import model
    for b, p, t0, u0, spec in ((-2, 179, 36, 172, (4, 2)), (1, 109, 32, 15, (3, 2))):
        F = model(b)
        ctx = fmpz_mpoly_ctx.get(("t", "u"))
        Fm = ctx.from_dict(F)
        _, fac = Fm.discriminant("u").factor()
        Db = [g for g, e in fac if e == 1]
        assert len(Db) == 1
        Db = {int(i): int(c) for (i, j), c in Db[0].terms()}
        D = fmpz_poly([Db.get(i, 0) for i in range(max(Db) + 1)])
        assert D.degree() == 54
        Dp = nmod_poly([int(c) % p for c in D.coeffs()], p)
        sh = Dp.gcd(Dp.derivative())
        vdisc = int(pari.valuation(pari.poldisc(pari.Pol(list(reversed([int(c) for c in D.coeffs()])))), p))
        ok_D = (Dp.degree() == 54 and int(Dp(0)) != 0 and int(Dp(1)) != 0 and sh.degree() == 1 and int(sh(t0)) == 0)
        # repeated (non-branching) discriminant factors do not vanish at t0
        others = all(int(nmod_poly([int(c) % p for c in
                     fmpz_poly([dict(((int(i), int(j)), int(c)) for (i, j), c in g.terms()).get((k, 0), 0)
                                for k in range(1 + max(int(i) for (i, j), c in g.terms()))]).coeffs()], p)(t0)) != 0
                     for g, e in fac if e > 1)
        fib = nmod_poly([sum(c*pow(t0, i, p) for (i, j), c in F.items() if j == jj) % p for jj in range(7)], p)
        g2 = fib.gcd(fib.derivative())
        lead_unit = fib.degree() == 6
        one_double = g2.degree() == 1 and int(g2(u0)) == 0
        def D_(a1, b1):
            from math import perm
            return sum(c*perm(i, a1)*perm(j, b1)*t0**(i - a1)*u0**(j - b1) for (i, j), c in F.items()
                       if i >= a1 and j >= b1)
        node = all(D_(*ab) % p == 0 for ab in ((0, 0), (1, 0), (0, 1)))
        hess = (D_(1, 1)**2 - D_(2, 0)*D_(0, 2)) % p
        reg = (D_(0, 0)//p) % p
        cyc = []
        for tt in spec:
            v = nmod_poly([sum(c*pow(tt, i, p) for (i, j), c in F.items() if j == jj) % p for jj in range(7)], p)
            cyc.append(sorted(fa.degree() for fa, e in v.factor()[1]) if v.degree() == 6 and
                       v.gcd(v.derivative()).degree() == 0 else None)
        print(f"triangle b={b} p={p}: D_b mod p degree 54, nonzero at 0,1, single double root at t0={t0}: {ok_D};"
              f" v_p(disc D_b) = {vdisc}; repeated discriminant factors nonzero at t0: {others};"
              f" leading u-coefficient unit: {lead_unit}; one double root u0={u0}: {one_double};"
              f" F=F_t=F_u=0: {node}; Hessian discriminant {hess}; F/p mod p {reg};"
              f" cycle types at t={spec}: {cyc}", flush=True)
        assert ok_D and others and lead_unit and one_double and node and hess and reg and cyc == [[6], [1, 5]]


def main():
    h5()
    h29()
    triangles()


if __name__ == "__main__":
    main()


def explicit_node_prime(limit=2*10**6):
    """Optional: a small prime factor p of M, and a direct check that f mod p has exactly one
    double root (at a/b) and no other repeated root."""
    q = 29
    f = f_pell(q)
    a, b = 4*q*q - 2, q*q - 2
    df = [i*f[i] for i in range(1, len(f))]
    M = gcd(homog(f, a, b), homog(df, a, b))//b
    fac = pari.factor(M, limit)
    small = [int(pr) for pr, e in zip(fac[0], fac[1]) if int(pr) < limit and int(pari.isprime(pr))]
    for p in small:
        fp = nmod_poly([v % p for v in f], p)
        g = fp.gcd(fp.derivative())
        cof = fp // ((nmod_poly([-a*pow(b, -1, p) % p, 1], p))**2)
        print(f"H_29 explicit node prime p={p}: deg f mod p {fp.degree()}, gcd(f,f') degree {g.degree()},"
              f" root a/b: {int(g(a*pow(b, -1, p) % p)) == 0}, cofactor squarefree and nonzero at a/b:"
              f" {cof.gcd(cof.derivative()).degree() == 0 and int(cof(a*pow(b, -1, p) % p)) != 0}", flush=True)
    if not small:
        print(f"H_29: no prime factor of M below {limit} (existence of p | M suffices for the proof)", flush=True)


if __name__ == "__main__" and "--explicit" in sys.argv:
    explicit_node_prime()
