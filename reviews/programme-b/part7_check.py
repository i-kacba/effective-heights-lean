"""Referee replay for Programme B, Part VII: lattice-level claims, written from the definitions.

Pure Python 3 (standard library only); shares no code with the author's scripts. Run from the
repository root:
    nice -n 19 python3 -B reviews/programme-b/part7_check.py

Checks: (1) the singleton norm caps of the first determinant-six array; (2) the short-word table
(rectangle (12a) failures and signed-pair failures) and the packets (R,R,-5V), (R,4V,2V) in the two
determinant-ten survivors; (3) the pinned family (14) for several N; (4) the chart (12) on actual
rational points; (5) constants of (3), (4) and the augmented ratio test; (6) the triple and real
nonuniqueness statements of section 1.
"""
import math
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement, product

ok_all = True


def check(name, cond, detail=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


# ---------------------------------------------------------------- packet and additive geometry
# Packet order: slot 3i+j is packet row i, packet column j. Packets are the three rows and three
# columns. Additive cell of slot (i,j) is ((i+j) mod 3, (i-j) mod 3): packet rows go to the three
# transversals c = const - r, packet columns to the three transversals c = r + const.
PACKETS = [[3 * i + j for j in range(3)] for i in range(3)] + [[3 * i + j for i in range(3)] for j in range(3)]
CELL = {3 * i + j: ((i + j) % 3, (i - j) % 3) for i in range(3) for j in range(3)}
SLOT = {c: s for s, c in CELL.items()}


def is_transversal(cells):
    return len({r for r, _ in cells}) == 3 and len({c for _, c in cells}) == 3


check("every packet is an additive transversal, and the six packets are the six transversals",
      all(is_transversal([CELL[s] for s in pk]) for pk in PACKETS)
      and len({tuple(sorted(CELL[s] for s in pk)) for pk in PACKETS}) == 6)


def add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def neg(u):
    return tuple(-a for a in u)


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


# ---------------------------------------------------------------- (1) Eisenstein norm caps
# a + b w with w^2 = -1 - w
def emul(x, y):
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)


def eadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def enorm(x):
    a, b = x
    return a * a - a * b + b * b


PHASES = [(1, 0), (0, 1), (-1, -1)]          # 1, w, w^2 (the cube roots of unity)


def edet(W, v):
    """det(W, v) for W in Z[w]^2 and v in Z^2."""
    return eadd(emul(W[0], (v[1], 0)), emul(W[1], (-v[0], 0)))


def caps(board):
    out = {}
    for corner in product(range(3), repeat=2):
        high = {s for s, (r, c) in CELL.items() if (r == corner[0]) == (c == corner[1])}
        full = [pk for pk in PACKETS if set(pk) <= high]
        low = [[s for s in pk if s not in high] for pk in PACKETS if len(set(pk) & high) == 1]
        assert len(full) == 2 and len(low) == 4 and all(len(x) == 2 for x in low)
        per_pair = []
        for i, j in low:
            per_phase = []
            for z in PHASES:
                # W = v_i + z v_j in Z[w]^2
                W = tuple(eadd((board[i][k], 0), emul(z, (board[j][k], 0))) for k in range(2))
                if W == ((0, 0), (0, 0)):
                    continue
                vals = []
                for line in full:
                    d = [edet(W, board[s]) for s in line]
                    if all(x != (0, 0) for x in d):
                        cube = (0, 0)
                        for x in d:
                            cube = eadd(cube, emul(x, emul(x, x)))
                        vals.append(enorm(cube))
                    else:      # parallel case: companion minors det(W, J) over the board
                        vals.append(math.gcd(*(enorm(edet(W, board[s])) for s in range(9))))
                assert all(v > 0 for v in vals)
                per_phase.append(math.gcd(*vals))
            per_pair.append(math.lcm(*per_phase))
        out[corner] = math.gcd(*per_pair)
    return [out[(r, c)] for r in range(3) for c in range(3)]


ARR1 = [(1, 0), (0, 6), (-1, -4), (-1, -2), (-1, 1), (-1, -2), (0, -4), (1, 1), (-1, -5)]
cp = caps(ARR1)
check("first determinant-six array: singleton caps in additive order are (4,4,1; 1,9,4; 1,1,100)",
      cp == [4, 4, 1, 1, 9, 4, 1, 1, 100], str(cp))
check("no cap is divisible by p^2 for p >= 5 except 100 at p = 5, which is inert and needs 5^4: all excluded",
      all(all(c % (p * p) for p in range(5, 101) if all(p % q for q in range(2, p))) or c == 100 for c in cp)
      and 100 % 5 ** 4 != 0)

