"""Referee re-implementation of PART4's local lift stage, from the text of PART4 sections
1-2 and the referee's own point arithmetic (no import of the author's engine).

For one inert prime p and a board (generated-basis labels), every local footprint is
listed and the first rejecting certificate recorded:
  formal mode  (slope s, sum theta^3 = 0 on every packet):  transverse;
  small mode m = 2, 3 (nonzero u in (Z/m)^2, slope s, Part II leading tests):
               single-chord twist (flex mode only, m = 3), transverse;
  good model y^2 = x^3 + k, k in {1, nonsquare} (u in (Z/(p+1))^2 of order > 2,
               order 3 only for the nonsquare k, mod-p trace on every packet):
               single-chord twist (k = 1), Part III nonflex order-three jet,
               transverse, second residue modulo p^2, rational six-torsion Hensel.
The cubic stage is not re-implemented. Counting conventions follow the author's
output so that the per-board (survivors, rejected) counters can be compared exactly.
Prime-to-p torsion lifts modulo p^2 are found as the unique lift P of a generator
with [n-1]P = -P (n = p+1); ordinates of marks are y(T) + 3 x(T)^2 * p*theta.
Usage: python3 -B part4_lifts_check.py P < author_lifts_output
   -> compares with the author's counters at P for every board that lists P.
"""
import sys
from ast import literal_eval
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd

from part2_local_check import basis_coords

PACKETS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8)]


def slopes(p):
    return [(1, 0)] + [(a, 1) for a in range(p)]


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


# ---------- curve arithmetic over Z/N (affine; None = O) ----------
def add(P, Q, k, N, p):
    if P is None:
        return Q
    if Q is None:
        return P
    if (P[0] - Q[0]) % p == 0:
        if (P[1] + Q[1]) % N == 0 and (P[0] - Q[0]) % N == 0:
            return None
        assert (P[0] - Q[0]) % N == 0 and (P[1] - Q[1]) % N == 0, "non-unit chord"
        lam = 3 * P[0] * P[0] * pow(2 * P[1], -1, N) % N
    else:
        lam = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, N) % N
    x = (lam * lam - P[0] - Q[0]) % N
    return (x, (lam * (P[0] - x) - P[1]) % N)


def neg(P, N):
    return None if P is None else (P[0], -P[1] % N)


def torsion_lifts(p, k):
    """Generator multiples of E_k(F_p) and their prime-to-p torsion lifts mod p^2."""
    n, N = p + 1, p * p
    pts = [(x, y) for x in range(p) for y in range(p) if (y * y - x ** 3 - k) % p == 0]
    for g in pts:
        mult = [None, g]
        while len(mult) <= n:
            nxt = add(mult[-1], g, k, p, p)
            if nxt is None:
                break
            mult.append(nxt)
        if len(mult) == n:
            break
    assert len(mult) == n and g[1] % p
    x0, y0 = g
    found = None
    for a in range(p):
        x = x0 + p * a
        c = ((x ** 3 + k - y0 * y0) // p) * pow(2 * y0, -1, p) % p
        P = (x % N, (y0 + p * c) % N)
        assert (P[1] ** 2 - P[0] ** 3 - k) % N == 0
        chain = [None, P]
        for i in range(2, n):
            chain.append(add(chain[-1], P, k, N, p))
        if chain[n - 1] == neg(P, N):
            assert found is None
            found = chain
    assert found is not None
    return mult, found


E1_RATIONAL = [None, (2, 3), (0, 1), (-1, 0), (0, -1), (2, -3)]   # [i](2,3) on y^2 = x^3 + 1


def trace(Y, Z, k):
    return Y[0] * Y[1] * Z[2] + Y[0] * Y[2] * Z[1] + Y[1] * Y[2] * Z[0] + k * Z[0] * Z[1] * Z[2]


def rank_mod(rows, p):
    """Rank of the linear parts and consistency of affine rows (a, b, r): a s + b t + r = 0."""
    M = [[a % p, b % p, r % p] for a, b, r in rows]
    rk = 0
    for c in range(2):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], -1, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    consistent = all(row[2] == 0 for row in M[rk:])
    return rk, consistent


def chord_twist(lab):
    """One repeated label R in a packet (R, R, X); the other packet through X has Y, Z; R + Y + Z = 0."""
    for pk in PACKETS:
        for i, j in ((0, 1), (0, 2), (1, 2)):
            a, b = pk[i], pk[j]
            if lab[a] != lab[b]:
                continue
            x = next(c for c in pk if c not in (a, b))
            other = next(q for q in PACKETS if x in q and q != pk)
            y, z = (c for c in other if c != x)
            R = lab[a]
            if (R[0] + lab[y][0] + lab[z][0], R[1] + lab[y][1] + lab[z][1]) == (0, 0):
                return True
    return False


