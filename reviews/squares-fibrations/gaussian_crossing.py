"""Referee's independent check of the cross-axis gcd of squares/fibrations/GAUSSIAN.md §3:
gcd(m^2 - D^2, m^2 - S^2) = 1 on every deficient primitive board with profile (2,3,5) or (2,5,3).

At a prime p dividing an edge on each axis, primitivity gives p >= 5, p not dividing m; normalise
m = 1, so D = +-1 and S = +-1 mod p.  Brute force, for every prime 5 <= p <= 200000 and all four sign
cases (no appeal to the report's rational torsion values):
  1. every nonzero cell 1 + iS + jD is a square mod p;
  2. the marks P_i = (1 + iS, y_i) on y^2 = x^3 - D^2 x (rows i = -1, 0, 1, y_i^2 = prod of the row
     cells) satisfy c_- P_- +- c_0 P_0 +- c_+ P_+ = O in E(F_p) for some signs and square roots
     (the reduction of the exact axial relation);
  3. for the survivors, the Gaussian torus test: with corner roots normalised by the centre root,
     rho = ((1-i) l_1 + (1+i) r_1)/2 (diagonal (-1,-1) -> (1,1)), sigma likewise for (-1,1) -> (1,-1),
     rho*sigma (or i*rho*sigma) must be a square in the split torus for some choice of signs.
Pure Python.  Run: python3 -I gaussian_crossing.py
"""
from itertools import product


def primes(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def sqrt_mod(a, p):
    a %= p
    if a == 0:
        return 0
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) == 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    return r


def add(P, Q, A, p):  # y^2 = x^3 + A x
    if P is None:
        return Q
    if Q is None:
        return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0:
        return None
    if P == Q:
        lam = (3 * P[0] * P[0] + A) * pow(2 * P[1], -1, p) % p
    else:
        lam = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, p) % p
    x3 = (lam * lam - P[0] - Q[0]) % p
    return x3, (lam * (P[0] - x3) - P[1]) % p


def mul(n, P, A, p):
    R, Q = None, P
    while n:
        if n & 1:
            R = add(R, Q, A, p)
        Q = add(Q, Q, A, p)
        n >>= 1
    return R


def neg(P, p):
    return None if P is None else (P[0], (-P[1]) % p)


def relation_ok(c, D, S, p):
    A = (-D * D) % p
    marks = []
    for i in (-1, 0, 1):
        x = (1 + i * S) % p
        y = sqrt_mod(x * (x * x - D * D), p)
        if y is None:
            return False
        marks.append((x, y))
    for e0, e1 in product((1, -1), repeat=2):
        tot = mul(c[0], marks[0], A, p)
        P0 = mul(c[1], marks[1], A, p)
        P1 = mul(c[2], marks[2], A, p)
        tot = add(tot, P0 if e0 == 1 else neg(P0, p), A, p)
        tot = add(tot, P1 if e1 == 1 else neg(P1, p), A, p)
        if tot is None:
            return True
    return False


def gaussian_ok(D, S, p):
    i0 = sqrt_mod(-1, p)
    cells = {(i, j): (1 + i * S + j * D) % p for i in (-1, 0, 1) for j in (-1, 0, 1)}
    root = {k: sqrt_mod(v, p) for k, v in cells.items()}
    half = pow(2, -1, p)
    for ii in (i0, p - i0):
        for sg in product((1, -1), repeat=4):
            l1, r1 = sg[0] * root[(-1, -1)], sg[1] * root[(1, 1)]
            l2, r2 = sg[2] * root[(-1, 1)], sg[3] * root[(1, -1)]
            rho = ((1 - ii) * l1 + (1 + ii) * r1) * half % p
            sig = ((1 - ii) * l2 + (1 + ii) * r2) * half % p
            for tw in (1, ii):
                v = tw * rho * sig % p
                if v and pow(v, (p - 1) // 2, p) == 1:
                    return True
    return False


if __name__ == "__main__":
    LIMIT = 200000
    ok = True
    for name, c in (("(2,3,5)", (2, 3, 5)), ("(2,5,3)", (2, 5, 3))):
        survivors = []
        for p in primes(LIMIT):
            if p < 5:
                continue
            for D, S in product((1, -1), repeat=2):
                cells = [(1 + i * S + j * D) % p for i in (-1, 0, 1) for j in (-1, 0, 1)]
                if any(v and pow(v, (p - 1) // 2, p) != 1 for v in cells):
                    continue
                if relation_ok(c, D % p, S % p, p):
                    survivors.append((p, D, S, gaussian_ok(D % p, S % p, p)))
        print(f"{name}: crossing charts compatible with the reduced relation for p <= {LIMIT}: "
              f"{[(p, D, S) for p, D, S, g in survivors]}; Gaussian torus test passed by: "
              f"{[(p, D, S) for p, D, S, g in survivors if g]}")
        ok &= not any(g for p, D, S, g in survivors)
    print("ALL PASS: no crossing prime survives" if ok else "FAILED")
