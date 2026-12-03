"""Direct checks of torsion menus and split reference branches at norm one."""

from itertools import product
from pathlib import Path
import sys

import numpy as np
from sympy import isprime


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "reviews" / "exceptional"))
from part5_e6_reference_check import eis_mult, int_mult, rot_eis, search, setup
from part5_pivot_box_check import direct_boxes


def shift_orbits(S):
    remaining = set(S["e6"])
    orbits = []
    while remaining:
        seed = min(remaining)
        orbit = {seed}
        for _ in range(3):
            orbit.update((int(S["rot"][seed]), int(S["neg"][seed])))
            seed = int(S["rot"][seed])
            orbit.add(int(S["neg"][seed]))
        remaining -= orbit
        orbits.append(orbit)
    return orbits


def shift_labels(S):
    p, ind, add, rot = (S[key] for key in ("p", "index", "add", "rot"))
    T = ind[(0, 4)]
    two = S["e2"][1]
    S3 = ind[(-4 % p, 4 * (1 + 2 * S["w"]) % p)]
    return [int(add[add[t, j], k]) for k, t, j in product(
        (0, S3, add[S3, S3]),
        (0, T, add[T, T]),
        (0, two, rot[two], rot[rot[two]]),
    )]


def nonunit_offset_orbits(S, group, pivot):
    add, rot, neg = (S[key] for key in ("add", "rot", "neg"))
    generators = (group[1], group[2], group[4])
    multiplications = {n: int_mult(S, n) for row in pivot for n in row}
    moves = [tuple(int(multiplications[n][point]) for n in column)
             for column, point in product(zip(*pivot), generators)]
    remaining = set(product(group, repeat=3))
    labels = {point: i for i, point in enumerate(group)}
    representatives = set()
    while remaining:
        seed = remaining.pop()
        orbit, todo = {seed}, [seed]
        while todo:
            x, y, t = todo.pop()
            neighbours = [tuple(int(rot[i]) for i in (x, y, t)),
                          tuple(int(neg[i]) for i in (x, y, t))]
            neighbours.extend((int(add[x, a]), int(add[y, b]), t) for a, b in moves)
            for other in neighbours:
                if other not in orbit:
                    orbit.add(other)
                    todo.append(other)
        remaining -= orbit
        representatives.add(min(tuple(labels[i] for i in point) for point in orbit))
    return representatives


def check_offset_quotients(S, group):
    # Import the production outputs only for comparison with the direct orbits.
    from nonunit_certificate import offset_targets, pivot_orbits

    totals = []
    for kind in ("rainbow", "same", "repeat2+", "repeat2-"):
        count = 0
        for pivot in pivot_orbits(kind):
            direct = nonunit_offset_orbits(S, group, pivot)
            assert direct == set(offset_targets(pivot, "mixed", True)), (kind, pivot)
            count += sum((2 if target[2] == 0 else 3) if kind == "same" else 1
                         for target in direct)
        totals.append(count)
    assert totals == [198, 564, 56, 56]
    print("Nonunit offset orbits agree for all pivots:", totals)


def ordinate_intercept(S, first, second):
    p = S["p"]
    x, y = S["pts"][first]
    if first == second:
        return (y - 3 * x**3 * pow(2 * y, -1, p)) % p if y else None
    u, v = S["pts"][second]
    return (u * y - x * v) * pow(u - x, -1, p) % p if u != x else None


def chord_parameter(S, first, second):
    p = S["p"]
    b = ordinate_intercept(S, first, second)
    return (b + 4) * pow(b - 4, -1, p) % p if b not in (None, 4, p - 4) else None


def translated_ratio_root(S, tau):
    """Evaluate the line-divisor cube root, normalizing at any regular point."""
    p, add, neg, pts = (S[key] for key in ("p", "add", "neg", "pts"))
    if tau == 0:
        return {i: 1 for i in range(len(pts))}
    T = S["index"][(0, 4)]

    def line(through):
        other = add[tau, neg[through]]
        if other == 0 or pts[other][0] == 0 and other != through:
            return lambda x, y: x
        b = ordinate_intercept(S, int(other), through)
        assert b is not None
        slope = (pts[other][1] - b) * pow(pts[other][0], -1, p) % p if other != through else 0
        return lambda x, y: y - slope * x - b

    top, bottom = line(T), line(neg[T])
    roots = {}
    constant = None
    for i, point in enumerate(pts[1:], 1):
        j = add[i, neg[tau]]
        num = int(S["num"][j] * S["den"][i]) % p
        den = int(S["den"][j] * S["num"][i]) % p
        if not (num and den and j and top(*point) % p and bottom(*point) % p):
            continue
        value = top(*point) * pow(bottom(*point), -1, p) % p
        quotient = num * pow(den * value**3, -1, p) % p
        if constant is None:
            constant = next(c for c in range(1, p) if c**3 % p == quotient)
        assert constant**3 % p == quotient
        roots[i] = constant * value % p
    return roots


