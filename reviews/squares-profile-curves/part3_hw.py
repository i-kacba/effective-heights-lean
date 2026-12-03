"""Referee's independent model and Hasse-Witt certificates for PART3 (genus-25 constituents).

1. Derive F_b(t,u) from the definition in PART3 section 1 with the referee's own chord-and-
   tangent law on (1-t)v^2 = u^3 - t u, Q = (1,1), and compare with the author's model.
2. Hasse-Witt matrix of a curve of bidegree (M,N) in P^1 x P^1:  H^1(O) has basis t^-i u^-j,
   1<=i<M, 1<=j<N; entries are coefficients of t^(p i - k) u^(p j - l) in F^(p-1).  Computed with
   flint nmod_mpoly powers (a different code path from the author's packed univariate powers),
   and first validated against brute-force point counts on random smooth bidegree-(3,2) curves.
3. Certificates: J(U) for 235 at 193, 241 and for 253 at 257; the second genus-25 constituent
   (character 011, radical (1-t)u) for 235 at 73 and for 253 at 17, 41, via the odd-odd block
   of F_b(1 - Z^2, w^2).  Factors whose roots are 0 or roots of unity of order <= 2 g_a are
   discarded (singular contributions, PART3 section 4); the rest must have total degree = dim.

Usage: python3 -B part3_hw.py [--compare]
"""

import random
import sys
from itertools import product
from pathlib import Path

import sympy as sp
from flint import fmpz_mpoly_ctx, nmod_mpoly_ctx, nmod_mat, nmod_poly

t, u, v = sp.symbols("t u v")


# ---------------- 1. the sextic model ----------------
def chord(P, R):
    """x and v of P+R on (1-t) v^2 = u^3 - t u (P != +-R)."""
    (x1, y1), (x2, y2) = P, R
    lam = (y2 - y1)/(x2 - x1)
    x3 = sp.cancel((1 - t)*lam**2 - x1 - x2)
    return x3, sp.cancel(-(lam*(x3 - x1) + y1))


def double(P):
    x1, y1 = P
    lam = (3*x1**2 - t)/(2*(1 - t)*y1)
    x3 = sp.cancel((1 - t)*lam**2 - 2*x1)
    return x3, sp.cancel(-(lam*(x3 - x1) + y1))


