"""Referee's independent 3-adic logarithms and annihilator for H : Y^2 = f(T).

Plain Python integers only (no PARI, no flint).  Arithmetic in R = (Z/3^N)[z]/(G(z)),
G a monic lift of an irreducible sextic factor of f mod 3 (an unramified sextic
extension of Z_3).  A Weierstrass point r in R (Hensel root of f) is moved to infinity:
X = 1/(T - r), W = Y X^6, F(X) = X^12 f(r + 1/X) of degree 11.  Classes are kept
translated by a random degree-5 base divisor B0 (Cantor's algorithm, every division by
a unit, asserted), so the final divisor E with [E - B0] = n*D_t reduces to B0 and
log(n D_t) is a sum of five tiny integrals.  Differentials T^j dT/Y, j = 0..4.

Usage: python3 -B part2_logs.py [N] [seed] [which_sextic]
"""

import random
import sys
from fractions import Fraction
from math import comb

N = int(sys.argv[1]) if len(sys.argv) > 1 else 12
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
WHICH = int(sys.argv[3]) if len(sys.argv) > 3 else 2
M = 3**N
NJ = 1564                                     # #J(F_3), counted in part2_tinycheck.gp

# f(T) = 2B^2 - A^2, coefficients low to high
F_T = [49, -1340, 3338, 43940, -100265, -8376, 110060, -124248, 118255, -39820, 1706, 820, -23]
# irreducible sextic factors of f mod 3 (low to high)
G1 = [1, 2, 1, 0, 0, 2, 1]                    # x^6+2x^5+x^2+2x+1
G2 = [1, 2, 0, 0, 1, 2, 1]                    # x^6+2x^5+x^4+2x+1
G = G2 if WHICH == 2 else G1
D = 6


# ---------------- ring R ----------------
def rz(c=0):
    return (c % M,) + (0,)*(D - 1)


def radd(a, b):
    return tuple((x + y) % M for x, y in zip(a, b))


def rsub(a, b):
    return tuple((x - y) % M for x, y in zip(a, b))


def rneg(a):
    return tuple((-x) % M for x in a)


