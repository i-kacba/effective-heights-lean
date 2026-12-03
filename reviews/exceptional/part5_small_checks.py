"""Referee checks (part 5): finite statements in PART4 sections 3 and 5, own code.

(1) Section 3 constants from h/mu < 97: coefficient cap, minor cap, S, degree,
    Segre, root and genus ceilings, field degree with deg_L >= 27.
(2) "No projective ray occupies five or more edges": all set partitions of the
    nine slots of the 3x3 grid into rays, subject to the refereed restrictions
    (each packet has slope rank two; at least three slopes; a ray repeated in
    two packets forces equal singleton rays; no monochromatic four-arm cross).
(3) The pivot hexagon: column pairs with |a|,|b|,|a-b| <= 2 (or |a+b| <= 2)
    give integer pivot determinants of magnitude at most four.
(4) Exact circulation sign test, own implementation (strongly connected
    components, exact direction sweep over P^1(R)): the Latin no-unit board
    (1,2),(2,1),(2,0) with all 512 signs, and the section-3 gap witness
    (minors, saturation, distinct slopes, test).
"""

from itertools import combinations, product
from math import gcd, isqrt

ROWS = [[3*i + j for j in range(3)] for i in range(3)]
COLS = [[3*i + j for i in range(3)] for j in range(3)]
PACKETS = ROWS + COLS


