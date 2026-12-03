"""Referee's independent check of rank J(G)(K) >= 3, K = Q(sqrt 2).

G: V^2 = (A(T) + sqrt2 B(T)) / (1 + sqrt2), D_t = [(t,V_t) - (t,-V_t)], t = 0, 1, 4.
Plain-Python polynomials mod p and the referee's own Cantor composition and
reduction (no flint, no PARI), own point counts over F_p and F_{p^2}.
At split primes p with 3 || #J(F_p), the classes are pushed into the 3-part
by multiplication by #J/3 and read as F_3-coordinates.

Usage: python3 -B rankG.py
"""

from itertools import product

A = [1, 52, -26, -12, 1]          # T^4 + 52T^3 - 26T^2 - 12T + 1 (low to high)
B = [1, -12, -26, 52, 1]


def pmul(a, b, p):
    out = [0]*(len(a) + len(b) - 1) if a and b else []
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x*y) % p
    return norm(out)


def norm(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def padd(a, b, p):
    n = max(len(a), len(b))
    return norm([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)])


def pneg(a, p):
    return [(-x) % p for x in a]


def pscale(a, c, p):
    return norm([x*c % p for x in a])


def pdivmod(a, b, p):
    a = list(a)
    inv = pow(b[-1], -1, p)
    q = [0]*max(0, len(a) - len(b) + 1)
    while len(norm(a)) >= len(b):
        a = norm(a)
        k = len(a) - len(b)
        c = a[-1]*inv % p
        q[k] = c
        for i, y in enumerate(b):
            a[i + k] = (a[i + k] - c*y) % p
    return norm(q), norm(a)


def pxgcd(a, b, p):
    """g = s a + t b with g monic (or zero)."""
    r0, r1, s0, s1, t0, t1 = norm(a), norm(b), [1], [], [], [1]
    while r1:
        q, r = pdivmod(r0, r1, p)
        r0, r1 = r1, r
        s0, s1 = s1, padd(s0, pneg(pmul(q, s1, p), p), p)
        t0, t1 = t1, padd(t0, pneg(pmul(q, t1, p), p), p)
    if not r0:
        return [], s0, t0
    c = pow(r0[-1], -1, p)
    return pscale(r0, c, p), pscale(s0, c, p), pscale(t0, c, p)


def peval(a, x, p):
    v = 0
    for c in reversed(a):
        v = (v*x + c) % p
    return v


def cantor_add(D1, D2, f, p, g=2):
    a1, b1 = D1
    a2, b2 = D2
    d0, e1, e2 = pxgcd(a1, a2, p)
    d, c1, c2 = pxgcd(d0, padd(b1, b2, p), p)
    s1, s2, s3 = pmul(c1, e1, p), pmul(c1, e2, p), c2
    dd = pmul(d, d, p)
    a, r = pdivmod(pmul(a1, a2, p), dd, p)
    assert not r
    num = padd(padd(pmul(pmul(s1, a1, p), b2, p), pmul(pmul(s2, a2, p), b1, p), p),
               pmul(s3, padd(pmul(b1, b2, p), f, p), p), p)
    b, r = pdivmod(num, d, p)
    assert not r
    b = pdivmod(b, a, p)[1]
    while len(a) - 1 > g:
        a, r = pdivmod(padd(f, pneg(pmul(b, b, p), p), p), a, p)
        assert not r
        b = pdivmod(pneg(b, p), a, p)[1]
    a = pscale(a, pow(a[-1], -1, p), p)
    b = pdivmod(b, a, p)[1]
    assert not pdivmod(padd(f, pneg(pmul(b, b, p), p), p), a, p)[1]
    return a, b


ZERO = ([1], [])


def cantor_mul(k, D, f, p):
    out, base = ZERO, D
    while k:
        if k & 1:
            out = cantor_add(out, base, f, p)
        base = cantor_add(base, base, f, p)
        k >>= 1
    return out