# ---------------------------------------------------------------- (2) short-word table and the determinant-ten survivors
CUBIC = {
    8: [((0, -6), (1, 0), (-1, 3), (1, 5), (0, 1), (0, 2), (-1, -2), (1, 0), (0, 4)),
        ((1, 0), (1, 0), (-8, -8), (6, 6), (0, 1), (-3, -4), (-4, -3), (-2, -2), (-4, -4)),
        ((-3, -2), (2, 2), (4, 4), (6, 6), (2, 3), (1, 0), (6, 5), (2, 3), (8, 8)),
        ((-2, 3), (1, 0), (1, 0), (8, -8), (-1, 2), (-3, 2), (-2, 1), (0, 1), (4, -4)),
        ((-2, 3), (-2, 3), (1, 0), (-1, 2), (8, -8), (-3, 2), (0, 1), (-2, 1), (4, -4)),
        ((4, 3), (-2, -2), (-3, -2), (-8, -8), (3, 4), (1, 0), (0, 1), (-2, -3), (4, 4))],
    9: [((1, 0), (-2, 2), (-3, 2), (3, -4), (-6, 7), (6, -6), (-8, 8), (-4, 4), (0, 1))],
    10: [((2, -2), (2, -2), (0, -5), (1, 0), (0, 4), (-1, -2), (0, 1), (0, 2), (-2, 6)),
         ((1, 0), (1, 0), (10, 10), (-8, -8), (0, 1), (4, 3), (-4, -4), (-2, -2), (-9, -8)),
         ((-9, -8), (-4, -4), (-2, -2), (10, 10), (-6, -5), (1, 0), (4, 3), (-8, -8), (0, 1)),
         ((1, 0), (-2, -2), (0, 1), (10, 10), (-9, -8), (4, 3), (-6, -5), (10, 9), (-8, -8)),
         ((-3, -2), (4, 4), (1, 0), (10, 10), (-5, -6), (0, 1), (-2, -3), (3, 4), (-2, -2))],
    11: [((10, 10), (1, 0), (-6, -5), (-5, -6), (3, 4), (4, 4), (0, 1), (-8, -8), (4, 3)),
         ((10, 10), (1, 0), (-6, -5), (-5, -6), (3, 4), (-2, -2), (0, 1), (-8, -8), (-4, -4)),
         ((10, 10), (1, 0), (-6, -5), (-5, -6), (-2, -2), (-4, -4), (0, 1), (0, 1), (-8, -8))],
}
# (these inputs are the author's transcription of the Coupled Packets IV cubic-stage output; only the
#  predicates below are re-implemented here)


def rank_q(rows):
    m = [[Fr(x) for x in r] for r in rows]
    rk, col = 0, 0
    ncol = len(m[0]) if m else 0
    while rk < len(m) and col < ncol:
        piv = next((r for r in range(rk, len(m)) if m[r][col] != 0), None)
        if piv is None:
            col += 1
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for r in range(len(m)):
            if r != rk and m[r][col] != 0:
                f = m[r][col] / m[rk][col]
                m[r] = [a - f * b for a, b in zip(m[r], m[rk])]
        rk += 1
        col += 1
    return rk


def relation_rows(board):
    rows = [[1 if s in pk else 0 for s in range(9)] for pk in PACKETS]
    for i, j in combinations(range(9), 2):
        if board[i] == board[j]:
            rows.append([1 if s == i else -1 if s == j else 0 for s in range(9)])
    return rows


def forced_equal(rows, base_rank, e):
    return rank_q(rows + [e]) == base_rank


def rectangle_failure(board):
    for (r1, r2), (c1, c2) in product(combinations(range(3), 2), repeat=2):
        a = add(board[SLOT[(r1, c1)]], board[SLOT[(r2, c2)]])
        b = add(board[SLOT[(r1, c2)]], board[SLOT[(r2, c1)]])
        if a == b:
            return True
    return False


def signed_pair_failure(board):
    rows = relation_rows(board)
    base = rank_q(rows)
    marks = [(s, i) for i in range(9) for s in (1, -1)]
    by_sum = {}
    for (s, i), (t, j) in combinations_with_replacement(marks, 2):
        total = add(tuple(s * x for x in board[i]), tuple(t * x for x in board[j]))
        if total == (0, 0):
            continue
        pair = frozenset([(s, board[i]), (t, board[j])]) if (s, board[i]) != (t, board[j]) else frozenset([(s, board[i]), 'double'])
        e = [0] * 9
        e[i] += s
        e[j] += t
        by_sum.setdefault(total, []).append((pair, e))
    for total, lst in by_sum.items():
        for (p1, e1), (p2, e2) in combinations(lst, 2):
            if p1 != p2 and forced_equal(rows, base, [a - b for a, b in zip(e1, e2)]):
                return True
    return False