def branches(S, tau, doubled):
    p, add, neg, xs = (S[key] for key in ("p", "add", "neg", "xs"))
    ids = np.flatnonzero(xs)
    u, v = np.repeat(ids, len(ids)), np.tile(ids, len(ids))
    if doubled:
        third = add[add[add[u, u], neg[v]], tau]
        singular = ((xs[third] + 2 * xs[u]) % p == 0) & ((xs[third] - xs[v]) % p == 0)
    else:
        third = add[neg[add[u, v]], tau]
        singular = ((xs[third] - xs[u]) % p == 0) & ((xs[third] - xs[v]) % p == 0)
    n, d = S["num"], S["den"]
    keep = (xs[third] != 0) & ~singular & (
        (n[u] * n[v] * n[third] - d[u] * d[v] * d[third]) % p == 0
    )
    ratio_root = translated_ratio_root(S, int(neg[tau]) if doubled else tau)
    result = {}
    for i, j, k in zip(u[keep], v[keep], third[keep]):
        if doubled:
            pivot_sum = int(add[i, i])
            root = ratio_root.get(pivot_sum)
            tangent = chord_parameter(S, i, i)
            if not root or not tangent:
                continue
            base = tangent * int(d[i]) * pow(root * int(n[i]), -1, p) % p
            parameter = chord_parameter(S, j, k)
        else:
            base = ratio_root.get(k)
            parameter = chord_parameter(S, i, j)
        if base and parameter:
            phase = parameter * pow(base, -1, p) % p
            assert phase**3 % p == 1
            result.setdefault(phase, []).append((i, j))
    expected = {1, S["w"], S["w"]**2 % p}
    if not doubled and tau == 0:
        expected.remove(1)
    assert set(result) == expected
    return result


def check(S, representatives, doubled):
    zero = (0, 0)
    third = ((2, 0), (-1, 0)) if doubled else ((-1, 0), (-1, 0))
    boxes = direct_boxes(1, third)
    labels = sorted((a, b, t) for a, b in set().union(*boxes) for t in S["e6"])
    mult = {z: eis_mult(S, z) for a, b, _ in labels for z in (a, b)}

    def canonical(a, b, t):
        choices = []
        for _ in range(3):
            choices.append((a, b, t))
            a, b, t = rot_eis(a), rot_eis(b), int(S["rot"][t])
        return min(choices)

    tested = 0
    for tau in representatives:
        literal = set()
        for sign in (-1, 1):
            a, b = (sign, 0), zero
            c, d = (third[0][0] * sign, 0), (-sign, 0)
            t = int(S["neg"][tau]) if sign == -1 else tau
            literal.add(tuple(sorted((canonical(a, b, 0), canonical(b, a, 0), canonical(c, d, t)))))
        for points in branches(S, tau, doubled).values():
            u, v = np.array(points).T
            _, _, triples = search(S, u, v, labels, mult)
            observed = set()
            for triple in triples:
                reading = tuple(labels[i] for i in triple)
                if any({(a, b) for a, b, _ in reading} <= box for box in boxes):
                    observed.add(reading)
            assert observed == literal, (doubled, tau, observed - literal, literal - observed)
            tested += 1
    return tested


if __name__ == "__main__":
    p = next(p for p in range(613, 1200, 18)
             if isprime(p) and pow(2, (p - 1) // 3, p) == 1)
    S = setup(p)
    orbits = shift_orbits(S)
    assert sorted(map(len, orbits)) == [1, 2, 3, 6, 6, 6, 6, 6]
    shifts = shift_labels(S)
    assert set(shifts) == set(S["e6"]) and len(shifts) == 36
    representatives = [shifts[i] for i in (0, 1, 4, 5, 12, 13, 17, 21)]
    assert all(len(orbit.intersection(representatives)) == 1 for orbit in orbits)
    check_offset_quotients(S, shifts[:12])
    counts = check(S, representatives, False), check(S, representatives, True)
    assert counts == (23, 24)
    print(f"p = {p}: {counts[0]} all-same and {counts[1]} doubled-plus branches pass")
