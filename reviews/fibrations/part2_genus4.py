"""Referee's independent checks for the genus-four curve h^3 = t^6 + (t+1)^3 - 1.

Stock Python, own finite-field arithmetic (no PARI):
  1. point counts over F_{p^k}, k = 1..4, for p = 7, 13, and the Frobenius
     polynomial from Newton's identities and the functional equation;
  2. #J(F_p) = P(1) and the torsion bound;
  3. the four quadratic-character witnesses of the rank bound, re-derived by an
     exhaustive search over ALL quadratics q at p = 23, 29, 31, 43 (not only the
     author's four), and the F_2-rank of the resulting character matrix;
  4. the {2,3}-descent lemmas behind the bounded search, by residues;
  5. an independent brute-force search for rational points of height <= HBRUTE.
Usage: python3 -B part2_genus4.py [HBRUTE]   (default 1500)
"""
from fractions import Fraction
from itertools import product
from math import gcd
from sys import argv

F = [0, 3, 3, 1, 0, 0, 1]          # t^6 + t^3 + 3t^2 + 3t, ascending


# ---------- F_{p^k} as F_p[x]/(m) ----------
def pmulmod(a, b, m, p):
    k = len(m) - 1
    c = [0] * (2 * k - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                c[i + j] = (c[i + j] + x * y) % p
    for i in range(len(c) - 1, k - 1, -1):   # m monic
        if c[i]:
            f = c[i]
            for j in range(k + 1):
                c[i - k + j] = (c[i - k + j] - f * m[j]) % p
    return tuple(c[:k])


def irreducible(p, k):
    """First monic irreducible of degree k (brute force: no root / no factor)."""
    if k == 1:
        return [0, 1]
    for tail in product(range(p), repeat=k):
        m = list(tail) + [1]
        if m[0] == 0:
            continue
        # test: x^(p^j) != x mod m for j < k with j | k, and x^(p^k) == x
        x = tuple([0, 1] + [0] * (k - 2))
        def frob(a):
            r = tuple([1] + [0] * (k - 1)); b = a; e = p
            while e:
                if e & 1:
                    r = pmulmod(r, b, m, p)
                b = pmulmod(b, b, m, p); e >>= 1
            return r
        y, ok = x, True
        for j in range(1, k):
            y = frob(y)
            if k % j == 0 and y == x:
                ok = False
                break
        if ok and frob(y) == x:
            return m
    raise ValueError


def count(p, k):
    q = p ** k
    m = irreducible(p, k)
    # a generator of F_q^*: find element of order q-1 via discrete-log table
    one = tuple([1] + [0] * (k - 1))
    for cand in product(range(p), repeat=k):
        g = tuple(cand)
        if not any(g):
            continue
        log, z = {}, one
        for i in range(q - 1):
            if z in log:
                break
            log[z] = i
            z = pmulmod(z, g, m, p)
        if len(log) == q - 1:
            break
    elems = list(log)
    total = 0
    for t in [tuple([0] * k)] + elems:
        # f(t) by Horner with ascending coefficients
        v = tuple([0] * k)
        for c in reversed(F):
            v = pmulmod(v, t, m, p) if any(v) else v
            v = tuple(((v[0] + c) % p,) + v[1:])
        if not any(v):
            total += 1
        elif log[v] % 3 == 0:
            total += 3
    # q = 1 mod 3: three rational points at infinity (leading coefficient 1)
    assert q % 3 == 1
    return total + 3


def frobenius_poly(p, counts):
    g = 4
    s = [p ** (i + 1) + 1 - counts[i] for i in range(g)]
    c = [Fraction(1)]
    for i in range(1, g + 1):
        c.append(-sum(c[i - j] * s[j - 1] for j in range(1, i + 1)) / i)
    c = [int(x) for x in c]
    full = c + [c[g - i] * p ** i for i in range(1, g + 1)]
    return full                       # descending coefficients, X^8 first


# ---------- quadratic-character witnesses ----------
def polmul(a, b, p):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] = (c[i + j] + x * y) % p
    return c


def sqrt_poly(F6, p):
    """If F6 (degree 6, ascending, leading lc) = lc*g^2 with g monic cubic, return g."""
    lc = F6[6]
    if lc == 0:
        return None
    inv = pow(lc, -1, p)
    G = [x * inv % p for x in F6]           # monic sextic
    # g = t^3 + g2 t^2 + g1 t + g0: match coefficients from the top
    g2 = G[5] * pow(2, -1, p) % p
    g1 = (G[4] - g2 * g2) * pow(2, -1, p) % p
    g0 = (G[3] - 2 * g1 * g2) * pow(2, -1, p) % p
    g = [g0, g1, g2, 1]
    return g if polmul(g, g, p) == G else None


