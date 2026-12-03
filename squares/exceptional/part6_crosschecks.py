#!/usr/bin/env python3
"""Independent replays for the enumerations in Part 6.

The certificate logs and the plane-factor generator supply input data.
No enumeration, screen, restriction or rank routines are imported from Part 6.
"""

import argparse
import csv
import gzip
import json
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb, gcd, prod
from pathlib import Path
from subprocess import run

import sympy as sp

HERE = Path(__file__).resolve().parent
R, T, Z = sp.symbols("r t z")
CELLS = tuple((1, i, j) for i, j in product(range(-1, 2), repeat=2))
BRANCH = CELLS + ((0, 1, 0), (0, 0, 1))
AXES = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def records(name):
    for line in (HERE / name).read_text().splitlines():
        if line.startswith("{"):
            yield json.loads(line)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def projective(point, sign=1):
    g = gcd(*point)
    return tuple(sign * x // (g if next(x for x in point if x) > 0 else -g)
                 for x in point)


def crossings(lines, sign=1):
    distinct = {projective(cross(a, b), sign) for a, b in combinations(lines, 2)}
    return {p: tuple(i for i, line in enumerate(lines) if not dot(p, line))
            for p in sorted(distinct)}


def symmetries(rows):
    for swap, a, b in product((False, True), (1, -1), (1, -1)):
        def image(v):
            r, t, z = v
            return r, a*(z if swap else t), b*(t if swap else z)
        yield image, tuple(rows.index(image(row)) for row in rows)


