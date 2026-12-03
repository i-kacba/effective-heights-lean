"""Referee check of PART3 §3: the eleven order-two survivors at Delta = 2.

Written independently of torsion_residues.py. For each survivor (labels (a, b, t)
in a basis U, V of the free part, T the rational 2-torsion point):
  1. Footprints at p = 5. For both unit square classes k of F_5 (k = 1 square,
     k = 2 nonsquare) and all images (U, V) in E_k(F_5), with T reducing to the
     unique point of order two, list the image assignments that pass the
     necessary local tests: homogeneous packet equation when the images of U, V
     do not both lie in the order-two subgroup, otherwise the first-order tests
     (packets with no nonzero image: sum of cubes of the leading forms; packets
     with two nonzero images: the sum of the leading forms weighted by x^2 at the
     2-torsion point vanishes, which for a single 2-torsion point means the plain
     sum; any other pattern impossible). The bad model e = 3 has the same small
     images and tests, so it is covered by the small case.
  2. At every footprint: the model must be the square class, the images must lift
     to E_1(Q)_tors = <(2,3)> (order 6), all six packet equations must vanish at
     the lift exactly, and some 2x2 minor of the Jacobian with respect to the two
     formal parameters of U, V must be a 5-adic unit. Derivative of a finite
     ordinate along the invariant parameter: 3x^2; of 1/y at O: 0.
Prints per survivor the footprints and the unit minors.
Usage: python3 -B part3_torsion_check.py < survivors (lines "((a, b, t), ...)")
"""
import sys
from ast import literal_eval

P = 5
PACKETS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8)]


def ec_add(A, B, k, p=None):
    """Group law on y^2 = x^3 + k, over F_p if p is given, else over Q (Fractions)."""
    from fractions import Fraction as F
    if A is None:
        return B
    if B is None:
        return A
    x1, y1 = A
    x2, y2 = B
    if p is not None:
        if x1 % p == x2 % p and (y1 + y2) % p == 0:
            return None
        if x1 % p == x2 % p:
            m = 3 * x1 * x1 * pow(2 * y1, -1, p) % p
        else:
            m = (y2 - y1) * pow(x2 - x1, -1, p) % p
        x3 = (m * m - x1 - x2) % p
        return (x3, (m * (x1 - x3) - y1) % p)
    if x1 == x2 and y1 + y2 == 0:
        return None
    m = F(3 * x1 * x1, 2 * y1) if x1 == x2 else F(y2 - y1, 1) / (x2 - x1)
    x3 = m * m - x1 - x2
    return (x3, m * (x1 - x3) - y1)


def ec_mul(n, A, k, p=None):
    if n < 0:
        A = None if A is None else (A[0], -A[1] % p if p else -A[1])
        n = -n
    R = None
    for _ in range(n):
        R = ec_add(R, A, k, p)
    return R


def trace(pts, k, p=None):
    YZ = [(1, 0) if q is None else (q[1], 1) for q in pts]
    (y1, z1), (y2, z2), (y3, z3) = YZ
    v = y1 * y2 * z3 + y1 * y3 * z2 + y2 * y3 * z1 + k * z1 * z2 * z3
    return v % p == 0 if p else v == 0


def footprints(board):
    out = []
    for k in (1, 2):
        pts = [None] + [(x, y) for x in range(P) for y in range(P) if (y * y - x ** 3 - k) % P == 0]
        T = next(q for q in pts if q is not None and q[1] == 0)
        small = {None, T}
        for U in pts:
            for V in pts:
                imgs = [ec_add(ec_add(ec_mul(a, U, k, P), ec_mul(b, V, k, P), k, P), ec_mul(t, T, k, P), k, P)
                        for a, b, t in board]
                if U in small and V in small:
                    for s, u in [(1, 0)] + [(j, 1) for j in range(P)]:
                        lead = [(a * s + b * u) % P for a, b, _ in board]
                        ok = True
                        for pk in PACKETS:
                            nz = [i for i in pk if imgs[i] is not None]
                            if not nz:
                                ok = sum(pow(lead[i], 3, P) for i in pk) % P == 0
                            elif len(nz) == 2:
                                ok = (lead[nz[0]] + lead[nz[1]]) % P == 0
                            else:
                                ok = False
                            if not ok:
                                break
                        if ok:
                            out.append(("small", k, U, V, (s, u)))
                elif all(trace([imgs[i] for i in pk], k, P) for pk in PACKETS):
                    out.append(("good", k, U, V, None))
    return out


def lift_check(board, U5, V5):
    """Lift to E_1(Q)_tors, check the six packet equations and the Jacobian."""
    G = (2, 3)
    tors = [ec_mul(n, G, 1) for n in range(6)]
    red = {None if q is None else (int(q[0]) % P, int(q[1]) % P): n for n, q in enumerate(tors)}
    iu, iv = red[U5], red[V5]
    it = red[(4, 0)]                       # (-1, 0) mod 5
    lift = [tors[(a * iu + b * iv + t * it) % 6] for a, b, t in board]
    assert all(trace([lift[i] for i in pk], 1) for pk in PACKETS), "lift fails a packet equation"
    rows = []
    for pk in PACKETS:
        ds = dt = 0
        for i in pk:
            if lift[i] is None:
                continue
            others = [lift[j] for j in pk if j != i]
            YZ = [(1, 0) if q is None else (q[1], 1) for q in others]
            partial = YZ[0][0] * YZ[1][1] + YZ[1][0] * YZ[0][1]
            c = 3 * lift[i][0] ** 2 * partial
            ds += c * board[i][0]
            dt += c * board[i][1]
        rows.append((ds, dt))
    minors = [r[0] * s[1] - r[1] * s[0] for r in rows for s in rows]
    units = sorted({abs(int(m)) for m in minors if int(m) % P})
    return units


def main():
    boards = [literal_eval(l) for l in sys.stdin if l.startswith("(")]
    for n, board in enumerate(boards):
        fps = footprints(board)
        assert fps, "no footprint: board would be excluded locally"
        assert all(f[0] == "good" and f[1] == 1 for f in fps), fps
        units = [lift_check(board, f[2], f[3]) for f in fps]
        assert all(units)
        print(f"survivor {n}: {len(fps)} footprints (all good, square model); unit minors {units}")


if __name__ == "__main__":
    main()
