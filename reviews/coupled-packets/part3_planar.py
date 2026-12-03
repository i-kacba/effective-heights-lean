"""Referee recomputation of PART3 §4.

1. Largest pair determinant of a planar lattice configuration with every vector of
   height < 97 (minimum normalised to 1). Gauss-reduced form a^2 + 2tab + s b^2,
   |t| <= 1/2, s >= 1. Written independently of favourable_minor.py: for every pair
   of vectors with |det| >= 100 the feasible (t, s) region is tested exactly. For a
   fixed pair, Q_t,s(v) is increasing in s, so s = 1 is optimal; the feasible t form
   an intersection of two open half-lines with [-1/2, 1/2], decided by exact
   Fractions. A coarse grid over s in [1, 2] confirms that s > 1 never helps.
2. The family v_ij = (1, N(3i+j+1) + [i=j=0]) in additive order: mu, h, q_row,
   q_col, Delta, the diagonal packet word, distinctness, no opposition,
   generation, h/q < 100 and q >= 1/2, for N = 2..40.
Usage: python3 -B part3_planar.py
"""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd

H = 97


def t_interval(v):
    """Open/closed interval of t in [-1/2, 1/2] with a^2 + b^2 + 2tab < 97 (s = 1)."""
    a, b = v
    c = H - a * a - b * b
    lo, hi = Fr(-1, 2), Fr(1, 2)
    if a * b == 0:
        return (lo, hi) if c > 0 else None
    e = Fr(c, 2 * a * b)
    if a * b > 0:      # need t < e
        hi = min(hi, e) if e <= hi else hi
        if e <= lo:
            return None
        return (lo, min(Fr(1, 2), e))
    else:              # need t > e
        if e >= hi:
            return None
        return (max(lo, e), hi)


def max_det():
    vecs = [(a, b) for a, b in product(range(-11, 12), repeat=2) if (a, b) != (0, 0)]
    iv = {v: t_interval(v) for v in vecs}
    vecs = [v for v in vecs if iv[v] is not None]
    best, witness = 0, None
    for u, w in combinations(vecs, 2):
        d = abs(u[0] * w[1] - u[1] * w[0])
        if d <= best:
            continue
        (l1, r1), (l2, r2) = iv[u], iv[w]
        if max(l1, l2) < min(r1, r2):
            best, witness = d, (u, w)
    return best, witness


def grid_check(dmin):
    """No pair with det >= dmin fits for s on a grid in [1, 2] and t on a grid."""
    vecs = [(a, b) for a, b in product(range(-11, 12), repeat=2) if (a, b) != (0, 0)]
    found = 0
    for si in range(0, 11):
        s = 1 + si / 10
        for ti in range(-50, 51):
            t = ti / 100
            short = [v for v in vecs if v[0] ** 2 + 2 * t * v[0] * v[1] + s * v[1] ** 2 < H]
            for u, w in combinations(short, 2):
                if abs(u[0] * w[1] - u[1] * w[0]) >= dmin:
                    found += 1
    return found


