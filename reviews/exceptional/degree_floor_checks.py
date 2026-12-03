"""Referee check G: the finite inputs of PART2 sections 1, 2 and 4, recomputed from scratch.

  * two-colourings of the mark table with both colours in every packet: each has
    a cross whose centre is the unique cell of its colour in its row and column;
  * directed edges of a three-point orbit: the sum of an unordered pair is unique
    unless it is zero;
  * the reduced Hermitian forms over Z[w] with minimum 2: for c >= 3 every vector
    with y != 0 has value > 2; for (a, b, c) = (2, -1, 2) the vectors of value 2 are
    the unit multiples of (1,0), (0,1), (1,1), there is no value 4, value-3 vectors
    have unit entries, and the relevant determinants are units; for b = 0 all values
    are even (box sufficiency from |v_k|^2 <= (3/4) H(v));
  * the budget partition: with excess degrees in {0,1,3,4,5} (no degree 4) and total
    excess <= 5, every board has a perpendicular pair of full degree-two packets or
    a packet of type (2,2,3); with b = 0 (even degrees, excess <= 4) there is a full
    degree-two packet;
  * bridgeless supports in K_{3,3} of size <= 6 are exactly the 4-cycles, the
    Hamiltonian 6-cycles and the K_{2,3}'s, none of size 5; on a Hamiltonian
    6-cycle alternate edges form matchings, adjacent edges meet at a vertex whose
    third edge is frozen, and opposite edges carry opposite exponents.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product

CELLS = [(i, j) for i in range(3) for j in range(3)]
ROWS = [[(i, j) for j in range(3)] for i in range(3)]
COLS = [[(i, j) for i in range(3)] for j in range(3)]
PACKETS = ROWS + COLS


def colourings():
    hist = Counter()
    for bits in product((0, 1), repeat=9):
        col = dict(zip(CELLS, bits))
        if any(len({col[c] for c in pk}) < 2 for pk in PACKETS):
            continue
        good = 0
        for (i, j) in CELLS:
            k = col[(i, j)]
            row_unique = sum(col[(i, t)] == k for t in range(3)) == 1
            col_unique = sum(col[(t, j)] == k for t in range(3)) == 1
            good += row_unique and col_unique
        hist[good] += 1
    return hist


def directed_edges():
    edges = [(s, t) for s in range(3) for t in range(3) if s != t]
    vec = lambda e: tuple((k == e[0]) - (k == e[1]) for k in range(3))
    sums = {}
    pairs = [(e, f) for i, e in enumerate(edges) for f in edges[i:]]
    for e, f in pairs:
        s = tuple(x + y for x, y in zip(vec(e), vec(f)))
        sums.setdefault(s, []).append((e, f))
    repeated = {s for s, v in sums.items() if len(v) > 1}
    return len(pairs), repeated


def norm(z):
    a, b = z
    return a*a - a*b + b*b


def mul(z, w):
    a, b = z
    c, d = w
    return (a*c - b*d, a*d + b*c - b*d)


def conj(z):
    a, b = z
    return (a - b, -b)


def herm(x, y, A, B, C):
    """H(x, y) = A|x|^2 + 2 Re(B x conj(y)) + C|y|^2 for B an Eisenstein integer."""
    xy = mul(x, conj(y))
    # 2 Re(z) for z = u + v w equals 2u - v
    t = mul(B, xy)
    return A*norm(x) + (2*t[0] - t[1]) + C*norm(y)


def eisenstein_box(maxnorm):
    return [(u, v) for u in range(-4, 5) for v in range(-4, 5) if norm((u, v)) <= maxnorm]


def hermitian_checks():
    box = eisenstein_box(4)                     # |entry|^2 <= (3/4) * 5 < 4
    units = [z for z in box if norm(z) == 1]
    # b = -1 form
    vals = Counter()
    deg2, deg3 = set(), set()
    for x, y in product(box, repeat=2):
        h = herm(x, y, 2, (-1, 0), 2)
        if h == 2:
            deg2.add((x, y))
        if h == 3:
            deg3.add((x, y))
        if 1 <= h <= 5:
            vals[h] += 1
    expected2 = {(mul(u, d[0]), mul(u, d[1])) for u in units for d in [((1, 0), (0, 0)), ((0, 0), (1, 0)), ((1, 0), (1, 0))]}
    assert deg2 == expected2
    assert vals[4] == 0 and vals[1] == 0
    assert all(norm(x) == 1 and norm(y) == 1 for x, y in deg3)
    short = [((1, 0), (0, 0)), ((0, 0), (1, 0)), ((1, 0), (1, 0))]
    det = lambda v, w: (mul(v[0], w[1])[0] - mul(v[1], w[0])[0], mul(v[0], w[1])[1] - mul(v[1], w[0])[1])
    assert all(norm(det(v, w)) == 1 for v, w in combinations(short, 2))
    assert all(norm(det(v, w)) == 1 for v in short for w in deg3)
    # b = 0: all values even
    assert all(herm(x, y, 2, (0, 0), 2) % 2 == 0 for x, y in product(box, repeat=2))
    # c >= 3 (reduced, a = 2, |b|^2 <= 4/3 so b in {0, units}): value > 2 when y != 0
    for B in [(0, 0)] + units:
        for C in (3, 4, 5, 6):
            for x, y in product(box, repeat=2):
                if y != (0, 0):
                    assert herm(x, y, 2, B, C) > 2
    # inverse-diagonal bound for reduced forms: 3|b|^2 <= a^2 <= ac  =>  (G^-1)_kk <= 3/(2a)
    for A in range(2, 8):
        for C in range(A, 12):
            for B in eisenstein_box(16):
                if 3*norm(B) <= A*A:
                    det_ = A*C - norm(B)
                    assert Fraction(C, det_) <= Fraction(3, 2*A) and Fraction(A, det_) <= Fraction(3, 2*A)
    return dict(vals)


def budget():
    excess_values = (0, 1, 3, 4, 5)            # degrees 2, 3, 5, 6, 7
    boards = 0
    for ex in product(excess_values, repeat=9):
        if sum(ex) > 5:
            continue
        boards += 1
        e = dict(zip(CELLS, ex))
        full = lambda pk: all(e[c] == 0 for c in pk)
        perp_full = any(full(r) for r in ROWS) and any(full(c) for c in COLS)
        t223 = any(sorted(e[c] for c in pk) == [0, 0, 1] for pk in PACKETS)
        assert perp_full or t223, ex
    # b = 0: even degrees, excess in {0, 2, 4}, total <= 4: a full degree-two packet
    for ex in product((0, 2, 4), repeat=9):
        if sum(ex) > 4:
            continue
        e = dict(zip(CELLS, ex))
        assert any(all(e[c] == 0 for c in pk) for pk in PACKETS)
    return boards


def supports():
    # edge = cell; vertices = 3 rows + 3 columns
    def bridgeless(S):
        S = list(S)
        for e in S:
            # e lies on a cycle iff its endpoints stay connected without e
            rest = [f for f in S if f != e]
            parent = {}
            def find(v):
                parent.setdefault(v, v)
                while parent[v] != v:
                    v = parent[v]
                return v
            for (i, j) in rest:
                parent[find(('r', i))] = find(('c', j))
            if find(('r', e[0])) != find(('c', e[1])):
                return False
        return True
    kinds = Counter()
    for size in range(1, 7):
        for S in combinations(CELLS, size):
            if bridgeless(S):
                rows_used = {i for i, _ in S}
                cols_used = {j for _, j in S}
                kinds[(size, len(rows_used), len(cols_used))] += 1
    return kinds


def six_cycles():
    count = 0
    for S in combinations(CELLS, 6):
        rest = [c for c in CELLS if c not in S]
        # complement is a perfect matching iff it meets every row and column once
        if sorted(i for i, _ in rest) != [0, 1, 2] or sorted(j for _, j in rest) != [0, 1, 2]:
            continue
        count += 1
        # walk the cycle
        order = [S[0]]
        while len(order) < 6:
            last = order[-1]
            prev = order[-2] if len(order) > 1 else None
            nxt = [c for c in S if c not in order and (c[0] == last[0] or c[1] == last[1])
                   and (prev is None or not ((c[0] == last[0]) == (prev[0] == last[0])))]
            order.append(nxt[0])
        sign = {c: (-1)**k for k, c in enumerate(order)}
        for k in range(6):
            e, f = order[k], order[(k + 1) % 6]
            assert sign[e] == -sign[f]
            # common vertex and its third edge
            if e[0] == f[0]:
                third = [(e[0], j) for j in range(3) if (e[0], j) not in (e, f)][0]
            else:
                third = [(i, e[1]) for i in range(3) if (i, e[1]) not in (e, f)][0]
            assert third in rest
        for k in range(3):
            e, f = order[k], order[k + 3]
            assert sign[e] == -sign[f] and e[0] != f[0] and e[1] != f[1]
        for k in range(2):
            matching = order[k::2]
            assert len({i for i, _ in matching}) == 3 and len({j for _, j in matching}) == 3
    return count


if __name__ == '__main__':
    print('two-colourings with both colours in every packet, by number of good crosses:', dict(colourings()))
    npairs, rep = directed_edges()
    print(f'directed-edge pairs: {npairs}, sums occurring more than once: {rep}')
    print('Hermitian form (2,-1,2): counts of values 1..5 on the box:', hermitian_checks())
    print('budget boards checked:', budget())
    print('bridgeless supports (size, rows, cols):', dict(supports()))
    print('Hamiltonian 6-cycles checked:', six_cycles())
    print('all assertions passed')