def chi(x, p):
    x %= p
    return 0 if x == 0 else (1 if pow(x, (p - 1)//2, p) == 1 else -1)


def sextic(p, r):
    """(A + r B)/(1 + r) mod p with A, B the full degree-6 polynomials."""
    Aq = pmul([1, -2, 5], A, p)            # (5T^2-2T+1) * quartic, low-to-high
    Bq = pmul([5, -2, 1], B, p)
    return pscale(padd(Aq, pscale(Bq, r, p), p), pow(1 + r, -1, p), p)


def jac_order(h, p):
    """#J(F_p) for y^2 = h (sextic or quintic) via N1, N2 on the smooth model."""
    deg = len(h) - 1
    inf1 = (1 + chi(h[-1], p)) if deg == 6 else 1
    N1 = inf1 + sum(1 + chi(peval(h, x, p), p) for x in range(p))
    n = next(i for i in range(2, p) if chi(i, p) == -1)       # F_{p^2} = F_p(sqrt n)
    inf2 = 2 if deg == 6 else 1                               # lead is a square in F_{p^2}
    N2 = inf2
    for a, b in product(range(p), repeat=2):
        u, v = 0, 0
        for c in reversed(h):
            u, v = (u*a + n*v*b + c) % p, (u*b + v*a) % p
        N2 += 1 + chi(u*u - n*v*v, p)                         # norm character
    return (N1*N1 + N2)//2 - p


def rows_at(p, r):
    h = sextic(p, r)
    if len(h) != 7:
        return None
    # squarefree test: gcd(h, h') = 1
    dh = norm([(i*c) % p for i, c in enumerate(h)][1:])
    if len(pxgcd(h, dh, p)[0]) > 1:
        return None
    order = jac_order(h, p)
    if order % 3 or order % 9 == 0:
        return order, None
    roots = [x for x in range(p) if peval(h, x, p) == 0 and x not in (0, 1, 4)]
    if not roots:
        return order, None
    rho = roots[0]
    # quintic model: T = rho + 1/u, F(u) = u^6 h(rho + 1/u), V = y / u^3
    F = [0]*7
    for i, c in enumerate(h):
        # c (rho u + 1)^i u^(6-i)
        poly = [1]
        for _ in range(i):
            poly = pmul(poly, [1, rho], p)            # (1 + rho u)
        poly = [0]*(6 - i) + poly
        F = padd(F, pscale(poly, c, p), p)
    F = norm(F)
    assert len(F) == 6
    assert jac_order(F, p) == order
    pts = []
    for t, (v0, v1) in ((0, (1, -2)), (1, (8, 0)), (4, (235, -198))):
        Vt = (v0 + v1*r) % p
        assert Vt*Vt % p == peval(h, t, p)
        u = pow((t - rho) % p, -1, p)
        y = Vt*pow(u, 3, p) % p
        assert y*y % p == peval(F, u, p)
        D = ([(-u) % p, 1], [y])                        # the point (u, y)
        D = cantor_add(D, D, F, p)                      # 2P - 2inf = P - iota(P)
        pts.append(D)
    assert cantor_mul(order, pts[0], F, p) == ZERO
    imgs = [cantor_mul(order//3, D, F, p) for D in pts]
    base = next((D for D in imgs if D != ZERO), None)
    if base is None:
        return order, (0, 0, 0)
    neg = (base[0], pneg(base[1], p))
    assert cantor_add(base, base, F, p) == neg and cantor_add(base, neg, F, p) == ZERO
    return order, tuple(0 if D == ZERO else 1 if D == base else 2 for D in imgs)


def rank3(rows):
    rows = [list(r) for r in rows]
    rank, col = 0, 0
    for col in range(3):
        piv = next((i for i in range(rank, len(rows)) if rows[i][col] % 3), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = 1 if rows[rank][col] % 3 == 1 else 2
        rows[rank] = [x*inv % 3 for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                c = rows[i][col]
                rows[i] = [(x - c*y) % 3 for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def main():
    # The report's three primes and the torsion prime.
    for p, r, want in ((7, 3, 87), (47, 7, 2937), (79, 9, 5289), (7, 4, 55)):
        out = rows_at(p, r)
        print("p, sqrt2, #J, F_3 row:", p, r, out, flush=True)
        assert out[0] == want
    printed = [rows_at(p, r)[1] for p, r in ((7, 3), (47, 7), (79, 9))]
    assert rank3(printed) == 3
    # More split primes: every row found is consistent with rank 3 (independent selection).
    found = []
    for p in range(7, 400):
        if any(p % k == 0 for k in range(2, int(p**0.5) + 1)) or chi(2, p) != 1:
            continue
        for r in range(p):
            if r*r % p == 2:
                out = rows_at(p, r)
                if out and out[1] is not None and any(out[1]):
                    found.append((p, r, out[0], out[1]))
    print("split primes < 400 with 3 || #J and a usable root:", len(found))
    for item in found:
        print("   ", item)
    print("rank over F_3 of all rows:", rank3([x[3] for x in found]))
    # Torsion: J(K)_tors injects into J(F_7) at both primes over 7: orders 87 and 55.
    print("gcd of the two orders over 7:", __import__("math").gcd(87, 55))


if __name__ == "__main__":
    main()