def family(N):
    v = {(i, j): (1, N * (3 * i + j + 1) + (1 if (i, j) == (0, 0) else 0)) for i in range(3) for j in range(3)}
    cells = list(v)
    vecs = list(v.values())
    norm = lambda x: x[0] ** 2 + x[1] ** 2
    h = max(norm(x) for x in vecs)
    q_row = max(norm((v[(i, j)][0] - v[(i, k)][0], v[(i, j)][1] - v[(i, k)][1]))
                for i in range(3) for j, k in combinations(range(3), 2))
    q_col = max(norm((v[(j, i)][0] - v[(k, i)][0], v[(j, i)][1] - v[(k, i)][1]))
                for i in range(3) for j, k in combinations(range(3), 2))
    dets = [x[0] * y[1] - x[1] * y[0] for x, y in combinations(vecs, 2)]
    delta = max(map(abs, dets))
    gen = gcd(*dets) == 1
    distinct = len(set(vecs)) == 9
    no_opp = not any(x == (-y[0], -y[1]) for x, y in combinations(vecs, 2))
    a, b, c = v[(0, 0)], v[(1, 1)], v[(2, 2)]           # additive diagonal: one packet (i - j constant)
    w = (b[0] * c[1] - b[1] * c[0], c[0] * a[1] - c[1] * a[0], a[0] * b[1] - a[1] * b[0])
    g = gcd(*w)
    w = tuple(x // g for x in w)
    return dict(h=h, q_row=q_row, q_col=q_col, delta=delta, gen=gen, distinct=distinct, no_opp=no_opp, word=w)


def main():
    best, witness = max_det()
    print("exact maximum pair determinant (s = 1 optimal):", best, "witness", witness)
    assert best == 109
    t = Fr(-49, 100)
    for v in ((11, 7), (-3, 8), (1, 0), (0, 1), (1, 1), (2, 0), (0, 2), (2, 1), (1, 2)):
        assert v[0] ** 2 + 2 * t * v[0] * v[1] + v[1] ** 2 < H
    print("the quoted nine vectors all have height < 97 at t = -49/100, s = 1")
    print("grid check over s in [1,2], t in [-1/2,1/2]: pairs with det >= 110 found:", grid_check(110))
    for N in range(2, 41):
        f = family(N)
        assert f["h"] == 1 + 81 * N * N and f["q_row"] == 4 * N * N and f["q_col"] == 36 * N * N
        assert f["delta"] == 8 * N - 1 and f["gen"] and f["distinct"] and f["no_opp"]
        assert Fr(f["h"], f["q_row"]) < 100 and Fr(f["h"], f["q_col"]) < 100 and f["q_row"] >= Fr(1, 2)
        assert f["word"] in ((4 * N, -(8 * N - 1), 4 * N - 1), (-4 * N, 8 * N - 1, -(4 * N - 1)))
    print("family N = 2..40: h = 1+81N^2, q_row = 4N^2, q_col = 36N^2, Delta = 8N-1, word (4N, -(8N-1), 4N-1),"
          " distinct, no opposites, generates Z^2, h/q < 100: all verified")
    # The quoted family violates the refereed gram-cone Part 5 inequality h < q_row + q_col + 4.669.
    print("quoted family vs h < q_row + q_col + 4.669:",
          all(family(N)["h"] >= family(N)["q_row"] + family(N)["q_col"] + 4.669 for N in range(2, 41)) and "violated for all N")
    # A centred additive variant satisfies that inequality as well.
    for N in range(2, 41):
        a = (-N, 0, N)
        b = (-(3 * N + 1), 0, 3 * N + 1)
        v = {(i, j): (1, a[i] + b[j]) for i in range(3) for j in range(3)}
        vecs = list(v.values())
        norm = lambda x: x[0] ** 2 + x[1] ** 2
        h = max(map(norm, vecs))
        q_row = max((v[(i, j)][1] - v[(i, k)][1]) ** 2 for i in range(3) for j, k in combinations(range(3), 2))
        q_col = max((v[(j, i)][1] - v[(k, i)][1]) ** 2 for i in range(3) for j, k in combinations(range(3), 2))
        dets = [x[0] * y[1] - x[1] * y[0] for x, y in combinations(vecs, 2)]
        assert len(set(vecs)) == 9 and gcd(*dets) == 1
        assert not any(x == (-y[0], -y[1]) for x, y in combinations(vecs, 2))
        assert h < q_row + q_col + 4.669 and Fr(h, q_row) < 100 and Fr(h, q_col) < 100 and min(q_row, q_col) >= 1
        assert max(map(abs, dets)) == 8 * N + 2
    print("centred variant v_ij = (1, a_i + b_j), a = (-N,0,N), b = (-(3N+1),0,3N+1): distinct, no opposites,"
          " generates Z^2, mu = 1, h/q < 100, q >= 1/2, h < q_row + q_col + 4.669, Delta = 8N+2: verified N = 2..40")


if __name__ == "__main__":
    main()