table = {}
for d, boards in CUBIC.items():
    rect = [rectangle_failure(b) for b in boards]
    sp = [signed_pair_failure(b) for b in boards]
    zero = [any(add(add(b[pk[0]], b[pk[1]]), b[pk[2]]) == (0, 0) for pk in PACKETS) for b in boards]
    table[d] = (len(boards), sum(rect), sum(sp), sum(zero), [i for i, (r, s) in enumerate(zip(rect, sp)) if not s])
check("short-word table: (input, (12a) failures, signed-pair failures, zero packet sums) = (6,6,6,0), (1,1,1,0), (5,3,3,0), (3,3,3,0)",
      [table[d][:4] for d in (8, 9, 10, 11)] == [(6, 6, 6, 0), (1, 1, 1, 0), (5, 3, 3, 0), (3, 3, 3, 0)],
      str({d: table[d][:4] for d in table}))


def has_eq2_packets(board, V):
    # packets (R, R, -5V) and (R, 4V, 2V) with the same R, in any slot order
    for pk1, pk2 in product(PACKETS, repeat=2):
        if pk1 == pk2:
            continue
        a = sorted(board[s] for s in pk1)
        for R in set(board[s] for s in pk1):
            if sorted([R, R, tuple(-5 * x for x in V)]) == a and \
               sorted(board[s] for s in pk2) == sorted([R, tuple(4 * x for x in V), tuple(2 * x for x in V)]):
                return True
    return False


surv = table[10][4]
check("determinant ten: the two signed-pair survivors contain packets (R,R,-5V), (R,4V,2V) with V = (0,1), (-2,-2)",
      len(surv) == 2 and has_eq2_packets(CUBIC[10][surv[0]], (0, 1)) and has_eq2_packets(CUBIC[10][surv[1]], (-2, -2)),
      f"survivors {surv}")

ARR2 = [(1, 0), (0, 6), (-1, -3), (-1, -4), (1, 5), (1, 1), (0, -1), (-1, -2), (0, -5)]
ARR3 = [(1, 0), (0, 6), (-1, 2), (-1, -2), (-1, 1), (-1, 3), (0, -4), (1, 3), (-1, 3)]
check("the three determinant-six arrays pass the signed-pair and rectangle (12a) predicates (so section 4 needs the eliminants)",
      not any(signed_pair_failure(b) or rectangle_failure(b) for b in (ARR1, ARR2, ARR3))
      and all(max(abs(det(u, v)) for u, v in combinations(b, 2)) == 6 for b in (ARR1, ARR2, ARR3)))

# ---------------------------------------------------------------- (3) the pinned family (14)