def transverse(lab, p):
    """(W, P) pairs: packet (P, Q, R) with P + Q = [b]W, R = [c]W, W primitive, det(P, W) != 0, p !| b."""
    out = []
    for pk in PACKETS:
        for r in pk:
            P, Q = (c for c in pk if c != r)
            g = gcd(*lab[r])
            W = (lab[r][0] // g, lab[r][1] // g)
            S = (lab[P][0] + lab[Q][0], lab[P][1] + lab[Q][1])
            if det(S, W) != 0 or det(lab[P], W) == 0:
                continue
            b = S[0] // W[0] if W[0] else S[1] // W[1]
            if b % p == 0:
                continue
            out.append((W, P))
            out.append((W, Q))
    return out


def pmul(A, B):
    out = {}
    for (a1, a2), c in A.items():
        for (b1, b2), d in B.items():
            if a1 + a2 + b1 + b2 <= 3:
                key = (a1 + b1, a2 + b2)
                out[key] = out.get(key, 0) + c * d
    return out


def padd(*Ps):
    out = {}
    for P in Ps:
        for key, c in P.items():
            out[key] = out.get(key, 0) + c
    return out


def cubic_excludes(lab, marks, p):
    """PART4 section 2 cubic test at an exact rational six-torsion centre on y^2 = x^3 + 1.
    Ordinate of a finite mark T + D, z = z(D): y + 3x^2 z + 6xy z^2 + (4y^2 + 6x^3) z^3;
    at O the reciprocal ordinate is -z^3. z_i = a_i z1 + b_i z2 to this order."""
    J, Qd, Cd = [], [], []
    for pk in PACKETS:
        Ys, Zs = [], []
        for i in pk:
            z = {(1, 0): lab[i][0], (0, 1): lab[i][1]}
            z2 = pmul(z, z)
            z3 = pmul(z2, z)
            T = marks[i]
            if T is None:
                Ys.append({(0, 0): 1})
                Zs.append({key: -c for key, c in z3.items()})
            else:
                x, y = T
                Ys.append(padd({(0, 0): y}, {k_: 3 * x * x * c for k_, c in z.items()},
                               {k_: 6 * x * y * c for k_, c in z2.items()},
                               {k_: (4 * y * y + 6 * x ** 3) * c for k_, c in z3.items()}))
                Zs.append({(0, 0): 1})
        f = padd(pmul(pmul(Ys[0], Ys[1]), Zs[2]), pmul(pmul(Ys[0], Ys[2]), Zs[1]),
                 pmul(pmul(Ys[1], Ys[2]), Zs[0]), pmul(pmul(Zs[0], Zs[1]), Zs[2]))
        assert f.get((0, 0), 0) == 0
        J.append((f.get((1, 0), 0), f.get((0, 1), 0)))
        Qd.append({k_: f.get(k_, 0) for k_ in ((2, 0), (1, 1), (0, 2))})
        Cd.append({k_: f.get(k_, 0) for k_ in ((3, 0), (2, 1), (1, 2), (0, 3))})

    def cub(C, s):
        return sum(c * s[0] ** a * s[1] ** b for (a, b), c in C.items())

    rank = 0 if all(r == (0, 0) for r in J) else (1 if all(det(r, q) == 0 for r in J for q in J) else 2)
    if rank == 0:
        assert all(all(c == 0 for c in Q.values()) for Q in Qd)
        return not any(all(cub(C, s) % p == 0 for C in Cd) for s in slopes(p))
    if rank == 1:
        # soundness condition used in the proof: each quadratic has its own row form as a factor
        for row, Q in zip(J, Qd):
            if row == (0, 0):
                assert all(c == 0 for c in Q.values())
            else:
                assert sum(c * (-row[1]) ** a * row[0] ** b for (a, b), c in Q.items()) == 0
        for i, row in enumerate(J):
            for kk in (0, 1):
                if row[kk] % p:
                    s = (-row[1], row[0])          # kernel of the row
                    inv = pow(row[kk], -1, p)
                    for j, other in enumerate(J):
                        lam = other[kk] * inv % p
                        if (cub(Cd[j], s) - lam * cub(Cd[i], s)) % p:
                            return True
                    return False
    return False


def inspect(lab, p, curves, cubic=False):
    surv, rej = Counter(), Counter()
    tests = transverse(lab, p)
    twist = chord_twist(lab)
    leads = [(s, [dot(v, s) % p for v in lab]) for s in slopes(p)]
    for s, th in leads:
        if all(sum(th[i] ** 3 for i in pk) % p == 0 for pk in PACKETS):
            if any(dot(W, s) % p == 0 and th[P] for W, P in tests):
                rej["formal-transverse"] += 1
            else:
                surv["formal"] += 1
    for m in (2, 3):
        for u in product(range(m), repeat=2):
            if u == (0, 0):
                continue
            eps = [dot(v, u) % m for v in lab]
            okmode = True
            for pk in PACKETS:
                nz = [eps[i] for i in pk if eps[i]]
                if m == 2 and len(nz) not in (0, 2):
                    okmode = False
                if m == 3 and nz and set(nz) != {1, 2}:
                    okmode = False
            if not okmode:
                continue
            for s, th in leads:
                good = True
                for pk in PACKETS:
                    nz = [i for i in pk if eps[i]]
                    if not nz:
                        good = sum(th[i] ** 3 for i in pk) % p == 0
                    elif len(nz) == 2:
                        good = (th[nz[0]] + th[nz[1]]) % p == 0
                    else:
                        single = next(i for i in nz if [eps[j] for j in nz].count(eps[i]) == 1)
                        good = th[single] == 0
                    if not good:
                        break
                if not good:
                    continue
                if twist and m == 3:
                    rej["chord-twist"] += 1
                elif any(dot(W, u) % m == 0 and (eps[P] or (dot(W, s) % p == 0 and th[P])) for W, P in tests):
                    rej[f"small-{m}-transverse"] += 1
                else:
                    surv[f"small-{m}"] += 1
    n, N = p + 1, p * p
    for k, (mult, lifts) in curves:
        sixth = {}
        if k == 1:
            for j, R in enumerate(E1_RATIONAL):
                red = None if R is None else (R[0] % p, R[1] % p)
                sixth[mult.index(red)] = R
        for u in product(range(n), repeat=2):
            order = n // gcd(n, gcd(*u))
            if order <= 2 or (order == 3 and k == 1):
                continue
            idx = [dot(v, u) % n for v in lab]
            red = [mult[i] for i in idx]
            if any(trace([1 if red[i] is None else red[i][1] for i in pk],
                         [0 if red[i] is None else 1 for i in pk], k) % p for pk in PACKETS):
                continue
            if twist and k == 1:
                rej["chord-twist"] += 1
                continue
            if order == 3:
                jet = any(all((sum(th[i] for i in pk if idx[i]) if any(idx[i] for i in pk)
                               else sum(th[i] ** 3 for i in pk)) % p == 0 for pk in PACKETS)
                          for _, th in leads)
                if not jet:
                    rej["nonflex-three"] += 1
                    continue
            if any(dot(W, u) % n == 0 and idx[P] for W, P in tests):
                rej["good-transverse"] += 1
                continue
            # second residue: marks T_i + displacement p*(a_i s + b_i t)
            rows = []
            for pk in PACKETS:
                T = [lifts[idx[i]] for i in pk]
                Y = [1 if t is None else t[1] for t in T]
                Z = [0 if t is None else 1 for t in T]
                const = trace(Y, Z, k) % N
                assert const % p == 0
                a = b = 0
                for pos, i in enumerate(pk):
                    if T[pos] is None:
                        continue
                    dY = [0, 0, 0]
                    dY[pos] = 1
                    # partial derivative of the trace in Y_pos at the lifts
                    o = [q for q in range(3) if q != pos]
                    coef = Y[o[0]] * Z[o[1]] + Y[o[1]] * Z[o[0]]
                    w = 3 * T[pos][0] ** 2 * coef
                    a += w * lab[i][0]
                    b += w * lab[i][1]
                rows.append((a, b, const // p))
            rk, consistent = rank_mod(rows, p)
            if not consistent:
                rej["second-residue"] += 1
                continue
            if k == 1 and all(i in sixth for i in idx):
                marks = [sixth[i] for i in idx]
                exact = all(trace([1 if marks[i] is None else marks[i][1] for i in pk],
                                  [0 if marks[i] is None else 1 for i in pk], 1) == 0 for pk in PACKETS)
                if exact and rk == 2:
                    rej["torsion-Hensel"] += 1
                    continue
                if exact and cubic and cubic_excludes(lab, marks, p):
                    rej["cubic-torsion"] += 1
                    continue
            surv[f"good-{k}"] += 1
    return surv, rej


def main():
    p = int(sys.argv[1])
    cubic = "--cubic" in sys.argv[2:]
    ns = next(b for b in range(2, p) if pow(b, (p - 1) // 2, p) == p - 1)
    curves = [(k, torsion_lifts(p, k)) for k in (1, ns)]
    same = differ = 0
    for line in sys.stdin:
        if not line.startswith("("):
            continue
        end = line.index("))") + 2
        board = literal_eval(line[:end])
        rest = line[end:].strip()
        data = literal_eval(rest[rest.index("{"):])
        if p not in data:
            continue
        theirs = data[p]
        surv, rej = inspect(basis_coords(board), p, curves, cubic)
        mine = ({x: c for x, c in surv.items() if c}, {x: c for x, c in rej.items() if c})
        their = ({x: c for x, c in theirs[0].items() if c}, {x: c for x, c in theirs[1].items() if c})
        if mine == their:
            same += 1
        else:
            differ += 1
            if differ <= 5:
                print("DIFFER", board, "mine", mine, "theirs", their)
    print(f"p = {p}: {same} boards with identical footprint counters, {differ} differing")


if __name__ == "__main__":
    main()
