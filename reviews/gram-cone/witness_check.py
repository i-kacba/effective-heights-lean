#!/usr/bin/env python3
"""Independent exact check of the singleton-atom witnesses of classical/gram-cone.

Written from the model definition (rank-two referee report, section 3, and the
gram-cone report, section 1), without importing any code of the author or of
the earlier referee.  Exact rational arithmetic throughout.

Model, for singleton atoms only.  Cells are (row, column), rows and columns
0..2.  For a centre c the two transversals through c give the opposite pairs
(A, B) and (C, D), each ordered by increasing row.  An oriented phase pair
(z, z') and mass m contribute m to the diagonal at c and m * (1 if z == 0 else
-1/2) to <A, B>, likewise z' to <C, D>.  Oriented masses are stored
symmetrically under (z, z') -> (-z, -z'), which is the same as the averaged
conjugate columns of the report.

A word n assigns an Eisenstein integer a + b*omega to each cell.  At an
oriented atom (c; z, z') the word has depth 3 if its support lies in
{A, B, C, D}, n_B = omega^z n_A and n_D = omega^z' n_C; depth 1 if in addition
n_c != 0; otherwise depth 0.  Its demand is the sum of mass * depth over all
atoms; the hard demand keeps the atoms where n_c != 0.  Its model height is
the Hermitian norm of sum_c n_c v_c, computed from the row Gram matrix.
Floor: height >= demand, or height == 0, hard demand == 0 and no unit multiple
of the word has a rational component of never-zero shape (one nonzero entry;
two equal entries on a common transversal; two opposite entries on a common
axis).  Checking all unit multiples is what the unrestricted model does,
because every unit multiple is a word of its own.

Every word with positive demand lies in the module of an active atom, so the
enumeration below (all lambda * S + mu * S' + beta * P_c with lambda, mu, beta
in a box of Z[omega]) covers every word with positive demand and coefficients
in that box.  Words beyond the box are covered by the written case analysis
(see REVIEW.md).

Run:  nice -n 19 python3 -B reviews/gram-cone/witness_check.py
"""
from fractions import Fraction as Fr
from itertools import permutations, product

CELLS = [(i, j) for i in range(3) for j in range(3)]
TRANSVERSALS = [tuple((i, s[i]) for i in range(3)) for s in permutations(range(3))]
ZERO = (0, 0)
OMEGA_POW = [(1, 0), (0, 1), (-1, -1)]          # 1, omega, omega^2
UNITS = OMEGA_POW + [(-1, 0), (0, -1), (1, 1)]


def mul(x, y):
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)   # omega^2 = -1 - omega


def pairs_of(c):
    out = []
    for t in TRANSVERSALS:
        if c in t:
            out.append(tuple(sorted(x for x in t if x != c)))   # increasing row
    assert len(out) == 2
    return out


PAIRS = {c: pairs_of(c) for c in CELLS}
SAME_T = {frozenset(p) for t in TRANSVERSALS for p in
          [(t[0], t[1]), (t[0], t[2]), (t[1], t[2])]}


def same_axis(x, y):
    return x != y and (x[0] == y[0] or x[1] == y[1])


def gram_value(G, x, y):
    return G[x[0]][y[0]]


def height(word, G):
    # Row sums of real and omega parts, then x^T G x + y^T G y - x^T G y.
    X = [0, 0, 0]
    Y = [0, 0, 0]
    for (i, j), (a, b) in word.items():
        X[i] += a
        Y[i] += b
    q = Fr(0)
    for r in range(3):
        for s in range(3):
            q += G[r][s] * (X[r] * X[s] + Y[r] * Y[s] - X[r] * Y[s])
    return q


def depth(word, c, z, z2):
    (A, B), (C, D) = PAIRS[c]
    allowed = {c, A, B, C, D}
    if any(x not in allowed for x in word):
        return 0
    g = lambda x: word.get(x, ZERO)
    if g(B) != mul(OMEGA_POW[z], g(A)) or g(D) != mul(OMEGA_POW[z2], g(C)):
        return 0
    return 1 if g(c) != ZERO else 3


def never_zero(word):
    for u in UNITS:
        w = {x: mul(u, a) for x, a in word.items()}
        for k in (0, 1):
            comp = [(x, a[k]) for x, a in w.items() if a[k] != 0]
            if len(comp) == 1:
                return True
            if len(comp) == 2:
                (x, a), (y, b) = comp
                if frozenset((x, y)) in SAME_T and a == b:
                    return True
                if same_axis(x, y) and a == -b:
                    return True
    return False


def check_gram(G, masses):
    for c in CELLS:
        ms = masses.get(c, {})
        for (z, z2), m in ms.items():
            assert ms.get(((-z) % 3, (-z2) % 3)) == m, "masses not conjugation symmetric"
        assert sum(ms.values(), Fr(0)) == gram_value(G, c, c), ("diagonal", c)
        for k, (A, B) in enumerate(PAIRS[c]):
            pairing = sum((m * (1 if zz[k] == 0 else Fr(-1, 2)) for zz, m in ms.items()), Fr(0))
            assert pairing == gram_value(G, A, B), ("pairing", c, A, B)


def box(K):
    return [(a, b) for a in range(-K, K + 1) for b in range(-K, K + 1)]