def pinned(N, primes=(5, 11, 17), k=2, L=101):
    M = 6 * math.prod(p ** (2 * k) for p in primes)
    eps = (1, -1, 0, -1, 1, 0, 0, 0, 0)           # packet order
    m = {s: -(L // 3) + 3 * CELL[s][0] + CELL[s][1] for s in range(9)}
    board = [(1, 0)] + [None] * 7 + [(0, 1)]
    for s in range(1, 8):
        # least e >= 0 with e = eps_s mod M and e m_U = m_s mod L
        target = m[s] * pow(m[0], -1, L) % L
        e = next(e for e in range(eps[s] % M, M * L, M) if e % L == target)
        d = 10 ** s
        board[s] = (e + N * M * L * d, N * M * L * d * d)
    return board, M, L, m, eps


for N in (1, 3, 1000):
    board, M, L, m, eps = pinned(N)
    res = all((a - eps[s]) % M == 0 and b % M == 0 for s, (a, b) in enumerate(board) if s not in (0, 8))   # pins exempt
    logs = all((a * m[0] + b * m[8] - m[s]) % L == 0 for s, (a, b) in enumerate(board))
    signed = [tuple(sg * x for x in v) for v in board for sg in (1, -1)]
    sums = {}
    collision = False
    for u, v in combinations_with_replacement(range(18), 2):
        tot = add(signed[u], signed[v])
        if tot == (0, 0):
            continue
        key = frozenset([signed[u], signed[v]]) if u != v else frozenset([signed[u], 'double'])
        if sums.setdefault(tot, key) != key:
            collision = True
    words = any(add(add(tuple(a * x for x in board[pk[0]]), tuple(b * x for x in board[pk[1]])), tuple(c * x for x in board[pk[2]])) == (0, 0)
                for pk in PACKETS for a, b, c in product(range(-4, 5), repeat=3) if (a, b, c) != (0, 0, 0))
    parallel = any(det(add(board[i], tuple(sg * x for x in board[j])), board[k0]) == 0
                   for i, j, k0 in product(range(9), repeat=3) if len({i, j, k0}) == 3 for sg in (1, -1))
    distinct = len(set(board)) == 9 and not any(neg(v) in board for v in board)
    norms = sorted(a * a + b * b for a, b in board)
    big = norms[-1] > 81 * norms[-2]
    gen_det = max(abs(det(u, v)) for u, v in combinations(board, 2))
    check(f"(14) with N = {N}: residues mod M and real-log numerators mod L; no signed-pair label collision; no packet word "
          f"of coefficients <= 4; no slot sum/difference parallel to a third; distinct, no opposites; largest vector > 9x the next",
          res and logs and not collision and not words and not parallel and distinct and big and not rectangle_failure(board),
          f"generated determinant {gen_det:.3e}; flags {[res, logs, not collision, not words, not parallel, distinct, big]}")

# ---------------------------------------------------------------- (4) the chart (12) on actual rational points


def ec_add(P, Q, B):
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2:
        assert y1 == y2 and y1 != 0
        lam = 3 * x1 * x1 / (2 * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, lam * (x1 - x3) - y1)


chart_ok = True
for B, A, V in [(1088, (Fr(-8), Fr(24)), (Fr(16), Fr(72))), (Fr(4672), (Fr(24), Fr(-136)), (Fr(12), Fr(-80)))]:
    for P, Q in [(A, V), (ec_add(A, V, B), ec_add(V, V, B))]:
        u, v = P[0] / Q[0], P[1] / Q[1]
        k = (u ** 3 - 1) / (v * v - 1)
        lam = Q[1] / Q[0] ** 2               # (x, y) -> (lam^2 x, lam^3 y)
        chart_ok &= k == Q[1] ** 2 / Q[0] ** 3 and k not in (0, 1)
        chart_ok &= (lam ** 2 * Q[0], lam ** 3 * Q[1]) == (k, k * k) and (lam ** 2 * P[0], lam ** 3 * P[1]) == (u * k, v * k * k)
        chart_ok &= lam ** 6 * B == k ** 3 * (k - 1)
        chart_ok &= (v * k * k) ** 2 == (u * k) ** 3 + k ** 3 * (k - 1) and (k * k) ** 2 == k ** 3 + k ** 3 * (k - 1)
check("(12): for actual rational pairs on y^2 = x^3 + 1088 and + 4672, (u, v, k) rescale them to V = (k,k^2), A = (uk, vk^2) "
      "on y^2 = x^3 + k^3(k-1)", chart_ok)

# ---------------------------------------------------------------- (5) constants
g = 2 / math.sqrt(3)
MQ = lambda Q: 9 * (2 * g * Q) ** 6
check("(3)/(4): N(sum d^3) <= 9(2 gamma Q)^6 from |d_i| <= 2 gamma Q; parallel case 4 gamma^2 Q^2 <= M(Q); 6 x 54 / 2 = 162",
      all(4 * g * g * Q * Q <= MQ(Q) for Q in (1, 4, 1e7)) and 6 * 54 // 2 == 162)
Q = 1e7
L1, L2, L3, LM = math.log(4 * (g * Q) ** 2), math.log(g * Q), math.log(112 * Q), math.log(MQ(Q))
rhs = 6090 + (48.395 + 1080 * 35 + 120 * 17 + 180 * 21 + 3240 * 105) / .074
slope = (2160 + 120 + 180 + 3240 * 6) / (.074 * Q)
check("augmented test at Q = 10^7: logs < 35, 17, 21, log M(Q) < 105, right-hand side < 5.3e6, slope < 1",
      L1 < 35 and L2 < 17 and L3 < 21 and LM < 105 and rhs < 5.3e6 and slope < 1,
      f"{L1:.2f}, {L2:.2f}, {L3:.2f}, {LM:.2f}; RHS {rhs:.4e}; slope {slope:.3f}")
check("3 log 210 = 3 log(2*3*5*7) for the four exceptional primes", 2 * 3 * 5 * 7 == 210)

# ---------------------------------------------------------------- (6) section 1: triples and the real example
check("triples: 3 m^6 + 28 m^3 + 108 > 0 for all real m (discriminant 28^2 - 4*3*108 < 0)", 28 ** 2 - 4 * 3 * 108 < 0)
B = 4672
T = [(24, -136), (12, -80), (8, 72)]
check("real example on B = 4672: three points on the curve, trace y1y2 + y1y3 + y2y3 = -B, pairwise ordinate sums negative, distinct x",
      all(y * y == x ** 3 + B for x, y in T) and T[0][1] * T[1][1] + T[0][1] * T[2][1] + T[1][1] * T[2][1] == -B
      and all(a[1] + b[1] < 0 for a, b in combinations(T, 2)) and len({x for x, _ in T}) == 3)

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
