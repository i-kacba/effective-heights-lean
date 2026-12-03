#!/usr/bin/env python3
"""Exact finite checks of the single-pole plus all-places model."""

from collections import Counter
from itertools import combinations, permutations, product
from math import gcd


CELLS = range(9)
LINES = [tuple(3 * i + p[i] for i in range(3)) for p in permutations(range(3))]
THROUGH = [[tuple(x for x in line if x != c) for line in LINES if c in line] for c in CELLS]
UNITS = ((1, 0), (0, 1), (-1, -1), (-1, 0), (0, -1), (1, 1))
COEFFS = UNITS + ((2, 0), (-2, 0), (3, 0), (-3, 0), (1, -1), (-1, 1), (2, 1), (1, 2))
ZERO = (0, 0)


def times(x, y):
    a, b = x
    c, d = y
    return a * c - b * d, a * d + b * c - b * d


def test_vectors():
    forms = set()

    def add(terms):
        forms.add(min(tuple(sorted((i, times(a, u)) for i, a in terms.items())) for u in UNITS))

    for i in CELLS:
        add({i: UNITS[0]})
    for i, j in combinations(CELLS, 2):
        for u in COEFFS:
            add({i: UNITS[0], j: u})
    for i, j, k in combinations(CELLS, 3):
        for u, v in product(UNITS, repeat=2):
            add({i: UNITS[0], j: u, k: v})
    large = ((4, 0), (-4, 0), (2, 2), (-2, -2), (0, 2), (0, -2), (1, -2), (-1, 2))
    for c in CELLS:
        for a, b in THROUGH[c]:
            for u, v in product(UNITS[:4], COEFFS + large):
                add({a: UNITS[0], b: u, c: v})
        (a, b), (a2, b2) = THROUGH[c]
        for z, z2, u in product(UNITS[:3], UNITS[:3], UNITS):
            negative_u = (-u[0], -u[1])
            base = {a: UNITS[0], b: z, a2: negative_u, b2: times(negative_u, z2)}
            add(base)
            for v in UNITS + ((2, 0), (-2, 0), (4, 0), (-4, 0)):
                add({**base, c: v})
    return sorted(forms)