def check_floors(G, masses, K):
    atoms = [(c, z, z2, m) for c, ms in masses.items() for (z, z2), m in ms.items() if m]
    seen = set()
    stats = {"words": 0, "positive demand": 0, "identity escapes": 0, "min slack": None}
    escapes = []
    B = box(K)
    for c, z, z2, _ in atoms:
        (A, Bc), (C, D) = PAIRS[c]
        for lam, mu, beta in product(B, repeat=3):
            word = {}
            for x, a in ((A, lam), (Bc, mul(OMEGA_POW[z], lam)), (C, mu),
                         (D, mul(OMEGA_POW[z2], mu)), (c, beta)):
                if a != ZERO:
                    word[x] = a
            if not word:
                continue
            key = tuple(sorted(word.items()))
            if key in seen:
                continue
            seen.add(key)
            stats["words"] += 1
            demand = hard = Fr(0)
            for c2, y, y2, m in atoms:
                d = depth(word, c2, y, y2)
                if d:
                    demand += m * d
                    if word.get(c2, ZERO) != ZERO:
                        hard += m * d
            if not demand:
                continue
            stats["positive demand"] += 1
            q = height(word, G)
            if q >= demand:
                s = q - demand
                stats["min slack"] = s if stats["min slack"] is None else min(stats["min slack"], s)
                continue
            assert q == 0 and hard == 0 and not never_zero(word), ("floor fails", word, q, demand, hard)
            stats["identity escapes"] += 1
            escapes.append(word)
    return stats, escapes


def row_masses(per_row):
    """per_row[i] = dict of oriented masses for every centre in row i."""
    return {c: dict(per_row[c[0]]) for c in CELLS if per_row[c[0]]}


def oriented(unoriented):
    out = {}
    for (z, z2), m in unoriented.items():
        conj = ((-z) % 3, (-z2) % 3)
        if conj == (z, z2):
            out[(z, z2)] = Fr(m)
        else:
            out[(z, z2)] = Fr(m) / 2
            out[conj] = Fr(m) / 2
    return out


def escape_kind(word):
    """Describe an escaping word by its support pattern relative to its centre."""
    rows = sorted({x[0] for x in word})
    return f"{len(word)} cells in rows {rows}"


def run(label, G, masses, K):
    check_gram(G, masses)
    stats, escapes = check_floors(G, masses, K)
    kinds = {}
    for w in escapes:
        kinds[escape_kind(w)] = kinds.get(escape_kind(w), 0) + 1
    print(f"{label}: Gram equations exact; box |coeff| <= {K}: {stats}; escape supports {kinds}")
    return escapes


if __name__ == "__main__":
    # Witness 1: rows e, e, e+f; row 0/1 poles (0,0) mass 1; row 2 poles
    # (0,0), (0,1), (1,0) mass 2/3 each (unoriented).
    G1 = [[1, 1, 1], [1, 1, 1], [1, 1, 2]]
    m_low = oriented({(0, 0): 1})
    m_top = oriented({(0, 0): Fr(2, 3), (0, 1): Fr(2, 3), (1, 0): Fr(2, 3)})
    esc = run("rank-two witness (e,e,e+f)", [[Fr(x) for x in r] for r in G1],
              row_masses([m_low, m_low, m_top]), 3)
    # The mixed-phase zero words at a top pole: (1+omega)(A+B) - 2(C + omega D) and its partner.
    c = (2, 0)
    (A, B), (C, D) = PAIRS[c]
    W = {A: (1, 1), B: (1, 1), C: (-2, 0), D: (0, -2)}
    assert height(W, [[Fr(x) for x in r] for r in G1]) == 0 and not never_zero(W)
    assert depth(W, c, 0, 1) == 3
    print("  mixed word W = (1+w)(A+B) - 2(C + w D): model height 0, depth 3 at (0,1), escapes individually")

    # Witness 2: rows 0, e, f; poles in rows 1 and 2 carry (0,0) mass 1/3 and (1,2) mass 2/3.
    G2 = [[0, 0, 0], [0, 1, 0], [0, 0, 1]]
    m2 = oriented({(0, 0): Fr(1, 3), (1, 2): Fr(2, 3)})
    run("rank-two witness (0,e,f)", [[Fr(x) for x in r] for r in G2], row_masses([{}, m2, m2]), 3)

    # Rank three: orthonormal rows, every ordered pair of different phases mass 1/6.
    I3 = [[Fr(int(r == s)) for s in range(3)] for r in range(3)]
    m3 = {zz: Fr(1, 6) for zz in product(range(3), repeat=2) if zz[0] != zz[1]}
    run("rank-three witness (e1,e2,e3)", I3, row_masses([m3, m3, m3]), 2)

    # Rank three, the open family: a row Gram B with ||B - I||_op <= 1/20.
    Bm = [[Fr(41, 40), Fr(1, 80), Fr(-1, 80)],
          [Fr(1, 80), Fr(39, 40), Fr(1, 80)],
          [Fr(-1, 80), Fr(1, 80), Fr(1)]]
    fam = []
    for i in range(3):
        j, k = [r for r in range(3) if r != i]
        h = Bm[i][i]
        p = (1 + 2 * Bm[j][k] / h) / 3
        ms = {}
        for zz in ((0, 1), (0, 2), (1, 0), (2, 0)):
            ms[zz] = h * p / 2
        for zz in ((1, 2), (2, 1)):
            ms[zz] = h * (1 - 2 * p) / 2
        fam.append(ms)
    run("rank-three open family at a sample B", Bm, row_masses(fam), 2)
