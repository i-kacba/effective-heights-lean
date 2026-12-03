"""Referee re-implementation of the inert-prime necessary test for the order-two offsets of the Part 3 lattice.

Setting: a rational twist y^2 = x^3 + k with rational 2-torsion T2 (k = -r^3), marks P_i = a_i U + b_i V + e_i T2 with
U = P_5, V = P_8 (pivot offsets zero), e_i in {0,1} on the seven other slots (2^7 = 128 shift vectors).
For an inert prime p (p = 2 mod 3, p >= 5) a rational solution gives, after scaling to good reduction:
  (G) good model (v_p(k) = 0 mod 6, unit models b in {1, nonsquare}): the reductions of U, V lie in the cyclic group
      E_b(F_p) of order p+1; the reduced marks satisfy the homogeneous packet equation
      Y1 Y2 Z3 + Y1 Y3 Z2 + Y2 Y3 Z1 + b Z1 Z2 Z3 = 0 (O read as (Y:Z) = (1:0)).
  (S) small images (any model, including v_p(k) = 3 mod 6): if every mark reduces into {O, T2}, subtract the rational
      order-two lifts and compare leading formal-logarithm coefficients lead_i = alpha a_i + beta b_i, (alpha:beta) in
      P^1(F_p): a packet with three images O needs sum lead^3 = 0; with two images T2 needs lead sum of those two = 0;
      one or three images T2 is impossible (k is a unit after scaling).
A shift vector is excluded at p when neither (G) for some non-small pair of pivot images nor (S) for some parity and
direction can hold.  Own code; it does not import the author's scripts.
Run: python part4_order_two.py
"""
from itertools import product

WEIGHTS = [(2, -2), (2, -2), (2, 0), (1, -1), (0, -2), (1, 0), (0, 2), (-2, 0), (0, 1)]
PACKETS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8)]
RELSLOTS = [0, 1, 2, 3, 4, 6, 7]


def curve_group(p, b):
    """Points of y^2 = x^3 + b over F_p as a cyclic list [O, g, 2g, ...] (order p+1, p = 2 mod 3)."""
    def add(P, Q):
        if P is None: return Q
        if Q is None: return P
        if P[0] == Q[0] and (P[1] + Q[1]) % p == 0: return None
        if P == Q: l = 3*P[0]*P[0]*pow(2*P[1], -1, p) % p
        else: l = (Q[1] - P[1])*pow(Q[0] - P[0], -1, p) % p
        x = (l*l - P[0] - Q[0]) % p
        return (x, (l*(P[0] - x) - P[1]) % p)
    pts = [(x, y) for x in range(p) for y in range(p) if (y*y - x**3 - b) % p == 0]
    assert len(pts) + 1 == p + 1
    for g in pts:
        seq, Q = [None], g
        while Q is not None:
            seq.append(Q); Q = add(Q, g)
        if len(seq) == p + 1:
            return seq
    raise ValueError("not cyclic")


def good_ok(p, e):
    n = p + 1
    nonsq = next(c for c in range(2, p) if pow(c, (p - 1)//2, p) == p - 1)
    for b in (1, nonsq):
        G = curve_group(p, b)
        half = n//2                                   # index of the order-two point
        assert G[half][1] == 0
        for u, v in product(range(n), repeat=2):
            if u % half == 0 and v % half == 0:
                continue                              # all images small: handled by (S)
            imgs = [G[(u*a + v*c + ei*half) % n] for (a, c), ei in zip(WEIGHTS, e)]
            YZ = [(1, 0) if P is None else (P[1], 1) for P in imgs]
            if all((YZ[i][0]*YZ[j][0]*YZ[k][1] + YZ[i][0]*YZ[k][0]*YZ[j][1] + YZ[j][0]*YZ[k][0]*YZ[i][1]
                    + b*YZ[i][1]*YZ[j][1]*YZ[k][1]) % p == 0 for i, j, k in PACKETS):
                return True
    return False


def small_ok(p, e):
    for u, v in product(range(2), repeat=2):
        par = [(u*a + v*c + ei) % 2 for (a, c), ei in zip(WEIGHTS, e)]
        for al, be in [(1, t) for t in range(p)] + [(0, 1)]:
            lead = [(al*a + be*c) % p for a, c in WEIGHTS]
            good = True
            for pk in PACKETS:
                odd = [i for i in pk if par[i]]
                if len(odd) == 0:
                    good &= sum(lead[i]**3 for i in pk) % p == 0
                elif len(odd) == 2:
                    good &= (lead[odd[0]] + lead[odd[1]]) % p == 0
                else:
                    good = False
                if not good:
                    break
            if good:
                return True
    return False


def main():
    survivors = {(0,0,0,0,0,0,1,1,0), (0,0,0,1,1,0,1,1,0), (0,1,1,0,1,0,0,1,0), (1,1,1,1,0,0,0,1,0)}
    first_fail = {}
    for bits in product(range(2), repeat=7):
        e = [0]*9
        for s, bit in zip(RELSLOTS, bits):
            e[s] = bit
        fail = None
        for p in (5, 11, 17, 23, 29, 41, 47, 53, 59, 71, 83):
            if not (good_ok(p, e) or small_ok(p, e)):
                fail = p
                break
        first_fail[tuple(e)] = fail
    counts = {}
    for v in first_fail.values():
        counts[v] = counts.get(v, 0) + 1
    print("first inert prime excluding each of the 128 order-two shift vectors:", dict(sorted(counts.items(), key=str)))
    for s in sorted(survivors):
        print("   real-log survivor", s, "-> excluded at", first_fail[s])
    assert all(first_fail[s] == 5 for s in survivors)


if __name__ == "__main__":
    main()


def locally_passing():
    out = []
    for bits in product(range(2), repeat=7):
        e = [0]*9
        for s, bit in zip(RELSLOTS, bits):
            e[s] = bit
        if all(good_ok(p, e) or small_ok(p, e) for p in (5, 11, 17, 23, 29, 41, 47, 53, 59, 71, 83)):
            out.append(tuple(e))
    return out