def mask_supports():
    points = crossings(CELLS)
    indexed = {s: p for p, ids in points.items()
               for k in range(2, len(ids)+1) for s in combinations(ids, k)}
    supports = tuple(indexed) + tuple((i,) for i in range(9))
    actions = [p for _, p in symmetries(CELLS)]
    all_counts = {}
    for degree, limit in ((3, 4), (4, 4), (5, 4)):
        raw, counts, low = Counter(), Counter(), Counter()
        unseen = set()
        for b in range(limit+1):
            for packet in combinations_with_replacement(supports, b):
                odd = Counter(i for support in packet for i in support)
                if any(odd[i] % 2 != degree % 2 for i in range(9)):
                    continue
                raw[b] += 1
                load = odd.copy()
                local = Counter(indexed[s] for s in packet if s in indexed)
                for support in packet:
                    if support in indexed:
                        for i in set(points[indexed[support]]) - set(support):
                            load[i] += 2
                if max(load.values(), default=0) > degree:
                    continue
                if sum(n*(n-1)//2 for n in local.values()) > (degree-1)*(degree-2)//2:
                    continue
                unseen.add(tuple(sorted(packet)))
        assert sum(raw.values()) == next(
            x["counts"]["parity"] for x in records("root_branch_masks.out") if x["degree"] == degree)
        assert len(unseen) == next(
            x["counts"]["degree_and_delta"] for x in records("root_branch_masks.out") if x["degree"] == degree)
        while unseen:
            packet = next(iter(unseen))
            unseen.difference_update(tuple(sorted(tuple(sorted(p[i] for i in s))
                                                  for s in packet)) for p in actions)
            counts[len(packet)] += 1
            buckets = {}
            for k, s in enumerate(packet):
                key = indexed.get(s, k)
                buckets[key] = buckets.get(key, set()).symmetric_difference(s)
            if len(set().union(*buckets.values())) <= 1:
                low[len(packet)] += 1
        entry = next(x for x in records("root_branch_masks.out") if x["degree"] == degree)
        for field, check in (("orbits_by_branch_places", counts),
                             ("at_most_one_nonsquare_orbits", low)):
            assert dict(check) == {int(k): v for k, v in entry[field].items() if int(k) <= limit}
        all_counts[degree] = dict(sorted(counts.items()))
    assert all_counts[5][3] == 1
    print("Branch-support orbit replay in degrees 3, 4 and 5:", all_counts)


def cubic_systems():
    points = crossings(CELLS)
    choices = [(p, tuple(enumerate([1]*len(ids))), ids) for p, ids in points.items()]
    choices += [(p, tuple((k, 2 if k == j else 1) for k in range(3)), ids)
                for p, ids in points.items() if len(ids) == 3 for j in range(3)]
    valid = set()
    for b in (3, 4):
        for packet in combinations_with_replacement(choices, b):
            visits = Counter(p for p, _, _ in packet)
            if list(visits.values()).count(2) > 1 or max(visits.values()) > 2:
                continue
            load = Counter()
            contact = []
            for p, data, ids in packet:
                local = tuple((ids[k], order) for k, order in data)
                load.update(dict(local))
                contact.append((p, local))
            if max(load.values()) <= 3 and sum(n % 2 for n in load.values()) >= 5+b:
                valid.add(tuple(sorted(contact)))
    assert len(valid) == 128
    representatives = []
    while valid:
        rep = next(iter(valid))
        representatives.append(rep)
        valid.difference_update(tuple(sorted(
            (projective(trans(p)), tuple(sorted((perm[i], v) for i, v in data)))
            for p, data in rep)) for trans, perm in symmetries(CELLS))
    assert len(representatives) == 27
    print("Cubic contact replay: 128 assignments, 27 orbits")


def gf2_rank(rows):
    pivots = {}
    for row in rows:
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
    return len(pivots)


def sign_orbits(keep):
    # Work on incidence-edge labels, modulo independent gauges at both
    # crossings and lines. No spanning tree is fixed.
    lines = tuple(CELLS[i] for i in keep)
    pts = crossings(lines)
    points = tuple(pts)
    edges = [(p, line) for p, ls in pts.items() for line in ls]
    index = {edge: j for j, edge in enumerate(edges)}
    ngauge = len(keep)+len(points)
    fixed = []
    for trans, perm in symmetries(CELLS):
        if {perm[i] for i in keep} != set(keep):
            continue
        equations = []
        for j, (p, l) in enumerate(edges):
            image = projective(trans(p)), keep.index(perm[keep[l]])
            equations.append((1 << j) ^ (1 << index[image])
                             ^ (1 << (len(edges)+l))
                             ^ (1 << (len(edges)+len(keep)+points.index(p))))
        # Each fixed class accounts for 2^ngauge pairs (labels, gauge).
        fixed.append(1 << (len(edges)-gf2_rank(equations)))
    return sum(fixed)//len(fixed)


def restriction_points(line):
    if line[0]:
        return [(-(line[1]+line[2]*u)//line[0], 1, u) for u in range(5)]
    if line[1]:
        return [(1, 0, u) for u in range(5)]
    return [(1, u, 0) for u in range(5)]


def evaluations(point, d):
    return [point[0]**a * point[1]**b * point[2]**(d-a-b)
            for a in range(d, -1, -1) for b in range(d-a, -1, -1)]


def check_pure_gluing():
    cases = [(None, 131976), (0, 33024), (1, 16512), (4, 16904)]
    for omit, count in cases:
        keep = list(set(range(9)) - {omit})
        assert sign_orbits(keep) == count
        name = "quartic_linear_gluing.out" if omit is None else f"quartic_omit_{omit}.out"
        templates = [line for line in records(name) if len(line.get("basis", [])) == 1]
        A, y = [], []
        for i in keep:
            a, b, c = templates[0]["basis"][0][3*i:3*i+3]
            for p in restriction_points(CELLS[i]):
                A.append(evaluations(p, 4))
                y.append((a+b*p[2]+c*p[2]**2)**2)
        coefficients, parameters = sp.Matrix(A).gauss_jordan_solve(sp.Matrix(y))
        assert not len(parameters) and any(coefficients)
    print("Pure/eight-line replays: four incidence-gauge Burnside counts, four interpolated quartics")


def ordinary_nodes(F):
    answer = []
    for p, lines in crossings(CELLS).items():
        sub = dict(zip((R, T, Z), p))
        if any(sp.diff(F, x).subs(sub) for x in sub):
            continue
        pivot = next(i for i, v in enumerate(p) if v)
        u, v = [x for i, x in enumerate(sub) if i != pivot]
        determinant = (sp.diff(F, u, 2)*sp.diff(F, v, 2)-sp.diff(F, u, v)**2).subs(sub)
        assert determinant and len(lines) >= 2
        answer.append(p)
    return answer


def check_quartic_geometry():
    pure = list(records("quartic_root_checks.out"))
    for entry in pure:
        F = sp.sympify(entry["equation"])
        for _, i, j in CELLS:
            poly = sp.Poly(F.subs(R, -i*T-j*Z), T, Z)
            assert poly and all(e % 2 == 0 for _, e in sp.factor_list(poly)[1])
    for omit in (0, 4):
        entry, = [e for e in records(f"quartic_omit_checks_{omit}.out") if e.get("base_genus") == 0]
        F = sp.sympify(entry["equation"])
        assert len(ordinary_nodes(F)) == 3
        odd = {n for n, (_, i, j) in enumerate(CELLS)
               if any(e % 2 for _, e in sp.factor_list(F.subs(R, -i*T-j*Z))[1])}
        assert len(odd) == 1 and odd <= {perm[omit] for _, perm in symmetries(CELLS)}
    print("Quartic geometry replay: five all-square restrictions lists and six ordinary arrangement nodes")


def mixed_masks():
    # Use local subset choices followed by line parity, without an F2 nullspace.
    chars = tuple((1 << (i+1)) | (1 << (j+4)) for _, i, j in CELLS) + (7, 56)
    entries = list(records("quartic_mixed_masks.out"))
    count = 0
    for degree, docs in ((4, entries), (5, list(records("quintic_mixed_masks.out")))):
        for entry in docs:
            blocks = entry["blocks"]
            def constant(mask):
                return all(len({mask >> j & 1 for j in block}) == 1 for block in blocks)
            bad = {i for i, x in enumerate(chars) if not constant(x)}
            pts = crossings(BRANCH)
            options = []
            for p, incident in pts.items():
                bad_here = sorted(bad.intersection(incident))
                local = []
                for bits in product((0, 1), repeat=len(bad_here)):
                    odd = {i for i, bit in zip(bad_here, bits) if bit}
                    mask = 0
                    for i in odd:
                        mask ^= chars[i]
                    if odd and constant(mask):
                        local.append(odd)
                if local:
                    options.append((p, bad_here, [set(), *local]))
            computed = set()
            for chosen in product(*(a[2] for a in options)):
                odd = Counter(i for s in chosen for i in s)
                if any(odd[i] % 2 != degree % 2 for i in bad):
                    continue
                load = Counter()
                for (_, incident, _), s in zip(options, chosen):
                    if s:
                        load.update({i: 1 if i in s else 2 for i in incident})
                if max(load.values(), default=0) > degree:
                    continue
                if degree == 5 and sum(bool(s) and len(incident)-len(s) >= 2
                                       for (_, incident, _), s in zip(options, chosen)) > 6:
                    continue
                computed.add(frozenset((projective(BRANCH[i]), p)
                                       for (p, _, _), s in zip(options, chosen) for i in s))
            expected = {frozenset((projective(line), projective(p))
                                  for line, ps in row["odd"] for p in ps)
                        for row in entry["patterns"]}
            assert computed == expected, (degree, blocks, len(computed), len(expected))
            count += len(computed)
    print("Mixed parity replay: all 18 block/degree systems,", count, "admissible patterns")


def projected(line, p):
    i = next(i for i, n in enumerate(line) if n)
    return tuple(x for j, x in enumerate(p) if j != i)


def contact_multiplier(line, point, forced):
    x, y = projected(line, point)
    return prod((a*y-b*x)**order
                for q, order in forced for a, b in [projected(line, q)])


def mixed_value_replay():
    from flint import nmod_mat

    targets = {3971449958173952: (0, 32, 96), 4428832903200768: (3, 5, 7)}
    patterns = {row["mask"]: row for entry in records("quartic_mixed_masks.out")
                for row in entry["patterns"] if row["mask"] in targets}
    screens = {row["mask"]: row for row in records("quartic_mixed_screen.out")
               if row.get("mask") in targets}
    jets = {row["mask"]: dict(row["jet_survivors"]) for row in records("quartic_mixed_jet.out")
            if row.get("mask") in targets}
    outcomes = Counter()
    for mask, sign_masks in targets.items():
        pattern = patterns[mask]
        p = screens[mask]["prime"]
        lines = [tuple(l) for l, _ in pattern["loads"]]
        odd = {tuple(l): set(map(tuple, ps)) for l, ps in pattern["odd"]}
        forbidden = set().union(*odd.values())
        forced = [[(q, 1 if q in odd.get(l, ()) else 2) for q in sorted(forbidden)
                   if not dot(l, q)] for l in lines]
        widths = [3-sum(k for _, k in qs)//2 for qs in forced]
        offsets = [sum(widths[:i]) for i in range(len(widths))]
        dim = sum(widths)
        points = {k: v for k, v in crossings(lines, -1).items() if k not in forbidden}
        roots = {v*v % p: v for v in range(p//2, 0, -1)}
        for mask_sign in sign_masks:
            # One auxiliary value per crossing, constrained independently by
            # each incident line. The tree convention only decodes the labels.
            groups = [{i} for i in range(len(lines))]
            equations, pos = [], 0
            for j, (point, incident) in enumerate(points.items()):
                first = incident[0]
                for i in incident:
                    sign = 1
                    if i != first:
                        if groups[i] == groups[first]:
                            sign = (-1)**(mask_sign >> pos & 1)
                            pos += 1
                        else:
                            merged = groups[i] | groups[first]
                            for k in merged:
                                groups[k] = merged
                    alpha = roots[contact_multiplier(lines[i], point, forced[i]) % p]
                    x, y = projected(lines[i], point)
                    row = [0]*(dim + len(points))
                    for k in range(widths[i]):
                        row[offsets[i]+k] = sign*alpha*x**(widths[i]-1-k)*y**k
                    row[dim+j] = -1
                    equations.append(row)
            ker, nullity = nmod_mat(equations, p).nullspace()
            assert nullity == dict(screens[mask]["surviving_signs"]).get(mask_sign, 0)
            if nullity == 0:
                outcomes["value rejection"] += 1
            if nullity != 1:
                continue
            A, rhs = [], []
            for i, line in enumerate(lines):
                for point in restriction_points(line):
                    x, y = projected(line, point)
                    v = sum(int(ker[offsets[i]+k, 0])*x**(widths[i]-1-k)*y**k
                            for k in range(widths[i]))
                    A.append(evaluations(point, 4))
                    rhs.append(contact_multiplier(line, point, forced[i])*v*v)
            compatible = nmod_mat(A, p).rank() == nmod_mat(
                [a+[b] for a, b in zip(A, rhs)], p).rank()
            assert compatible == (mask_sign in jets[mask]), (mask, mask_sign, compatible)
            outcomes["compatibility survivor" if compatible else "compatibility rejection"] += 1
    assert len(outcomes) == 3, outcomes
    print("Mixed value and one-dimensional compatibility replay:", dict(outcomes))


def implicit_rank(F, marks):
    from flint import nmod_poly

    n = len(marks)
    prime = 1009
    polynomial = sp.Poly(F.subs(Z, 1), R, T)
    terms = [(a, b, int(c) % prime) for (a, b), c in polynomial.terms()]
    for t0, r0 in product(range(1, 21), range(prime)):
        value = sum(c*pow(r0, a, prime)*pow(t0, b, prime) for a, b, c in terms) % prime
        if value or any((r0+i*t0+j) % prime == 0 for _, i, j in CELLS):
            continue
        grad = sum(c*a*pow(r0, a-1, prime)*pow(t0, b, prime)
                   for a, b, c in terms if a) % prime
        if not grad:
            continue
        x = nmod_poly([0, 1], prime)
        t = t0+x
        r = nmod_poly([r0], prime)
        cut = lambda f: f.truncate(n)
        for k in range(1, n+1):
            value = sum(c*(r**a*t**b) for a, b, c in terms)
            r -= int(value[k])*pow(grad, -1, prime)*x**k
        matrix = []
        for mark in marks:
            step = mark % 3 - 1
            if mark < 3:
                rad = prod(r+step*t+j for j in range(-1, 2))
                numerator = r.derivative()+step
            else:
                rad = t*prod(r+j*t+step for j in range(-1, 2))
                numerator = t*r.derivative()-r-step
            # Scale the square root to have constant term 1, which only
            # rescales a column by a nonzero constant on a sign lift.
            rad = cut(rad*pow(int(rad[0]), -1, prime))
            inv = nmod_poly([1], prime)
            for k in range(1, n):
                inv -= int(cut(rad*inv*inv)[k])*pow(2, -1, prime)*x**k
            coeff = cut(numerator*inv)
            matrix.append([int(coeff[j]) for j in range(n)])
        if int(sp.Matrix(matrix).det()) % prime:
            return t0, r0
    raise AssertionError(f"No implicit rank witness for {F}")


def check_mixed_geometry():
    counts = Counter()
    for row in records("quartic_mixed_wronskian.out"):
        if "equation" in row:
            implicit_rank(sp.sympify(row["equation"]), row["rank_witness"])
            counts["isolated"] += 1
        if "finite_family" in row:
            F = sp.sympify(row["finite_family"])
            p = sp.Symbol("p")
            if counts["infinity"] == 0:
                implicit_rank(sp.sympify(row["infinity_equation"]), row["infinity_witness"])
                counts["infinity"] += 1
            for case in row["refined"]:
                roots = sp.solve(sp.sympify(case["parameter"]), p)
                for root in roots:
                    special = sp.Poly(F.subs(p, root), R, T, Z).monic()
                    factors = sp.Poly(prod(sp.sympify(f)**e for f, e in case["factors"]), R, T, Z)
                    assert factors.monic() == special
                    counts["factor products"] += 1
    for row in records("quartic_root_checks.out"):
        if row["five_mark_witness"] is not None:
            implicit_rank(sp.sympify(row["equation"]), row["five_mark_witness"])
            counts["pure rank"] += 1
    print("Implicit-fibre ranks and direct specialization products:", dict(counts))


def singular(binary, variables, equations, tail="", libraries=""):
    def polynomial(e):
        e = sp.Poly(e, *variables, domain=sp.QQ).clear_denoms()[1]
        return str(e.as_expr()).replace("**", "^")
    code = [libraries, f"ring S=0,({','.join(map(str, variables))}),dp;", "printlevel=-1;",
            "ideal I="+",".join(map(polynomial, equations))+";", tail,
            'print("DIM="+string(dim(std(I))));', "quit;"]
    output = run([binary, "-q", "--no-rc"], input="\n".join(code), capture_output=True,
                 text=True, timeout=30, check=True)
    assert not output.stderr and "error occurred" not in output.stdout, output
    return next(int(line[4:]) for line in output.stdout.splitlines() if line.startswith("DIM="))


def check_cubic_elimination(binary):
    entry = next(records("root_cubic_contacts.out"))
    assert not entry["singular"]
    u, v = sp.symbols("u v")
    A = []
    residual = []
    for p, hits in entry["contacts"]:
        for i, order in hits:
            line = CELLS[i]
            q = next(q for e in AXES if any(q := cross(line, e)) and any(cross(q, p)))
            coeff = sp.Matrix([evaluations(tuple(x*s+y for x, y in zip(q, p)), 3)
                               for s in range(4)])
            interpolator = sp.Matrix([[s**k for k in range(4)] for s in range(4)]).inv()
            restricted = interpolator*coeff
            A.extend(restricted.tolist()[:order])
            if order == 1:
                residual.append((i, restricted))
    kernel = sp.Matrix(A).nullspace()
    assert len(kernel) == len(entry["basis"])
    w = sp.symbols(f"w0:{len(kernel)}")
    a = sp.Matrix.hstack(*kernel)*sp.Matrix(w)
    disc = []
    for i, matrix in residual:
        if sum(order for _, hits in entry["contacts"] for j, order in hits if j == i) == 1:
            _, b, c, d = matrix*a
            disc.append(c*c-4*b*d)
    tail = []
    for l in BRANCH:
        vals = [dot(evaluations(p, 3), a) for p in restriction_points(l)[:4]]
        assert any(vals)
        tail.append("I=sat(I,ideal("+",".join(str(x) for x in vals)+"))[1];")
    assert singular(binary, w, disc, "\n".join(tail), 'LIB "elim.lib";') == -1
    print("Cubic system 0 replay: restrictions by interpolation, empty exact ideal")


def check_three_branch():
    # Orbit (1, 2, 3): the cells 0 and 1 carry the pair at infinity
    # and their respective singleton at zero and one. Exhaust a small field.
    prime = 5
    modulus = range(prime)

    def square(root):
        return [sum(root[i]*root[k-i] for i in range(3) if 0 <= k-i < 3)
                for k in range(5)]

    squares = {tuple(c*v % prime for v in square(root))
               for root in product(modulus, repeat=3) for c in range(1, prime)}
    matrix = sp.Matrix([CELLS[i] for i in (0, 1, 3)]).inv_mod(prime)
    other = [tuple(map(int, sp.Matrix([C])*matrix)) for i, C in enumerate(CELLS)
             if i not in (0, 1, 3)]
    passed = 0
    nonzero = [q for q in product(modulus, repeat=2) if any(q)]
    for (a, b), (c, d), (e, f) in product(nonzero, nonzero, product(modulus, repeat=2)):
        A = (0, a*a, 2*a*b, b*b, 0)
        B = (0, c*c, 2*c*d-c*c, d*d-2*c*d, -d*d)
        C = square((1, e, f))
        if all((q := tuple((x*k+y*l+z*m) % prime for k, l, m in zip(A, B, C)))
               in squares and any(q) for x, y, z in other):
            passed += 1
    assert passed == 0
    print("Quartic three-branch orbit 0 replay: 14,400 direct binary-square assignments over F5")


def check_zero_mixed():
    parameter = sp.Symbol("p")
    candidates = {}
    for filename in ("quartic_linear_verify.out",
                     *(f"quartic_reconstruct_{i}.out" for i in (0, 1, 4))):
        for row in records(filename):
            if "family" not in row:
                F = sp.sympify(row["equation"])
                assert not all(F.subs(q, 0) and all(e % 2 == 0 for _, e in
                               sp.factor_list(F.subs(q, 0))[1]) for q in (T, Z))
                continue
            F = sp.sympify(row["family"])
            discr = [sp.discriminant(F.subs({q: 0, v: 1}), R)
                     for q, v in ((T, Z), (Z, T))]
            common = sp.Poly(sp.gcd(*discr), parameter)
            keep = set()
            for v in sp.solve(common.as_expr(), parameter):
                f = F.subs(parameter, v)
                if all(f.subs(q, 0) and all(e % 2 == 0 for _, e in
                       sp.factor_list(f.subs(q, 0), extension=True)[1]) for q in (T, Z)):
                    keep.add(v)
                    assert sum(e for _, e in sp.factor_list(f)[1]) >= 2
            candidates[row["mask"]] = keep
    expected = {row["family_mask"]: {v for s in row["possible_parameters"]
                                     for v in sp.solve(sp.sympify(s), parameter)}
                for row in records("quartic_zero_mixed.out") if "family_mask" in row}
    assert candidates == expected
    print("Zero mixed replay: isolated step restrictions and the two family discriminants")


def check_double_tangent(F, word):
    # Direct substitution [r:t:z]=[-1:1+xy:x]. The tangent u=0
    # at [-1:1:0] becomes y=0 after blowing up.
    degree = F.total_degree()
    low = Counter()
    for (i, j), c in F.terms():
        for k in range(min(j, 32-i)+1):
            low[i+k, k] += int(c)*(-1)**(degree-i-j)*comb(j, k)
    assert all(not c or i >= 30 and i-30+k >= 2 for (i, k), c in low.items())
    x, y = sp.symbols("x y")
    q = sp.Poly(sum(c*x**(i-30)*y**k for (i, k), c in low.items()
                    if i >= 30 and i-30+k == 2), x, y)
    assert q.total_degree() == 2 and q.eval({x: 0, y: 1}) != 0
    d = sp.discriminant(q.as_expr().subs(x, 1), y)
    assert d != 0
    name = "profile_contact_"+"".join(map(str, word))+".out"
    row = next(r for r in records(name) if r.get("point") == [-1, 1, 0])
    _, multiplicity, recorded = row["linear_repeated_tangent_blowups"][0]
    assert multiplicity == 2
    assert q.monic() == sp.Poly(sp.sympify(recorded).subs(
        {sp.Symbol("u"): y, sp.Symbol("v"): x}), x, y).monic()


def check_profiles(binary):
    import sys

    # Only the input plane equations are shared with the production checks.
    sys.path.insert(0, str(HERE.parent/"effective"))
    from curves import boundary_factor, components

    with gzip.open(HERE.parent/"effective"/"single-axis-74.csv.gz", "rt") as source:
        small = {tuple(int(row[k]) for k in ("left", "middle", "right"))
                 for row in csv.DictReader(source)
                 if not row["first_prime"] and max(int(row[k]) for k in ("left", "middle", "right")) <= 4}
    assert small == {(1, 3, 2), (1, 3, 4), (3, 1, 4)}
    for entry in records("profile4_rank.out"):
        word = tuple(entry["profile"])
        F, = [f for f, _ in components(word) if not boundary_factor(f)]
        masks = []
        for p, pt, qt, expected in entry["witness"]:
            def characters(q):
                v, w = q
                assert sum(int(k)*pow(v, i, p)*pow(w, j, p)
                           for (i, j), k in F.terms()) % p == 0
                dx = sum(int(k)*i*pow(v, i-1, p)*pow(w, j, p)
                         for (i, j), k in F.terms() if i)
                dy = sum(int(k)*j*pow(v, i, p)*pow(w, j-1, p)
                         for (i, j), k in F.terms() if j)
                assert dx % p or dy % p
                values = [1+i*w+j*v for _, i, j in CELLS if i or j]
                values.append(v*((1-w)**3-(1-w)*v*v))
                assert all(x % p for x in values)
                return sum((1 << j) for j, x in enumerate(values) if pow(x, (p-1)//2, p) != 1)
            assert characters(pt)^characters(qt) == expected
            masks.append(expected)
        assert gf2_rank(masks) == 5 and gf2_rank(x & 255 for x in masks) == 4
        check_double_tangent(F, word)
        m, t, h = sp.symbols("m t h")
        g = lambda x: x**3-x
        a, b, c = word
        homogenized = sum(int(q)*m**(F.total_degree()-i-j)*t**j for (i, j), q in F.terms())
        assert singular(binary, (h, m, t), [homogenized, h*t*g(m)-1,
                        b*b*g(m-t)-4*a*a*g(m), b*b*g(m+t)-4*c*c*g(m)]) == -1
    print("Profiles replay: three CSV survivors, ten Legendre differences, two direct gradient ideals and two double tangents")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--singular", default="Singular")
    args = parser.parse_args()
    mask_supports()
    cubic_systems()
    check_pure_gluing()
    check_quartic_geometry()
    mixed_masks()
    mixed_value_replay()
    check_mixed_geometry()
    check_cubic_elimination(args.singular)
    check_three_branch()
    check_zero_mixed()
    check_profiles(args.singular)
