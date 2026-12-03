"""Referee's independent check of the pencil census in squares/fibrations/REPORT.md §4.

Independent of pencils.py: no labels, no blowup recipe, no component counts.
Fibre multiplicities are computed from valuations along arcs, and the Stein base
from restriction of characters to a generic member.

* Cover: for a subspace W of the even subsets of the nine cell lines
  L_ij = m + iS + jD, the multiquadratic cover of P^2 adjoining the square roots
  of prod_{L in A} L / L_00^{|A|}, A in W (W = all even subsets: the nine-root
  surface; smaller W: its sign quotients).
* Multiplicity of a fibre {t = t0} of a plane pencil t = Q1/Q2 (Q1 the member):
  for an arc phi(s) = P + s^a U + s^b V in the plane, centred on the member,
  the lifted arc on any smooth model has order e(phi) * ord_s(t o phi), with
  e = 2 iff some character in W has odd order along phi.  Every component of a
  smooth model's fibre is reached by such an arc transversally (the components
  are monomial valuations in line coordinates at crossings, base points and the
  node, and their tangent refinements); every arc value is a positive combination
  of component multiplicities.  Hence gcd and min over arcs are the gcd and min
  of the fibre before Stein factorisation.
* Stein base: characters whose restriction to a random member is a constant
  times a square (exact divisor parity on the member's rational parametrisation).
  Its ramification index r(t0) is 2 iff such a character has odd order along a
  component of the member.  Orbifold multiplicity on the Stein base = value / r.

Pure Python 3, no dependencies.  Run: python3 -I census.py
"""
import random
from fractions import Fraction
from itertools import combinations, product
from math import gcd

random.seed(20261203)
CELLS = sorted((1, i, j) for i, j in product((-1, 0, 1), repeat=2))  # lexicographic


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def det3(a, b, c):
    return dot(a, cross(b, c))


