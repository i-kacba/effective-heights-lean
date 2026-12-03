"""Independent small-word predicates, saved table check, and optional fresh SDP sample."""
import argparse
import ast
import csv
import gzip
from itertools import product
from math import inf
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
PH = [(1, 1, 1), (-1, 1, 1), (1, 1, -1), (-1, 1, -1)]


def rows(name):
    with gzip.open(ROOT / "squares" / name, "rt") as file:
        yield from csv.DictReader(file)


def word(row):
    return tuple(int(row[k]) for k in ("left", "middle", "right"))


def v(n, p):
    if n == 0:
        return inf
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def candidates(q, p, sharp=False):
    for eps in PH:
        a, b, c = [x*y for x, y in zip(q, eps)]
        C, delta, sigma = a+b+c, c-a, a+c
        # The table has norm <= 74. The nonzero signed terms have magnitude <= 222.
        for s in range(3 if p == 2 else 1, 10):
            if sharp:
                terms = [v(C, p), v(delta, p)+s-(p == 2),
                         v(sigma, p)+2*s+(-3 if p == 2 else 1)]
                hits = terms.count(min(terms))
                ok = hits == 2 if p == 2 else hits >= 2
            elif C == 0:
                ok = (b % 4 == 2 and a*c % 2 == 1 and v(delta, 2) == s-1
                      if p == 2 else v(delta, 3) == s+1)
            else:
                # The congruence fixes the valuation up to its precision.
                cut = 2*s-(3 if p == 2 else 0)
                ok = min(v(C, p), cut) == min(s+v(delta, p)-(p == 2), cut)
            if ok:
                yield eps, s, C


def joint(q, local2, local3):
    rigid = [i for i in range(3) if q[i] in (1, 3)]
    return [(x, y) for x, y in product(local2, local3)
            if len({x[0][i]*y[0][i] for i in rigid}) <= 1]


def numbers(field):
    return tuple(map(int, re.findall(r"-?\d+", field)))


def projected(J, i, j):
    return {entry[i][j] for entry in J}


def small_row(q, J, line):
    fields = [s.strip() for s in line.strip("|").split("|")]
    assert ast.literal_eval(fields[0]) == q
    signed = [tuple(x*y for x, y in zip(q, eps)) for eps in PH]
    C = [sum(t) for t in signed]
    assert numbers(fields[1]) == tuple(C)
    for i, f in enumerate(fields[2:4]):
        cs, ss = f.split(";")
        assert set(numbers(cs)) == projected(J, i, 2)
        assert set(numbers(ss)) == projected(J, i, 1)
    odd = tuple(abs(c-a) >> v(c-a, 2) for a,b,c in signed if a+b+c == 0)
    assert numbers(fields[4]) == odd and int(fields[5]) == sum(abs(t) == 2 for t in C)
    orders = dict((nums[0], nums[1:]) for nums in map(numbers, fields[6].split(";")))
    assert orders == {abs(t): tuple(d for d in range(3, abs(t)+1) if t%d == 0)
                      for t in C if abs(t) >= 4}
    assert int(fields[7]) == sum(t*t for t in C if abs(t) >= 4)


def check(args):
    baseline = [word(row) for row in rows("effective/single-axis-74.csv.gz") if not row["first_prime"]]
    residual = {word(r): r for r in rows("profiles/residual-74.csv.gz")}
    saved = list(rows("depth/phase-sdp-74.csv.gz"))
    assert [word(r) for r in saved] == baseline and all(r["verdict"] == "feasible" for r in saved)
    printed = {ast.literal_eval(s.split("|")[1]): s for s in
               (ROOT / "squares/depth/part2_words.out").read_text().splitlines() if s.startswith("| (")}
    caps_small, caps_all, pairs, stronger, removed = [], 0, [0, 0, 0], [], set()
    for q in baseline:
        p2, p3 = list(candidates(q, 2)), list(candidates(q, 3))
        J = joint(q, p2, p3)
        pairs[0] += bool(p2)
        pairs[1] += bool(p3)
        pairs[2] += bool(J)
        if not J:
            removed.add(q)
        if q not in residual:
            continue
        assert J
        cut = []
        for i, p in enumerate((2, 3)):
            cap = int(residual[q][f"depth_{p}_cap"])
            actual = max(projected(J, i, 1))
            assert actual <= cap
            if actual < cap:
                cut.append(p)
        caps_all += bool(cut)
        if max(q) <= 10:
            small_row(q, J, printed[q])
            if cut:
                caps_small.append((q, cut))
            full = joint(q, list(candidates(q, 2, True)), list(candidates(q, 3, True)))
            assert full and set(full) <= set(J)
            if set(full) != set(J):
                lost = [(p, sorted(projected(J, i, 1)-projected(full, i, 1))) for i,p in enumerate((2,3))]
                stronger.append((q, lost))
    assert set(printed) == {q for q in residual if max(q) <= 10}
    assert {(1,3,2),(1,3,4),(3,1,4),(1,4,5)} <= removed
    print("SDP rows", len(saved), "residual", len(residual), "small", len(printed))
    print("2, 3, joint survivors", pairs, "removed", len(removed))
    print("tighter caps", caps_all, "small", caps_small)
    print("stronger cusp minimum removes joint choices for", stronger)
    # The GP generator uses m=1, four choices of S, and three extra lifts if 3 is square.
    marks = boards = 0
    for p in (5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
        sq = {a*a % p for a in range(1, p)}
        ds = list(range(2, p-1))
        if 3 in sq:
            d = next(x for x in range(p) if x*x%p == 3)
            ds.extend([d, d, -d])
        for d in ds:
            marks += 4*((1-d*d)%p in sq)
            boards += 4*((1-d)%p in sq and (1+d)%p in sq)
    print("part2_range cases with three marks / nine square cells:", marks, boards)
    if args.sdp:
        import models
        ellipse = models.short_vectors

        def uncapped(q, sol, u, v):
            bad, radius = ellipse(q, sol, u, v)
            return bad, radius, False

        models.short_vectors = uncapped
        sample = list(dict.fromkeys(baseline[7::251] + [(69,71,70)]))
        for q in sample:
            _, verdict, _ = models.check(q)
            assert verdict == "feasible", (q, verdict)
        print("fresh uncapped full-ellipse SDP and residual checks", len(sample))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sdp", action="store_true")
    check(parser.parse_args())