def rmul(a, b):
    prod = [0]*(2*D - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                prod[i + j] += x*y
    for k in range(2*D - 2, D - 1, -1):          # reduce by monic G
        c = prod[k]
        if c:
            prod[k] = 0
            for j in range(D):
                prod[k - D + j] -= c*G[j]
    return tuple(x % M for x in prod[:D])


def rscal(a, c):
    return tuple((x*c) % M for x in a)


def unit(a):
    return any(x % 3 for x in a)


def rpow(a, e):
    out = rz(1)
    while e:
        if e & 1:
            out = rmul(out, a)
        a = rmul(a, a)
        e >>= 1
    return out


def rinv(a):
    assert unit(a), "inverse of a non-unit"
    x = rpow(a, 3**D - 2)                        # inverse modulo 3 (Fermat in F_{3^6})
    x = tuple(c % 3 for c in x)
    for _ in range(N.bit_length() + 2):          # Newton: x <- x(2 - a x)
        x = rmul(x, rsub(rz(2), rmul(a, x)))
    assert rmul(a, x) == rz(1)
    return x


def mod3(a):
    return tuple(x % 3 for x in a)


def rsqrt(a):
    """square root of a unit square, Hensel from a brute-force root mod 3."""
    assert unit(a)
    target = mod3(a)
    s = None
    for digits in range(3**D):
        cand = tuple((digits // 3**i) % 3 for i in range(D))
        if mod3(rmul(cand, cand)) == target:
            s = cand
            break
    assert s is not None, "not a square mod 3"
    inv2 = pow(2, -1, M)
    for _ in range(N + 2):
        s = rscal(radd(s, rmul(a, rinv(s))), inv2)
    assert rmul(s, s) == a
    return s


# ---------------- polynomials over R (low to high) ----------------
def pn(p):
    p = list(p)
    while p and p[-1] == rz(0):
        p.pop()
    return p


def padd(p, q):
    n = max(len(p), len(q))
    return pn([radd(p[i] if i < len(p) else rz(0), q[i] if i < len(q) else rz(0)) for i in range(n)])


def psub(p, q):
    return padd(p, [rneg(c) for c in q])


def pmul(p, q):
    if not p or not q:
        return []
    out = [rz(0)]*(len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] = radd(out[i + j], rmul(a, b))
    return pn(out)


def pscal(p, c):
    return pn([rmul(a, c) for a in p])


def pdivmod(p, q):
    q = pn(q)
    lc = q[-1]
    assert unit(lc), "division by a polynomial with non-unit leading coefficient"
    inv = rinv(lc)
    p = list(p)
    quo = [rz(0)]*max(0, len(p) - len(q) + 1)
    while len(pn(p)) >= len(q):
        p = pn(p)
        k = len(p) - len(q)
        c = rmul(p[-1], inv)
        quo[k] = c
        for i, b in enumerate(q):
            p[i + k] = rsub(p[i + k], rmul(c, b))
    return pn(quo), pn(p)


def peval(p, x):
    v = rz(0)
    for c in reversed(p):
        v = radd(rmul(v, x), c)
    return v


def pderiv(p):
    return pn([rscal(c, i) for i, c in enumerate(p)][1:])


def pxgcd_unit(a, b):
    """For a, b coprime mod 3 (unit resultant): s, t with s a + t b = 1, by Euclid with unit
    leading coefficients (asserted)."""
    r0, r1, s0, s1, t0, t1 = pn(a), pn(b), [rz(1)], [], [], [rz(1)]
    while r1:
        q, r = pdivmod(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, psub(s0, pmul(q, s1))
        t0, t1 = t1, psub(t0, pmul(q, t1))
    assert len(r0) == 1 and unit(r0[0]), "not coprime modulo 3"
    inv = rinv(r0[0])
    return pscal(s0, inv), pscal(t0, inv)


# ---------------- the odd model ----------------
def hensel_root(poly_int, start):
    p = [rz(c) for c in poly_int]
    dp = pderiv(p)
    x = start
    for _ in range(N + 2):
        x = rsub(x, rmul(peval(p, x), rinv(peval(dp, x))))
    assert peval(p, x) == rz(0)
    return x


Z_GEN = (0, 1) + (0,)*(D - 2)
r = hensel_root(F_T, Z_GEN)                    # f(r) = 0, r = z mod 3

# F(X) = sum_k f_k (rX+1)^k X^(12-k)
FX = []
lin = [rz(1), r]                                # 1 + rX
powk = [rz(1)]
for k, fk in enumerate(F_T):
    term = [rz(0)]*(12 - k) + powk
    FX = padd(FX, pscal(term, rz(fk)))
    powk = pmul(powk, lin)
FX = pn(FX)
assert len(FX) == 12 and unit(FX[-1]), "odd model of degree 11 with unit leading coefficient"
G_DEG = 5


def reduce_div(u, v):
    while len(u) - 1 > G_DEG:
        q, rem = pdivmod(psub(FX, pmul(v, v)), u)
        assert not rem
        u = q
        assert unit(u[-1]), "reduction: non-unit leading coefficient"
        u = pscal(u, rinv(u[-1]))
        v = pdivmod(pneg(v), u)[1]
    u = pscal(u, rinv(u[-1]))
    v = pdivmod(v, u)[1]
    assert not pdivmod(psub(FX, pmul(v, v)), u)[1]
    return u, v


def pneg(p):
    return [rneg(c) for c in p]


def cantor_add(D1, D2):
    """Cantor composition and reduction; requires coprime u's (or gcd(u, 2v) = 1 when doubling)."""
    (u1, v1), (u2, v2) = D1, D2
    if u1 == u2 and v1 == v2:
        c1, c2 = pxgcd_unit(u1, pscal(v1, rz(2)))        # c1 u1 + c2 (2 v1) = 1
        u = pmul(u1, u1)
        v = pdivmod(padd(pmul(pmul(c1, u1), v1), pmul(c2, padd(pmul(v1, v1), FX))), u)[1]
    else:
        s1, s2 = pxgcd_unit(u1, u2)                       # s1 u1 + s2 u2 = 1
        u = pmul(u1, u2)
        v = pdivmod(padd(pmul(pmul(s1, u1), v2), pmul(pmul(s2, u2), v1)), u)[1]
    assert not pdivmod(psub(FX, pmul(v, v)), u)[1], "composition invariant"
    return reduce_div(u, v)


def interp(xs, ys):
    """Lagrange interpolation over R at points with unit differences."""
    out = []
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        num, den = [rz(1)], rz(1)
        for j, xj in enumerate(xs):
            if j != i:
                num = pmul(num, [rneg(xj), rz(1)])
                den = rmul(den, rsub(xi, xj))
        out = padd(out, pscal(num, rmul(yi, rinv(den))))
    return out


def random_base(rng):
    xs, ws, residues = [], [], set()
    while len(xs) < 5:
        x = tuple(rng.randrange(3) for _ in range(D))
        x = tuple(c + 3*rng.randrange(M//3) for c in x)
        x = tuple(c % M for c in x)
        if x[:] == rz(0) or mod3(x) in residues:
            continue
        val = peval(FX, x)
        if not unit(val):
            continue
        try:
            w = rsqrt(val)
        except AssertionError:
            continue
        residues.add(mod3(x))
        xs.append(x)
        ws.append(w)
    u = [rz(1)]
    for x in xs:
        u = pmul(u, [rneg(x), rz(1)])
    return xs, ws, (u, interp(xs, ws))


def to_odd(t, y):
    d = rsub(rz(t), r)
    di = rinv(d)
    return di, rmul(rz(y), rpow(di, 6))


def multiple_translated(k, P, base):
    """Mumford form of [E - 5inf] = k[P - inf] + [B0 - 5inf]."""
    negbase = (base[0], pneg(base[1]))
    Zc = base
    for bit in bin(k)[2:]:
        Zc = cantor_add(Zc, Zc)
        Zc = cantor_add(Zc, negbase)
        if bit == "1":
            Zc = cantor_add(Zc, P)
    return Zc


# ---------------- tiny integrals ----------------
def inv_half_series(a, deg):
    """(1 + a(tau))^(-1/2) as a list, a with a[0] = 0, coefficients in R."""
    out = [rz(0)]*(deg + 1)
    powa = [rz(1)] + [rz(0)]*deg
    for m in range(deg + 1):
        c = Fraction((-1)**m*comb(2*m, m), 4**m)
        cm = (c.numerator*pow(c.denominator, -1, M)) % M
        for i in range(deg + 1):
            out[i] = radd(out[i], rscal(powa[i], cm))
        nxt = [rz(0)]*(deg + 1)
        for i in range(deg + 1):
            if powa[i] != rz(0):
                for j in range(1, deg + 1 - i):
                    if j < len(a) and a[j] != rz(0):
                        nxt[i + j] = radd(nxt[i + j], rmul(powa[i], a[j]))
        powa = nxt
    return out


def shift(p, x0):
    """p(x0 + tau) exactly as a polynomial in tau (no division)."""
    out = []
    lin = [x0, rz(1)]
    powl = [rz(1)]
    for c in p:
        out = padd(out, pscal(powl, c))
        powl = pmul(powl, lin)
    return out


def tiny(x0, w0, x1, deg=N + 6):
    """integrals of the five differentials from (x0,w0) to the point over x1 on the same branch."""
    Fs = shift(FX, x0)                      # F(x0 + tau)
    F0inv = rinv(Fs[0])
    a = [rz(0)] + [rmul(c, F0inv) for c in Fs[1:]]
    ser = inv_half_series(a, deg)           # (F/F0)^(-1/2)
    w0inv = rinv(w0)
    delta = rsub(x1, x0)
    assert not unit(delta)
    res = []
    for j in range(5):
        h = pscal(pmul([rz(1)] if j == 0 else powlin(j), [rz(0)]*(4 - j) + [rz(1)]), rz(-1))
        hs = shift(h, x0)
        integrand = pmul(hs, ser)[:deg + 1]
        total = rz(0)
        dpow = delta
        for k, c in enumerate(integrand):
            # c * delta^(k+1)/(k+1); delta^(k+1) divisible by 3^(k+1)
            e, m = k + 1, k + 1
            v = 0
            while m % 3 == 0:
                m //= 3
                v += 1
            term = rmul(c, dpow)
            assert all(x % 3**v == 0 for x in term)
            term = tuple(((x // 3**v) * pow(m, -1, M)) % M for x in term)
            total = radd(total, term)
            dpow = rmul(dpow, delta)
        res.append(rmul(total, w0inv))
    return res


def powlin(j):
    out = [rz(1)]
    for _ in range(j):
        out = pmul(out, [rz(1), r])          # (1 + rX)
    return out


def log_class(t, y, base):
    xs, ws, B0 = base
    P = to_odd(t, y)
    Pm = ([rneg(P[0]), rz(1)], [P[1]])
    uE, vE = multiple_translated(2*NJ, Pm, B0)
    assert [mod3(c) for c in uE] == [mod3(c) for c in B0[0]], "E does not reduce to B0"
    duE = pderiv(uE)
    logs = [rz(0)]*5
    for x0, w0 in zip(xs, ws):
        e = x0
        for _ in range(N + 2):
            e = rsub(e, rmul(peval(uE, e), rinv(peval(duE, e))))
        assert peval(uE, e) == rz(0)
        we = peval(vE, e)
        assert mod3(we) == mod3(w0), "branch"
        for j, v in enumerate(tiny(x0, w0, e)):
            logs[j] = radd(logs[j], v)
    return logs


def main():
    rng = random.Random(SEED)
    pts = [(0, 7), (1, 64), (4, 23183), (-1, 512)]
    for attempt in range(20):
        base = random_base(rng)
        try:
            rows = [log_class(t, y, base) for t, y in pts]
            break
        except AssertionError as err:
            print("base divisor rejected:", err, flush=True)
    else:
        raise SystemExit("no usable base divisor")
    out = []
    for (t, y), row in zip(pts, rows):
        # log of a Q_3-rational class: the z-components must vanish
        zval = min((next((k for k in range(N) if c % 3**(k + 1)), N) for comp in row for c in comp[1:]), default=N)
        ints = [comp[0] for comp in row]
        vals = [next((k for k in range(N) if c % 3**(k + 1)), N) for c in ints]
        out.append(ints)
        print(f"    log(n D_t) mod 3^9: {[c % 3**9 for c in ints]}", flush=True)
        print(f"P=({t},{y}): z-part vanishes mod 3^{zval}; valuations {vals}; log/3 mod 27:",
              [(c // 3) % 27 for c in ints], flush=True)
    print("log(n D_1) + log(n D_4) mod 3^10:", [(a + b) % 3**10 for a, b in zip(out[1], out[2])])
    mat = [[(c // 3) % 9 for c in row] for row in out]
    author = [[5, 8, 3, 6, 2], [7, 3, 8, 2, 2], [0, 1, 5, 5, 2], [6, 0, 4, 7, 3]]
    print("referee matrix (logs of n D_t divided by 3, mod 9):", mat)
    print("equal to the author's matrix:", mat == author)
    # maximal minors and annihilator from these exact integers (mod 3^(N-1))
    big = [[c // 3 for c in row] for row in out]
    minors = []
    for drop in range(5):
        cols = [k for k in range(5) if k != drop]
        sub = [[big[i][c] for c in cols] for i in range(4)]
        minors.append(((-1)**drop*det4(sub)) % 3**(N - 3))
    vals = [next((k for k in range(N - 3) if m % 3**(k + 1)), "high") for m in minors]
    print("alternating maximal minors mod 3^%d:" % (N - 3), minors, "valuations", vals)
    ann = [(m // 3) % 3 for m in minors]
    print("annihilator (cofactors / 3) mod 3:", ann, "constant coefficient unit:", ann[0] % 3 != 0)
    for row in big:
        assert sum(a*b for a, b in zip(minors, row)) % 3**(N - 3) == 0


def det4(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1)**j*m[0][j]*det4([row[:j] + row[j+1:] for row in m[1:]]) for j in range(len(m)))


if __name__ == "__main__":
    main()