def prim(v):
    g = 0
    for x in v:
        g = gcd(g, abs(x))
    v = tuple(x // g for x in v)
    return v if next(x for x in v if x) > 0 else tuple(-x for x in v)


def is_cell(line):
    p = prim(line)
    return p if p in CELLS else None


# ---------- arrangement ----------
crossings = sorted({prim(cross(a, b)) for a, b in combinations(CELLS, 2)})
inc = {p: [L for L in CELLS if dot(L, p) == 0] for p in crossings}
mult_count = {}
for p in crossings:
    mult_count[len(inc[p])] = mult_count.get(len(inc[p]), 0) + 1
assert mult_count == {2: 12, 3: 8}, mult_count


def rand_point():
    return tuple(random.randint(-97, 97) for _ in range(3))


def line_through(q):
    """a random line through q that is not a cell line"""
    while True:
        c = cross(q, rand_point())
        if c != (0, 0, 0) and prim(c) not in CELLS:
            return prim(c)


def point_on(line, avoid_lines=()):
    while True:
        c = cross(line, rand_point())
        if c == (0, 0, 0):
            continue
        p = prim(c)
        if all(dot(l, p) != 0 for l in avoid_lines):
            return p


# ---------- arcs ----------
def ord_along(line, P, U, V, a, b):
    if dot(line, P) != 0:
        return 0
    lu, lv = dot(line, U), dot(line, V)
    if a < b:
        return a if lu else b
    if a > b:
        return b if lv else a
    return a  # equal exponents, generic coefficients


def arcs_at(P, through):
    """arcs centred at P; directions along every given line through P, plus generic ones"""
    dirs = []
    for line in through:
        if dot(line, P) == 0:
            dirs.append(point_on(line))
    dirs += [rand_point(), rand_point()]
    out = []
    for U, V in product(dirs, repeat=2):
        if U == V or det3(P, U, V) == 0:
            continue
        for a in range(1, 5):
            for b in range(a, 5):
                out.append((P, U, V, a, b))
    return out


def member_multiplicities(member, other, centres, Wbasis):
    """gcd and min over arcs of e*ord(t), t = prod(member)/prod(other)"""
    allines = list(CELLS) + list(member) + list(other)
    pts = set(centres)
    for L in member:
        pts.add(point_on(L, avoid_lines=[l for l in allines if prim(l) != prim(L)]))
        for p in crossings:
            if dot(L, p) == 0:
                pts.add(p)
    g, mn, values = 0, None, set()
    for P in pts:
        for P_, U, V, a, b in arcs_at(P, allines):
            ot = sum(ord_along(l, P, U, V, a, b) for l in member) - \
                sum(ord_along(l, P, U, V, a, b) for l in other)
            if ot <= 0:
                continue
            par = 0
            for k, L in enumerate(CELLS):
                if ord_along(L, P, U, V, a, b) % 2:
                    par |= 1 << k
            e = 2 if any(bin(w & par).count("1") % 2 for w in Wbasis) else 1
            v = e * ot
            g, mn = gcd(g, v), v if mn is None else min(mn, v)
            values.add(v)
    return g, mn, values


# ---------- Stein characters by restriction to a random member ----------
def poly_mul(p, q):
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def poly_add(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p = p[:-1]
    return p


def divisor_keys(q, total_degree):
    """divisor on P^1 of a binary form of the given degree, as {key: multiplicity}"""
    q = trim([Fraction(x) for x in q])
    deg = len(q) - 1
    keys = {}
    if deg < total_degree:
        keys["inf"] = total_degree - deg
    if deg == 1:
        keys[("r", -q[0] / q[1])] = keys.get(("r", -q[0] / q[1]), 0) + 1
    elif deg == 2:
        a, b, c = q[2], q[1], q[0]
        disc = b * b - 4 * a * c
        num, den = disc.numerator, disc.denominator
        if disc >= 0 and _isqrt(num) ** 2 == num and _isqrt(den) ** 2 == den:
            s = Fraction(_isqrt(num), _isqrt(den))
            for root in ((-b + s) / (2 * a), (-b - s) / (2 * a)):
                keys[("r", root)] = keys.get(("r", root), 0) + 1
        else:
            keys[("q", b / a, c / a)] = 1
    return keys


def _isqrt(n):
    from math import isqrt
    return isqrt(n)


def stein_characters(restricted):
    """restricted: per cell line its divisor on the member; returns even subsets with even divisor"""
    S = []
    for A in range(1 << 9):
        if bin(A).count("1") % 2:
            continue
        tot = {}
        for k in range(9):
            if A >> k & 1:
                for key, m in restricted[k].items():
                    tot[key] = tot.get(key, 0) + m
        if all(m % 2 == 0 for m in tot.values()):
            S.append(A)
    return S


def conic_stein(base, Q1, Q2):
    return sorted(set(_conic_stein(base, Q1, Q2)) & set(_conic_stein(base, Q1, Q2)))


def _conic_stein(base, Q1, Q2):
    b1 = base[0]
    while True:  # a smooth member: the symmetric matrix of Q1 + t1 Q2 is invertible
        t1 = Fraction(random.randint(2, 500), random.randint(501, 999))
        M = [[Fraction(Q1[0][i] * Q1[1][j] + Q1[0][j] * Q1[1][i], 2)
              + t1 * Fraction(Q2[0][i] * Q2[1][j] + Q2[0][j] * Q2[1][i], 2) for j in range(3)] for i in range(3)]
        detM = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
        if detM != 0:
            break

    def Q(V):
        return dot(Q1[0], V) * dot(Q1[1], V) + t1 * dot(Q2[0], V) * dot(Q2[1], V)
    V0, V1 = rand_point(), rand_point()
    # coordinates of P(u) = -Q(V(u)) b1 + 2 B(b1, V(u)) V(u), V(u) = V0 + u V1
    def Vu(c0, c1):
        return [[Fraction(c0[k]), Fraction(c1[k])] for k in range(3)]
    Vpol = Vu(V0, V1)

    def form_on(vec_polys, lin):
        r = [Fraction(0)]
        for k in range(3):
            r = poly_add(r, [lin[k] * x for x in vec_polys[k]])
        return r
    # Q(V(u)) as polynomial: Q is a sum of products of linear forms
    QV = poly_add(poly_mul(form_on(Vpol, Q1[0]), form_on(Vpol, Q1[1])),
                  [t1 * x for x in poly_mul(form_on(Vpol, Q2[0]), form_on(Vpol, Q2[1]))])
    # B(b1, V) = (Q(b1+V) - Q(b1) - Q(V)) / 2, linear in V
    def Bb(V):
        return (Q(tuple(b1[k] + V[k] for k in range(3))) - Q(b1) - Q(V)) / 2
    Bpol = [Bb(V0), Bb(tuple(V0[k] + V1[k] for k in range(3))) - Bb(V0)]
    Pu = [poly_add([-x * b1[k] for x in QV], [2 * y for y in poly_mul(Bpol, Vpol[k])]) for k in range(3)]
    restricted = [divisor_keys(form_on(Pu, L), 2) for L in CELLS]
    return stein_characters(restricted)


def line_stein(q):
    return sorted(set(_line_stein(q)) & set(_line_stein(q)))


def _line_stein(q):
    R = rand_point()
    restricted = [divisor_keys([Fraction(dot(L, q)), Fraction(dot(L, R))], 1) for L in CELLS]
    return stein_characters(restricted)


def orbifold_degree(cands, d):
    """cands: list of (r, m) per candidate value on the plane parameter line; Stein degree d"""
    twog2 = -2 * d + sum(d - d // r for r, m in cands)
    return twog2 + sum((d // r) * (1 - Fraction(1, m)) for r, m in cands), twog2


def span(basis):
    s = {0}
    for b in basis:
        s |= {x ^ b for x in s}
    return s


def analyse_conic(base, Wbasis, Sfull):
    a, b, c, d = base
    pairings = [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
    Wspan = span(Wbasis)
    S = [x for x in Sfull if x in Wspan]
    out = []
    for k, ((p, q), (r_, s_)) in enumerate(pairings):
        l1, l2 = prim(cross(p, q)), prim(cross(r_, s_))
        if not (is_cell(l1) and is_cell(l2)):
            continue
        (o1, o2), (o3, o4) = pairings[(k + 1) % 3]
        other = (prim(cross(o1, o2)), prim(cross(o3, o4)))
        g, mn, vals = member_multiplicities((l1, l2), other, base, Wbasis)
        k1 = CELLS.index(l1)
        r = 2 if any(x >> k1 & 1 for x in S) else 1
        assert g % r == 0 and mn % r == 0
        out.append((r, g // r, mn // r, (l1, l2), vals))
    return out, len(S)


def main():
    full = [1 << k | 1 << 8 for k in range(8)]  # even subsets: basis {L_k, L_8}
    assert len(span(full)) == 256
    # all four-point conic pencils, no three collinear
    pencils = [B for B in combinations(crossings, 4)
               if all(det3(x, y, z) != 0 for x, y, z in combinations(B, 3))]
    dist = {}
    for B in pencils:
        a, b, c, d = B
        k = sum(1 for (p, q), (r, s) in [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
                if is_cell(cross(p, q)) and is_cell(cross(r, s)))
        dist[k] = dist.get(k, 0) + 1
    print(f"crossings: {mult_count}; four-point conic pencils: {len(pencils)}; "
          f"by number of cell-line degenerate members: {dict(sorted(dist.items()))}")
    assert len(pencils) == 2776 and dist == {0: 1042, 1: 1500, 2: 234}

    # full nine-root surface: every conic pencil
    doubles, stein_sizes, worst = 0, {}, Fraction(-10)
    for B in pencils:
        a, b, c, d = B
        Q1 = (prim(cross(a, b)), prim(cross(c, d)))
        Q2 = (prim(cross(a, c)), prim(cross(b, d)))
        Sfull = conic_stein(B, Q1, Q2)
        res, dS = analyse_conic(B, full, Sfull)
        stein_sizes[dS] = stein_sizes.get(dS, 0) + 1
        ncell = sum(1 for _ in res)
        assert dS == (4 if ncell == 3 else 2 if ncell == 2 else 1), (B, dS, ncell)
        doubles += sum(1 for r, mg, mm, _, _ in res if mg == 2)
        # simply connected surface: the classical orbifold base must have trivial pi_1^orb,
        # i.e. at most one multiple point (all multiplicities here are 1 or 2)
        multiple_points = sum(dS // r for r, mg, mm, _, _ in res if mg >= 2)
        assert multiple_points <= 1, (B, res)
        for which in (1, 2):
            deg, _ = orbifold_degree([(x[0], x[which]) for x in res], dS)
            worst = max(worst, deg)
    print(f"nine-root surface: Stein degrees over the 2776 pencils {stein_sizes}; "
          f"classical double fibres: {doubles}; largest orbifold canonical degree "
          f"(gcd or min): {worst}")
    assert doubles == 1500 and worst < 0

    # line pencils: all 20 crossings, three random points on each cell line, a generic point
    centres = list(crossings) + [point_on(L, [l for l in CELLS if l != L]) for L in CELLS for _ in range(3)]
    centres.append(rand_point())
    line_doubles, worst = 0, Fraction(-10)
    for q in centres:
        S = line_stein(q)
        through = [L for L in CELLS if dot(L, q) == 0]
        cands = []
        for L in through:
            Mline = line_through(q)
            g, mn, _ = member_multiplicities((L,), (Mline,), [q], full)
            r = 2 if any(x >> CELLS.index(L) & 1 for x in S) else 1
            cands.append((r, g // r, mn // r))
            line_doubles += (g // r == 2)
        assert sum(len(S) // c[0] for c in cands if c[1] >= 2) <= 1
        for which in (1, 2):
            deg, _ = orbifold_degree([(c[0], c[which]) for c in cands], len(S))
            worst = max(worst, deg)
    print(f"nine-root surface, {len(centres)} line pencils (20 crossings, 27 points on single "
          f"cell lines, 1 generic): classical double fibres {line_doubles}; largest orbifold "
          f"canonical degree {worst}")
    assert line_doubles == 0 and worst < 0

    # the report's example: rank-two quotient, labels 0,0,0,2,1,2,2,2,1
    labels = [0, 0, 0, 2, 1, 2, 2, 2, 1]
    Wex = [sum(1 << k for k in range(9) if labels[k] >> bit & 1) for bit in (0, 1)]
    Bex = ((0, 0, 1), (0, 1, -1), (1, -2, -1), (1, -1, -1))
    member = ((1, 0, 0), (1, 0, 1))
    other = (prim((2, 1, 0)), prim((2, 1, 1)))
    assert all(sum(dot(l, p) == 0 for l in member) == 1 and sum(dot(l, p) == 0 for l in other) == 1 for p in Bex)
    g, mn, vals = member_multiplicities(member, other, Bex, Wex)
    a, b, c, d = Bex
    Sfull = conic_stein(Bex, (prim(cross(a, b)), prim(cross(c, d))), (prim(cross(a, c)), prim(cross(b, d))))
    Wsp = span(Wex)
    S = [x for x in Sfull if x in Wsp]
    print(f"example pencil t = m(m+D)/((2m+S)(2m+S+D)) on the rank-two quotient: Stein degree "
          f"{len(S)}, fibre t = 0 has gcd {g}, min {mn}, arc multiplicities {sorted(vals)[:6]}...")
    assert len(S) == 1 and g == 1 and mn == 2 and 3 in vals
    # the same fibre on the full surface is a classical double fibre
    g2, mn2, _ = member_multiplicities(member, other, Bex, full)
    assert (g2, mn2) == (2, 2)

    # random sign quotients x random conic pencils, and every line pencil centre
    n_pairs, gcd1min2, worst = 0, 0, Fraction(-10)
    for trial in range(400):
        rank = random.randint(1, 7)
        while True:
            Wb = [random.choice(sorted(span(full) - {0})) for _ in range(rank)]
            if len(span(Wb)) == 1 << rank:
                break
        B = random.choice(pencils)
        a, b, c, d = B
        Sfull = conic_stein(B, (prim(cross(a, b)), prim(cross(c, d))), (prim(cross(a, c)), prim(cross(b, d))))
        res, dS = analyse_conic(B, Wb, Sfull)
        n_pairs += 1
        gcd1min2 += sum(1 for r, mg, mm, _, _ in res if mg == 1 and mm == 2)
        for which in (1, 2):
            deg, _ = orbifold_degree([(x[0], x[which]) for x in res], dS)
            worst = max(worst, deg)
        q = random.choice(centres)
        S = [x for x in line_stein(q) if x in span(Wb)]
        cands = []
        for L in [L for L in CELLS if dot(L, q) == 0]:
            gg, mm, _ = member_multiplicities((L,), (line_through(q),), [q], Wb)
            r = 2 if any(x >> CELLS.index(L) & 1 for x in S) else 1
            cands.append((r, gg // r, mm // r))
        for which in (1, 2):
            deg, _ = orbifold_degree([(cc[0], cc[which]) for cc in cands], len(S))
            worst = max(worst, deg)
    print(f"{n_pairs} random (sign quotient, conic pencil) pairs and as many line pencils: "
          f"largest orbifold canonical degree {worst}; fibres with gcd 1 and min 2 met: {gcd1min2}")
    assert worst < 0
    print("ALL PASS")


if __name__ == "__main__":
    main()