def constants():
    ratio = 97
    cap = isqrt(4*ratio // 3)                     # |A_ij|^2 <= 4h/(3mu) < 388/3
    assert cap*cap <= 4*ratio/3 < (cap + 1)**2
    S_max = 27*ratio*ratio - 1                    # S < 27 (h/mu)^2, integer
    p_max = int(2*ratio/3**.5)                    # |p_ij| <= (2/sqrt 3) h/mu
    deg = 2*S_max
    genus = 1 + 9*(S_max // 6)
    field = deg // 27
    return dict(cap=cap, S_lt=S_max + 1, p_max=p_max, deg=deg, segre=3*deg, root=8*deg,
                genus=genus, field_over_K=field, absolute=6*field,
                v_cap=isqrt(int(S_max/5 + 5/4)), word=S_max // 6)


def set_partitions(n):
    def rec(k, blocks):
        if k == n:
            yield [list(b) for b in blocks]
            return
        for b in blocks:
            b.append(k)
            yield from rec(k + 1, blocks)
            b.pop()
        blocks.append([k])
        yield from rec(k + 1, blocks)
        blocks.pop()
    yield from rec(0, [])


def admissible(colour):
    rays = set(colour)
    if len(rays) < 3:
        return False
    for pk in PACKETS:
        if len({colour[i] for i in pk}) == 1:
            return False
    for ray in rays:
        singletons = set()
        for pk in PACKETS:
            if sum(colour[i] == ray for i in pk) == 2:
                singletons.add(next(colour[i] for i in pk if colour[i] != ray))
        if len(singletons) > 1:
            return False
    for r, c in product(range(3), repeat=2):
        arms = [colour[3*r + j] for j in range(3) if j != c] + [colour[3*i + c] for i in range(3) if i != r]
        if len(set(arms)) == 1:
            return False
    return True


def ray_multiplicity():
    best, count = 0, 0
    for part in set_partitions(9):
        colour = [0]*9
        for k, block in enumerate(part):
            for i in block:
                colour[i] = k
        if admissible(colour):
            count += 1
            best = max(best, max(len(b) for b in part))
    return count, best


def hexagon():
    best = 0
    for sign in (1, -1):
        pts = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if abs(a - sign*b) <= 2]
        best = max(best, max(abs(x[0]*y[1] - x[1]*y[0]) for x in pts for y in pts))
    return best


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def every_edge_on_cycle(matrix, v):
    reach = [[i == j for j in range(6)] for i in range(6)]
    edges = []
    for i, row in enumerate(matrix):
        s = row[0]*v[0] + row[1]*v[1]
        if s:
            u, w = (i // 3, 3 + i % 3) if s > 0 else (3 + i % 3, i // 3)
            edges.append((u, w))
            reach[u][w] = True
    for k in range(6):
        for i in range(6):
            if reach[i][k]:
                for j in range(6):
                    if reach[k][j]:
                        reach[i][j] = True
    return all(reach[w][u] for u, w in edges)


def directions(matrix):
    crit = set()
    for a, b in matrix:
        d = (b, -a)
        if d[1] < 0 or (d[1] == 0 and d[0] < 0):
            d = (-d[0], -d[1])
        g = gcd(*d)
        crit.add((d[0]//g, d[1]//g))
    # sort by angle in [0, pi)
    from functools import cmp_to_key
    crit = sorted(crit, key=cmp_to_key(lambda x, y: -1 if det(x, y) > 0 else (1 if det(x, y) < 0 else 0)))
    mids = [(x[0] + y[0], x[1] + y[1]) for x, y in zip(crit, crit[1:])]
    mids.append((crit[-1][0] - crit[0][0], crit[-1][1] - crit[0][1]))
    return crit + mids


def passes(matrix):
    return any(every_edge_on_cycle(matrix, v) for v in directions(matrix))


def latin():
    slopes = ((1, 2), (2, 1), (2, 0))
    unsigned = [slopes[(i + j) % 3] for i, j in product(range(3), repeat=2)]
    ok = 0
    for signs in product((1, -1), repeat=9):
        ok += passes([(a*s, b*s) for (a, b), s in zip(unsigned, signs)])
    return ok, 512 - ok


def gap_witness():
    W = [(1, 0), (0, -1), (-1, -1), (-3, -4), (4, -3), (-6, -1), (-1, -6), (-7, 2), (2, 7)]
    minors = [abs(det(x, y)) for x, y in combinations(W, 2)]
    g = 0
    for m in minors:
        g = gcd(g, m)
    slopes = {(a//gcd(a, b), b//gcd(a, b)) if (a, b) > (0, 0) else (-a//gcd(a, b), -b//gcd(a, b)) for a, b in W}
    return dict(max_minor=max(minors), S=sum(m*m for m in minors), gcd=g, distinct_slopes=len(slopes),
                max_row_height=max(a*a + b*b for a, b in W), max_entry=max(max(abs(a), abs(b)) for a, b in W),
                circulation=passes(W))


def nonunit_pivots():
    """Integer pivots (a, b), entries in [-2, 2], |det| >= 2, reference third row c = m a + n b
    in range, such that the rows with non-unit determinant against a, b, c have coprime
    pairwise determinants (necessary for a saturated no-unit completion).  Orbits under
    coordinate swap and coordinate sign changes, computed by closure (no canonical form)."""
    rng = range(-2, 3)
    rows = [r for r in product(rng, repeat=2) if r != (0, 0)]
    moves = [lambda r: (r[1], r[0]), lambda r: (-r[0], r[1]), lambda r: (r[0], -r[1])]
    out = {}
    for name, (m, n) in (('mixed', (1, -1)), ('all-same', (-1, -1)), ('parallel +2', (2, 0)), ('parallel -2', (-2, 0))):
        good = set()
        for a, b in product(rows, repeat=2):
            c = (m*a[0] + n*b[0], m*a[1] + n*b[1])
            if abs(det(a, b)) < 2 or c == (0, 0) or max(map(abs, c)) > 2:
                continue
            allowed = [r for r in rows if all(abs(det(r, q)) != 1 for q in (a, b, c))]
            g = 0
            for x, y in combinations(allowed, 2):
                g = gcd(g, det(x, y))
            if g == 1:
                good.add((a, b))
        seen, counts = set(), {}
        for pair in sorted(good):
            if pair in seen:
                continue
            orbit, todo = {pair}, [pair]
            while todo:
                a, b = todo.pop()
                for f in moves:
                    q = (f(a), f(b))
                    if q not in orbit:
                        orbit.add(q)
                        todo.append(q)
            assert orbit <= good
            seen |= orbit
            d = abs(det(*pair))
            counts[d] = counts.get(d, 0) + 1
        out[name] = dict(sorted(counts.items()))
    return out


if __name__ == '__main__':
    c = constants()
    print('section 3 constants:', c)
    assert c == dict(cap=11, S_lt=254043, p_max=112, deg=508084, segre=1524252, root=4064672,
                     genus=381061, field_over_K=18817, absolute=112902, v_cap=225, word=42340)
    n, best = ray_multiplicity()
    print('admissible ray partitions:', n, ' largest ray multiplicity:', best)
    assert best <= 4
    print('pivot hexagon: max |det| =', hexagon())
    assert hexagon() == 4
    print('Latin (1,2),(2,1),(2,0) boards: pass, fail =', latin())
    gw = gap_witness()
    print('gap witness:', gw)
    assert gw == dict(max_minor=53, S=13520, gcd=1, distinct_slopes=9, max_row_height=53, max_entry=7,
                      circulation=True)
    nu = nonunit_pivots()
    print('nonunit integer pivot orbits by |det|:', nu)
    assert nu['mixed'] == nu['all-same'] == {3: 3, 4: 6}
    print('all assertions passed')