def verify_sublevels():
    counts = Counter()
    for mask in range(1 << 9):
        poles = {c for c in CELLS if mask >> c & 1}
        if any(len(poles.intersection(line)) == 2 for line in LINES):
            continue
        n = len(poles)
        if n == 0 or n == 9:
            counts[n] += 1
        elif len({c // 3 for c in poles}) == 1 or len({c % 3 for c in poles}) == 1:
            counts["axis", n] += 1
        elif tuple(sorted(poles)) in LINES:
            counts["transversal"] += 1
        else:
            assert n == 5 and any(
                poles == {s for s in CELLS if s == c or (s // 3 != c // 3 and s % 3 != c % 3)}
                for c in CELLS
            )
            counts["corner"] += 1
    assert counts == {0: 1, 9: 1, ("axis", 1): 9, ("axis", 2): 18, ("axis", 3): 6,
                      "transversal": 6, "corner": 9}
    print("50 superlevels, including empty and full")


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def height(form, vectors):
    real = [sum(a * vectors[i][j] for i, (a, _) in form) for j in range(len(vectors[0]))]
    imag = [sum(b * vectors[i][j] for i, (_, b) in form) for j in range(len(vectors[0]))]
    return dot(real, real) + dot(imag, imag) - dot(real, imag)


def depth_twice(coeffs, c, z, z2):
    pairs = THROUGH[c]
    if any(coeffs[i] != ZERO and i != c and not any(i in pair for pair in pairs) for i in CELLS):
        return 0
    count = 0
    for sign in (-1, 1):
        if all(coeffs[b] == times(coeffs[a], UNITS[(sign * phase) % 3])
               for (a, b), phase in zip(pairs, (z, z2))):
            count += 1 if coeffs[c] != ZERO else 3
    return count


def atom_columns():
    def patterns(n):
        return sorted({min(z, tuple(-s % 3 for s in z)) for z in product(range(3), repeat=n)})

    for c in CELLS:
        for z, z2 in patterns(2):
            yield "single", (c,), tuple((*pair, phase) for pair, phase in zip(THROUGH[c], (z, z2)))
    for line in LINES:
        for phases in patterns(3):
            edges = [next(pair for pair in THROUGH[c] if not set(pair).intersection(line)) for c in line]
            yield "transversal", line, tuple((*pair, z) for pair, z in zip(edges, phases))
    for c in CELLS:
        r, s = [i for i in CELLS if i != c and i // 3 == c // 3]
        t, u = [i for i in CELLS if i != c and i % 3 == c % 3]
        poles = tuple(i for i in CELLS if i not in (r, s, t, u))
        for z in patterns(4):
            yield "corner", poles, ((r, t, z[0]), (r, u, z[1]), (t, s, z[2]), (u, s, z[3]))
    yield "all", tuple(CELLS), ()


def in_module(coeffs, kind, poles, edges, sign):
    support = {a for a, _ in coeffs}
    if support - set(poles) - {i for a, b, _ in edges for i in (a, b)}:
        return False
    c = dict(coeffs)
    if kind != "corner":
        return all(c.get(b, ZERO) == times(c.get(a, ZERO), UNITS[sign * z % 3])
                   for a, b, z in edges)
    (r, t, _), (_, u, _), (_, s, _), _ = edges
    z1, z2, z3, z4 = [sign * z % 3 for _, _, z in edges]
    parts = (times(c.get(r, ZERO), UNITS[(z1 + z3) % 3]),
             times(c.get(t, ZERO), UNITS[z3 + 3]),
             times(c.get(u, ZERO), UNITS[z4 + 3]), c.get(s, ZERO))
    a, b = [sum(x) for x in zip(*parts)]
    return (a, b) == ZERO if (z1 + z3 - z2 - z4) % 3 == 0 else (a + b) % 3 == 0


def never_zero(form):
    pairs = {pair for line in LINES for pair in combinations(line, 2)}
    for component in zip(*(a for _, a in form)):
        coeffs = [(i, u) for (i, _), u in zip(form, component) if u]
        if len(coeffs) == 1:
            return True
        if len(coeffs) == 2:
            (i, u), (j, v) = coeffs
            if ((i, j) in pairs and u == v) or ((i, j) not in pairs and u == -v):
                return True
    return False


def verify_structured():
    atoms = list(atom_columns())
    assert Counter(kind for kind, _, _ in atoms) == {"single": 45, "transversal": 84, "corner": 369, "all": 1}
    forms = test_vectors()
    for name, rows in (("T-row", [(1, 0), (1, 1), (1, -1)]), ("all equal", [(1, 0)] * 3)):
        vectors = [rows[c // 3] for c in CELLS]
        zero = [(f, never_zero(f)) for f in forms if height(f, vectors) == 0]
        survivors = []
        for kind, poles, edges in atoms:
            for f, required in zero:
                one_pole = sum(i in poles for i, _ in f) == 1 and kind != "all"
                if (required or one_pole) and any(in_module(f, kind, poles, edges, s) for s in (-1, 1)):
                    break
            else:
                survivors.append((kind, poles, edges))
        if name == "all equal":
            assert not survivors
        else:
            assert len(survivors) == 21
            for c in range(3):
                row_poles = [(kind, edges) for kind, poles, edges in survivors if c in poles]
                assert len(row_poles) == 1 and row_poles[0][0] == "single"
                assert all(z != 0 and dot(vectors[a], vectors[b]) == 0 for a, b, z in row_poles[0][1])
        print(f"{name}: exact finite-model exclusion with the 499 columns")


def witness(label, vectors, common, entries, line_only=False, allow_escape=False):
    # All masses are stored times 3, in the unnormalised scale of the integer vectors.
    # Each entry fixes m00 and m11. The Gram equations solve for m01, m10 and m12.
    masses = []
    for c in CELLS:
        h = dot(vectors[c], vectors[c]) - common
        t0, t1 = [h + 2 * dot(vectors[a], vectors[b]) for a, b in THROUGH[c]]
        m00, m11 = (3 * value for value in entries[c])
        m01, m10 = t0 - m00, t1 - m00
        m12 = 3 * h - m00 - m01 - m10 - m11
        weights = (m00, m01, m10, m11, m12)
        assert min(weights) >= 0, (c, weights)
        assert sum(weights) + 3 * common == 3 * dot(vectors[c], vectors[c])
        for phase, (a, b) in enumerate(THROUGH[c]):
            paired = sum(m * (2 if z[phase] == 0 else -1)
                         for m, z in zip(weights, ((0, 0), (0, 1), (1, 0), (1, 1), (1, 2))))
            assert paired == 6 * dot(vectors[a], vectors[b])
        masses.extend((c, z, z2, m) for (z, z2), m in
                      zip(((0, 0), (0, 1), (1, 0), (1, 1), (1, 2)), weights))
    forms = test_vectors()
    assert len(forms) == 10035
    if line_only:
        forms = [form for form in forms if any(all(c in line for c, _ in form) for line in LINES)]
        assert len(forms) == 1629
    minimum = None
    escapes = 0
    for form in forms:
        q = height(form, vectors)
        coeffs = dict(form)
        coeffs = [coeffs.get(i, ZERO) for i in CELLS]
        contributions = [(m * depth_twice(coeffs, c, z, z2), coeffs[c] != ZERO)
                         for c, z, z2, m in masses if m]
        need = 6 * common + sum(value for value, _ in contributions)
        if allow_escape and q == 0 and need > 0 and not never_zero(form):
            assert not any(value > 0 and hard for value, hard in contributions)
            escapes += 1
            continue
        assert 6 * q >= need, (label, form, 6 * q - need)
        slack = 6 * q - need
        minimum = slack if minimum is None else min(minimum, slack)
    if len(vectors[0]) == 3:
        def det(a, b, c):
            return sum(a[i] * (b[(i+1) % 3] * c[(i+2) % 3] - b[(i+2) % 3] * c[(i+1) % 3])
                       for i in range(3))

        image_index = gcd(*(det(*rows) for rows in combinations(vectors, 3)))
        assert 0 < image_index**2 < common  # image contains image_index times each coordinate vector
        print(f"rank 3 witness fails the unrestricted all-places floor (image index {image_index})")
    if len(vectors[0]) == 2:
        assert any(a * d != b * c for (a, b), (c, d) in combinations(vectors, 2))
    if line_only:
        # A specific floor absent from the line-only list excludes this same witness.
        bad = None
        for form in test_vectors():
            coeffs = dict(form)
            coeffs = [coeffs.get(i, ZERO) for i in CELLS]
            q = height(form, vectors)
            need = 6 * common + sum(m * depth_twice(coeffs, c, z, z2) for c, z, z2, m in masses)
            if q > 0 and 6 * q < need:
                bad = form
                break
        assert bad is not None
        print("line-only witness fails the full floor for", bad)
    print(f"{label}: {len(forms)} exact floors, minimum 6-times unscaled slack {minimum}, escapes {escapes}")


def verify_residue_units():
    # Formal coefficients of A, B, A', B', independently of any geometry.
    def scale(u, row):
        return tuple(times(u, x) for x in row)

    z1, z2 = UNITS[1:3]
    assert scale(z2, (ZERO, ZERO, UNITS[0], z2)) == (ZERO, ZERO, z2, z1)
    assert scale((-z1[0], -z1[1]), (ZERO, ZERO, UNITS[0], z2)) == (ZERO, ZERO, (0, -1), (-1, 0))
    orders = set()
    for i, j in product(range(72), repeat=2):
        if (i - j) % 3 == 1 or (i % 3, j % 3) == (1, 2):
            orders.add(72 // gcd(72, i, j))
    assert orders == {9, 18, 36, 72}
    print("Eisenstein opposite-phase units and four possible residue orders verified")


if __name__ == "__main__":
    verify_sublevels()
    verify_residue_units()
    verify_structured()
    witness("rank 2, all solver floors", [(3, 0)] * 6 + [(3, 3)] * 3,
            0, [(9, 0)] * 6 + [(6, 0)] * 3, allow_escape=True)
    # Nearby rational inputs reconstructed from the printed candidate directions.
    # Feasibility is exact and uses no escape or least-squares tolerance.
    witness("rank 3", [(-67690, 105285, 50593), (11697, -74101, -26398), (78500, -22900, -7600),
                       (35400, -5100, -53700), (88313, 41106, 48007), (52597, 68399, 55302),
                       (-35800, -29500, 112900), (16700, 100800, -21500), (-77314, 2500, -21202)],
            239021676, [(560000000, 3750000000), (460000000, 780000000), (140000000, 320000000),
                        (370000000, 1600000000), (1350000000, 2090000000), (1510000000, 110000000),
                        (140000000, 2270000000), (3720000000, 320000000), (2210000000, 2100000000)])
    witness("rank 2, line only", [(35317, -95041), (52800, -71800), (47900, -87200),
                                  (110800, 29500), (125263, 15695), (114382, 21197),
                                  (6400, -101400), (13900, -55313), (-1300, -75222)],
            299344472, [(840000000, 1840000000), (190000000, 2710000000), (1470000000, 1460000000),
                        (5830000000, 1730000000), (5700000000, 70000000), (5880000000, 420000000),
                        (5740000000, 170000000), (2260000000, 40000000), (3020000000, 300000000)],
            line_only=True)