def model(b):
    Q = (sp.Integer(1), sp.Integer(1))
    Q2 = double(Q)
    Q3 = chord(Q2, Q)
    # sanity: points on the curve
    for X, Y in (Q2, Q3):
        assert sp.cancel((1 - t)*Y**2 - (X**3 - t*X)) == 0
    k, yk = Q3
    l, yl = Q2[0], -Q2[1]                      # -2Q
    def xsum(xp, yp):                          # x(R+P) - x(R), R = (u, v)
        return (1 - t)*((v - yp)/(u - xp))**2 - u - xp - u
    expr = sp.together(xsum(k, yk) + b*xsum(l, yl))
    num = sp.expand(sp.numer(expr))
    # eliminate v using v^2 = (u^3 - t u)/(1 - t): num = m0 + v m1 (+ v^2 ...)
    poly_v = sp.Poly(num, v)
    red = 0
    for (e,), c in poly_v.terms():
        red += c*((u**3 - t*u)/(1 - t))**(e//2)*(v if e % 2 else 1)
    red = sp.expand(sp.numer(sp.together(red)))
    m0 = red.coeff(v, 0)
    m1 = red.coeff(v, 1)
    res = sp.expand(sp.numer(sp.together(m0**2 - m1**2*(u**3 - t*u)/(1 - t))))
    ctx = fmpz_mpoly_ctx.get(("t", "u"))
    P = ctx.from_dict({(int(i), int(j)): int(c) for (i, j), c in sp.Poly(res, t, u).terms()})
    _, fac = P.factor()
    big = [g for g, e in fac if g.degrees() == (14, 6)]
    assert len(big) == 1, [g.degrees() for g, e in fac]
    F = big[0]
    return {(int(i), int(j)): int(c) for (i, j), c in F.terms()}


# ---------------- 2. Hasse-Witt matrices ----------------
def power_coeffs(F, p, wanted):
    ctx = nmod_mpoly_ctx.get(("t", "u"), modulus=p)
    G = ctx.from_dict({k: c % p for k, c in F.items()})
    Gp = G**(p - 1)
    d = {tuple(int(e) for e in k): int(c) for k, c in Gp.terms()}
    return {w: d.get(w, 0) for w in wanted}


def hasse_witt(F, M, N, p, ti=None, uj=None, tscale=1, uscale=1):
    """HW matrix on the block spanned by t^-i u^-j, i in ti, j in uj (defaults: full),
    for the curve G(T,W) = F(T^tscale, W^uscale) of bidegree (M*tscale, N*uscale)."""
    ti = ti or list(range(1, M*tscale))
    uj = uj or list(range(1, N*uscale))
    idx = [(i, j) for i in ti for j in uj]
    wanted = set()
    entries = {}
    for (i, j) in idx:
        for (k, l) in idx:
            a, b = p*i - k, p*j - l
            if a % tscale or b % uscale or a < 0 or b < 0:
                entries[(i, j, k, l)] = None
            else:
                entries[(i, j, k, l)] = (a//tscale, b//uscale)
                wanted.add((a//tscale, b//uscale))
    co = power_coeffs(F, p, wanted)
    mat = [[(co[entries[(i, j, k, l)]] if entries[(i, j, k, l)] is not None else 0)
            for (k, l) in idx] for (i, j) in idx]
    return nmod_mat(mat, p)


def retained(Hm, p, bound):
    z = nmod_poly([0, 1], p)
    keep = []
    for f, e in Hm.charpoly().factor()[1]:
        if f[0] == 0:
            continue
        if any(z.pow_mod(n, f) == 1 for n in range(1, bound + 1)):
            continue
        keep += [f.degree()]*e
    return sorted(keep)


def subset_sums(degs):
    s = {0}
    for d in degs:
        s |= {x + d for x in s}
    return s


# ---------------- validation of the HW formula ----------------
def count_points(F, M, N, q, p):
    """points of the bihomogenised F on P^1 x P^1 over F_q (q = p or p^2)."""
    from flint import fq_default_ctx
    K = fq_default_ctx(p, 1 if q == p else 2, "a")
    elems = [K(list(d)) for d in product(range(p), repeat=(1 if q == p else 2))]
    pts = [(e, K(1)) for e in elems] + [(K(1), K(0))]
    total = 0
    for (t0, t1) in pts:
        for (u0, u1) in pts:
            val = K(0)
            for (i, j), c in F.items():
                val += K(c)*(t0**i)*(t1**(M - i))*(u0**j)*(u1**(N - j))
            total += (val == 0)
    return total


def validate(p, trials=6, seed=3):
    rng = random.Random(seed)
    ok = 0
    for _ in range(trials):
        F = {(i, j): rng.randrange(p) for i in range(4) for j in range(3)}
        N1 = count_points(F, 3, 2, p, p)
        N2 = count_points(F, 3, 2, p*p, p)
        a1 = N1 - p - 1                      # L(T) = 1 + c1 T + c2 T^2 + ...
        c1 = N1 - (p + 1)
        s2 = N2 - (p*p + 1)
        c2 = (c1*c1 + s2)//2
        Hm = hasse_witt(F, 3, 2, p)
        cp = Hm.charpoly()                   # x^2 - tr x + det
        tr, det = (-int(cp[1])) % p, int(cp[0]) % p
        # det(1 - T H) = 1 - tr T + det T^2 must equal L(T) mod p
        if (c1 + tr) % p == 0 and (c2 - det) % p == 0:
            ok += 1
    return ok


def main():
    # validation (a singular random curve could fail; smooth ones must all pass)
    for p in (11, 13):
        print(f"HW formula vs point counts, random bidegree-(3,2) curves mod {p}: {validate(p)}/6 agree", flush=True)
    models = {b: model(b) for b in (-2, 1)}
    for b, F in models.items():
        print(f"b={b}: derived F_b of bidegree (14,6) with {len(F)} terms", flush=True)
    if "--compare" in sys.argv:
        root = Path(__file__).resolve().parents[2]
        sys.path.insert(0, str(root/"squares/profile-curves"))
        from part3_sextic import sextic, terms
        for b, F in models.items():
            other = terms(sextic(b))
            same = F == other or F == {k: -c for k, c in other.items()}
            print(f"b={b}: identical (up to sign) to the author's model: {same}", flush=True)
            assert same
    # J(U): full 65-dimensional H^1 of the (14,6) model; bound 2 g_a = 130
    certs = {-2: [193, 241], 1: [257]}
    for b, primes in certs.items():
        F = models[b]
        allowed = set(range(1, 13))
        for p in primes:
            Hm = hasse_witt(F, 14, 6, p)
            ds = retained(Hm, p, 130)
            print(f"J(U) b={b} p={p}: retained degrees {ds} (sum {sum(ds)})", flush=True)
            assert sum(ds) == 25
            allowed &= subset_sums(ds)
        print(f"J(U) b={b}: possible proper subfactor dimensions <= 12: {sorted(allowed)}", flush=True)
        assert not allowed
    # character 011: radical (1-t)u.  F'(z,u) = F_b(1-z, u); block Z^-i w^-j, i, j odd,
    # on G(Z,w) = F'(Z^2, w^2) of bidegree (28,12); g_a = 27*11 = 297, bound 594.
    certs011 = {-2: [73], 1: [17, 41]}
    for b, primes in certs011.items():
        F = models[b]
        Fz = {}
        for (i, j), c in F.items():                   # t = 1 - z
            for k in range(i + 1):
                key = (k, j)
                Fz[key] = Fz.get(key, 0) + c*sp.binomial(i, k)*(-1)**k
        Fz = {k: int(c) for k, c in Fz.items() if c}
        allowed = set(range(1, 13))
        for p in primes:
            Hm = hasse_witt(Fz, 14, 6, p, ti=list(range(1, 28, 2)), uj=list(range(1, 12, 2)),
                            tscale=2, uscale=2)
            ds = retained(Hm, p, 594)
            print(f"character 011 b={b} p={p}: retained degrees {ds} (sum {sum(ds)})", flush=True)
            assert sum(ds) == 25
            k = 1 if p % 8 == 1 else 4
            parts = []
            for d0 in ds:
                g = __import__("math").gcd(d0, k)
                parts += [d0//g]*g
            allowed &= subset_sums(parts)
        print(f"character 011 b={b}: possible proper subfactor dimensions <= 12: {sorted(allowed)}", flush=True)
        assert not allowed


if __name__ == "__main__":
    main()
