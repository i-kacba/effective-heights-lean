"""Referee's independent check that the overlap charts of squares/fibrations/UNTRIED.md §1 pass the
diagonal unit tests: (m, D, S) = (571, 1, 572) at 7321 for (2,3,5), and (23842, 1, 23841) scaled by
49 at 521041 for (2,5,3) (chart data from squares/full-support/overlap.out).

The tests for a diagonal with endpoint roots l, r and centre root e, at a prime where they split:
  (l + i r)/(1 + i) a square (zero allowed) for both square roots i of -1,
  (a + sqrt2 e)/(1 + sqrt2) a square (zero allowed) for a = l, r and both square roots of 2.
A chart passes if some choice of the local root signs passes both diagonals (the true global signs are
unknown locally).  Also checks that every cell is a square or zero.  Pure Python.
Run: python3 -I untried_witnesses.py
"""
from itertools import product


def sqrt_mod(a, p):
    a %= p
    if a == 0:
        return 0
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    # Tonelli-Shanks
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) == 1:
        z += 1
    m_, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m_ - i - 1), p)
        m_, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    return r


def is_sq(a, p):
    a %= p
    return a == 0 or pow(a, (p - 1) // 2, p) == 1


def chart_passes(p, m, d, s):
    cells = {(i, j): (m + i * s + j * d) % p for i in (-1, 0, 1) for j in (-1, 0, 1)}
    if not all(is_sq(v, p) for v in cells.values()):
        return False, "a cell is a nonsquare"
    root = {k: sqrt_mod(v, p) for k, v in cells.items()}
    i0, r2 = sqrt_mod(-1, p), sqrt_mod(2, p)
    inv = lambda x: pow(x % p, -1, p)

    def diag_ok(l, r, e):
        if i0 is not None:
            for i in (i0, p - i0):
                if not is_sq((l + i * r) * inv(1 + i), p):
                    return False
        if r2 is not None:
            for q in (r2, p - r2):
                for a in (l, r):
                    if not is_sq((a + q * e) * inv(1 + q), p):
                        return False
        return True
    found = []
    for sg in product((1, -1), repeat=5):
        e = sg[0] * root[(0, 0)]
        l1, r1 = sg[1] * root[(-1, -1)], sg[2] * root[(1, 1)]
        l2, r2_ = sg[3] * root[(-1, 1)], sg[4] * root[(1, -1)]
        if diag_ok(l1, r1, e) and diag_ok(l2, r2_, e):
            found.append(sg)
    return bool(found), f"{len(found)} of 32 local sign choices pass; zero cells: " \
        f"{[k for k, v in cells.items() if v == 0]}"


if __name__ == "__main__":
    ok = True
    for name, p, m, d, s, scale in (("(2,3,5)", 7321, 571, 1, 572, 1), ("(2,5,3)", 521041, 23842, 1, 23841, 49)):
        res, msg = chart_passes(p, scale * m, scale * d, scale * s)
        print(f"{name} chart at {p} (scale {scale}): passes the diagonal unit tests: {res}; {msg}")
        ok &= res
    print("ALL PASS" if ok else "FAILED")