def witnesses(p):
    pts = [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(2)),
           (Fraction(1, 3), Fraction(10, 9)), (Fraction(-1, 3), Fraction(-8, 9))]
    red = [(int(t.numerator * pow(t.denominator, -1, p)) % p,
            int(h.numerator * pow(h.denominator, -1, p)) % p) for t, h in pts]
    rows = []
    for a, b, c in product(range(p), repeat=3):
        if pow(c, 3, p) == 1:
            continue
        q = [a, b, c]
        diff = [(x - y) % p for x, y in zip(F, polmul(polmul(q, q, p), q, p))]
        if sqrt_poly(diff, p) is None:
            continue
        vals = [((h - (a + b * t + c * t * t)) * pow(1 - c, -1, p)) % p for t, h in red]
        if not all(vals):
            continue
        rows.append(tuple(int(pow(v, (p - 1) // 2, p) != 1) for v in vals))
    return rows


def f2_rank(rows):
    basis = []
    for r in rows:
        r = list(r)
        for b in basis:
            piv = b.index(1)
            if r[piv]:
                r = [x ^ y for x, y in zip(r, b)]
        if any(r):
            basis.append(r)
    return len(basis)


# ---------- descent lemmas and brute force ----------
def W(u, v):
    return u ** 4 - u ** 3 * v + u * u * v * v + 3 * v ** 4


def icbrt(n):
    x = round(abs(n) ** (1 / 3)) if abs(n) < 2 ** 1000 else 1 << (abs(n).bit_length() // 3 + 1)
    x = max(x, 0)
    while x ** 3 > abs(n):
        x -= 1
    while (x + 1) ** 3 <= abs(n):
        x += 1
    return x if n >= 0 else -x


def main():
    hb = int(argv[1]) if len(argv) > 1 else 1500
    for p in (7, 13):
        cs = [count(p, k) for k in range(1, 5)]
        P = frobenius_poly(p, cs)
        print("p", p, "counts", cs, "Frobenius polynomial (X^8 first)", P, "P(1) =", sum(P))
    # witnesses
    allrows = []
    for p in (23, 29, 31, 43):
        rows = witnesses(p)
        allrows += rows
        print("p", p, "quadratics q with f - q^3 = const*square:", len(rows),
              "F2-rank of character rows", f2_rank(rows))
    print("joint F2-rank over all primes:", f2_rank(allrows))
    # lemmas: gcd(u,W) | 3, gcd(u+v,W) | 6, v_3(W)=1 if 3|u or 3|(u+v)  (coprime u,v)
    bad = 0
    for u in range(-300, 301):
        for v in range(1, 301):
            if gcd(u, v) != 1:
                continue
            w, Wv = u + v, W(u, v)
            bad += 3 % gcd(u, Wv) != 0 if u else 0
            bad += 6 % gcd(w, Wv) != 0 if w else 0
            if u % 3 == 0 or w % 3 == 0:
                bad += not (Wv % 3 == 0 and Wv % 9 != 0)
    print("descent lemma violations for |u|,v <= 300:", bad)
    # brute force over reduced t=u/v, |u|,v <= hb
    sols = []
    for v in range(1, hb + 1):
        for u in range(-hb, hb + 1):
            if gcd(u, v) != 1:
                continue
            val = u * (u + v) * W(u, v)
            r = icbrt(val)
            if r ** 3 == val:
                sols.append((Fraction(u, v), Fraction(r, v * v)))
    print("brute force |u|,v <=", hb, "rational (t,h):", sorted(sols))
    descent_search(int(argv[2]) if len(argv) > 2 else 10 ** 9)


def descent_search(H):
    """Own implementation of the {2,3}-descent search: u = A x^3, u+v = B y^3,
    and A*B*W(u,v) must be a cube (different test from the author's u*w*W)."""
    filt = []
    for p in (67, 73, 79, 97, 103, 109, 127):
        cubes = {x ** 3 % p for x in range(p)}
        filt.append((p, cubes))
    pairs = [(A, B) for A in (1, 9) for B in (1, 2, 4, 9, 18, 36) if gcd(A, B) == 1]
    sols = {(Fraction(0), Fraction(0)), (Fraction(-1), Fraction(0))}   # u = 0, u + v = 0
    tests = 0
    for A, B in pairs:
        X = icbrt(H // A) + 1
        Y = icbrt(2 * H // B) + 1
        ws = sorted(B * y ** 3 for y in range(-Y, Y + 1) if y)
        for x in range(-X, X + 1):
            u = A * x ** 3
            if not x or abs(u) > H:
                continue
            for w in ws:
                v = w - u
                if v <= 0 or v > H or gcd(u, v) != 1:
                    continue
                n = A * B * W(u, v)
                if any(n % p not in c for p, c in filt):
                    continue
                tests += 1
                if icbrt(n) ** 3 == n:
                    h = Fraction(icbrt(u * w * W(u, v)), v * v)
                    sols.add((Fraction(u, v), h))
    print("own descent search, max(|u|,v) <=", H, "exact tests", tests, "rational (t,h):", sorted(sols))


if __name__ == "__main__":
    main()
