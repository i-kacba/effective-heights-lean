"""Referee replay of the full-support quadratic-unit tests (squares/full-support, section 5).

Written from the definitions in the report; no code is shared with the author's scripts.
The author's table is read only to compare results.

Part A (all 14,560 full-support profiles): recompute the test schedule -- which primes up to the
bound test a row (coefficient of magnitude one, or a power of a prime 7 mod 8 at that prime) and
which profiles have an eligible column prime -- and compare it with the author's table.

Part B (a seeded sample of profiles): recompute which of the four global sign choices survive.
Charts (m, D, S) mod p are enumerated from projective points times representatives of
F_p^* / F_p^*4 (the author starts from fourth-power representatives of m instead).  Signed roots
are enumerated literally; the unit predicates are the line identities of section 2; the group
relation is the exact half relation sum c_i H_i = O on good reduction and the mark relation on the
cusp; the first-digit rule is applied on coincident-abscissa unit-ordinate discs.

Part C: the same chart test with every triple in F_p^3 (no scaling reduction) at small primes,
compared with Part B's reduced enumeration.

Part D: the residue exclusion (6,1,7) at 73, chart (3,15,6).
"""
import argparse
import csv
import gzip
import random
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
MENU = ROOT / "squares" / "profiles" / "residual-74.csv.gz"
AUTHOR = ROOT / "squares" / "full-support" / "residual-descent-251.csv"


# ---------------------------------------------------------------- arithmetic

def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def factor_set(n):
    n, out, d = abs(n), set(), 2
    while d * d <= n:
        while n % d == 0:
            out.add(d)
            n //= d
        d += 1
    if n > 1:
        out.add(n)
    return out


def signed_core(n):
    """n = core * f^2 with core squarefree and carrying the sign of n."""
    sign, n, core, f, d = (-1 if n < 0 else 1), abs(n), 1, 1, 2
    while d * d <= n:
        e = 0
        while n % d == 0:
            n //= d
            e += 1
        f *= d ** (e // 2)
        core *= d ** (e % 2)
        d += 1
    return sign * core * n, f


def legendre(a, p):
    a %= p
    return 0 if a == 0 else 1 if pow(a, (p - 1) // 2, p) == 1 else -1


# ---------------------------------------------------------------- Part A: schedule

def row_kind(c, p):
    """'one' if |c| = 1; 'power' if |c| = p^k, k >= 1, with p = 7 mod 8; else None."""
    c = abs(c)
    if c == 1:
        return "one"
    if p % 8 == 7 and c % p == 0:
        while c % p == 0:
            c //= p
        if c == 1:
            return "power"
    return None


def column_prime(word):
    """Section 4: the prime q of the signed squarefree part of the conic discriminant, if eligible."""
    a, b, c = map(abs, word)
    delta = 2 * (a * a + c * c) - b * b
    if delta == 0:
        return None
    core, f = signed_core(delta)
    q = abs(core)
    if not is_prime(q):
        return None
    if core > 0 and q % 4 == 1:
        kind = "all"
    elif core < 0 and q % 8 == 7:
        kind = "centre"
    else:
        return None
    exceptional = set(factor_set(f)) if f > 1 else set()
    for s, t in product((1, -1), repeat=2):
        C = s * a + b + t * c
        diff = C if C else t * c - s * a
        if diff == 0:
            return None          # every prime would be exceptional
        exceptional |= factor_set(diff)
    for p in exceptional:
        if p in (2, 3) or p == q or p % 8 == 3:
            continue
        if legendre(core, p) != 1:
            return None
    return q, kind


def schedule(word, bound):
    col = column_prime(word)
    if col and col[0] > bound:
        col = None
    tested = [p for p in range(5, bound + 1) if is_prime(p) and p % 8 != 3
              and (any(row_kind(c, p) for c in word) or (col and p == col[0]))]
    return tested, col


# ---------------------------------------------------------------- Part B: chart tests

class Field:
    def __init__(self, p):
        self.p = p
        self.square = [False] * p
        self.root = [[] for _ in range(p)]
        for x in range(p):
            self.square[x * x % p] = True
            self.root[x * x % p].append(x)
        self.s2 = self.root[2 % p]
        self.si = self.root[p - 1]
        g = next(g for g in range(2, p) if all(pow(g, (p - 1) // r, p) != 1
                                                for r in factor_set(p - 1)))
        k = 4 if (p - 1) % 4 == 0 else 2
        self.scalings = [pow(g, e, p) for e in range(k)]

    def unit_ok(self, L, B, R):
        """Line identities of section 2 at a split prime, content a nonzero square mod p."""
        p, sq = self.p, self.square
        for k in self.s2:
            inv = pow(1 + k, p - 2, p)
            if not sq[(L + k * B) * inv % p] or not sq[(R + k * B) * inv % p]:
                return False
        for j in self.si:
            if not sq[(L + j * R) * pow(1 + j, p - 2, p) % p]:
                return False
        return True

    def charts(self):
        p, sq, out = self.p, self.square, []
        proj = [(1, d, s) for d in range(p) for s in range(p)]
        proj += [(0, 1, s) for s in range(p)] + [(0, 0, 1)]
        for base in proj:
            for lam in self.scalings:
                m, D, S = (lam * v % p for v in base)
                if all(sq[(m + i * S + j * D) % p] for i in (-1, 0, 1) for j in (-1, 0, 1)):
                    out.append((m, D, S))
        return out


def ec_add(P, Q, D, p):
    """Affine addition on y^2 = x^3 - D^2 x over F_p; None is the identity."""
    if P is None:
        return Q
    if Q is None:
        return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = (3 * x1 * x1 - D * D) * pow(2 * y1, p - 2, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, p - 2, p) % p
    x3 = (lam * lam - x1 - x2) % p
    return x3, (lam * (x1 - x3) - y1) % p


def ec_neg(P, p):
    return None if P is None else (P[0], -P[1] % p)


def ec_mul(n, P, D, p):
    """Left-to-right double and add."""
    if n < 0:
        return ec_neg(ec_mul(-n, P, D, p), p)
    R = None
    for bit in bin(n)[2:]:
        R = ec_add(R, R, D, p)
        if bit == "1":
            R = ec_add(R, P, D, p)
    return R


def row_roots(F, values, kind):
    """Signed root triples (L,B,R) of one line allowed by the unit test of its kind."""
    if kind == "one" and not any(values):
        return []                     # content one: the line cannot vanish mod p
    test = kind is not None and any(values)
    return [r for r in product(*(F.root[v] for v in values)) if not test or F.unit_ok(*r)]


ROW_CACHE = {}


def row_data(F, values, kind, c, D, x):
    """(signed roots, ordinate, image of the row in the group) for every allowed root choice.

    Good reduction: the image is [c]H with the canonical half H = (u, u(L+R)), u = (L+B)(B+R).
    Cusp (D = 0, x != 0): the image of [c]P in G_a under (x, y) -> x/y, i.e. c x / y.
    """
    key = (F.p, values, kind, c, D, x)
    if key not in ROW_CACHE:
        p, out = F.p, []
        for L, B, R in row_roots(F, values, kind):
            y = L * B * R % p
            if D:
                u = (L + B) * (B + R) % p
                W = ec_mul(c, (u, u * (L + R) % p), D, p)
            else:
                W = c * x * pow(y, p - 2, p) % p
            out.append(((L, B, R), y, W))
        ROW_CACHE[key] = out
    return ROW_CACHE[key]


def chart_ok(F, word, chart, kinds, columns, use_units=True):
    """Does some signed root choice on this chart pass all tests for this signed word?"""
    p = F.p
    m, D, S = chart
    cells = [tuple((m + i * S + j * D) % p for j in (-1, 0, 1)) for i in (-1, 0, 1)]
    xs = [(m + i * S) % p for i in (-1, 0, 1)]
    if not use_units:
        kinds, columns = (None, None, None), ()
    if D == 0 and not all(xs):
        # a mark on the cusp itself: retained once every row has an allowed root choice
        return all(row_roots(F, cells[r], kinds[r]) for r in range(3)) and (
            not columns or any(all(not any(col) or F.unit_ok(*col)
                                   for col in ([combo[r][j] for r in range(3)] for j in columns))
                               for combo in product(*(row_roots(F, cells[r], kinds[r]) for r in range(3)))))
    data = [row_data(F, cells[r], kinds[r], word[r], D, xs[r]) for r in range(3)]
    if not all(data):
        return False
    phased = S == 0
    for r0, y0, W0 in data[0]:
        for r1, y1, W1 in data[1]:
            partial = ec_add(W0, W1, D, p) if D else (W0 + W1) % p
            target = ec_neg(partial, p) if D else -partial % p
            for r2, y2, W2 in data[2]:
                if W2 != target:
                    continue
                if columns and any(any(col) and not F.unit_ok(*col)
                                   for col in ((r0[j], r1[j], r2[j]) for j in columns)):
                    continue
                if phased and y1:
                    aligned = [c if y == y1 else -c for c, y in zip(word, (y0, y1, y2))]
                    if sum(aligned) == 0 and (aligned[2] - aligned[0]) % p:
                        continue      # first formal digit
                return True
    return False


def masks(word):
    a, b, c = word
    return [(s * a, b, t * c) for s, t in product((1, -1), repeat=2)]


def mask_name(w):
    return ("+" if w[0] > 0 else "-") + ("+" if w[2] > 0 else "-")


def surviving(word, tested, col, fields, chart_cache):
    alive = masks(word)
    for p in tested:
        F = fields.setdefault(p, Field(p))
        charts = chart_cache.setdefault(p, F.charts())
        kinds = [row_kind(c, p) for c in word]
        columns = ((0, 1, 2) if col[1] == "all" else (1,)) if col and p == col[0] else ()
        ROW_CACHE.clear()             # keep memory bounded: the cache is per profile and prime
        alive = [w for w in alive if any(chart_ok(F, w, t, kinds, columns) for t in charts)]
    return alive


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bound", type=int, default=251)
    ap.add_argument("--seed", type=int, default=20261203)
    ap.add_argument("--sample", type=int, default=100, help="random tested profiles beyond the fixed strata")
    args = ap.parse_args()

    with gzip.open(MENU, "rt") as src:
        words = [tuple(int(r[k]) for k in ("left", "middle", "right")) for r in csv.DictReader(src)]
    words = [w for w in words if all(w)]
    with open(AUTHOR) as src:
        author = {tuple(int(r[k]) for k in ("left", "middle", "right")): r for r in csv.DictReader(src)}
    print("full-support profiles", len(words), "author rows", len(author))
    assert set(words) == set(author)

    # Part A
    sched, mism = {}, []
    for w in words:
        tested, col = schedule(w, args.bound)
        sched[w] = tested, col
        r = author[w]
        mine = (len(tested), col[0] if col else "", col[1] if col else "")
        theirs = (int(r["tested_primes"]), int(r["column_prime"]) if r["column_prime"] else "", r["column_test"])
        if mine != theirs:
            mism.append((w, mine, theirs))
    n_tested = sum(1 for t, _ in sched.values() if t)
    n_all = sum(1 for _, c in sched.values() if c and c[1] == "all")
    n_centre = sum(1 for _, c in sched.values() if c and c[1] == "centre")
    small = [w for w in words if max(w) <= 10]
    print("A. schedule: tested", n_tested, "untested", len(words) - n_tested,
          "all-column", n_all, "centre-column", n_centre,
          "norm<=10:", len(small), "of which tested", sum(1 for w in small if sched[w][0]))
    print("A. schedule mismatches with the author's table:", len(mism), mism[:5])
    excluded = [w for w, r in author.items() if r["first_prime"] or r["signs"] != "++ +- -+ --"]
    print("A. author's rows with an exclusion or fewer than four signs:", len(excluded))

    # Part B: sample
    rng = random.Random(args.seed)
    tested = sorted(w for w in words if sched[w][0])
    col_all = sorted(w for w in tested if sched[w][1] and sched[w][1][1] == "all")
    col_centre = sorted(w for w in tested if sched[w][1] and sched[w][1][1] == "centre")
    rows_only = sorted(w for w in tested if not sched[w][1])
    untested = sorted(w for w in words if not sched[w][0])
    sample = list(small)
    sample += rng.sample(col_all, 40) + rng.sample(col_centre, 40)
    sample += rng.sample(rows_only, args.sample) + rng.sample(untested, 15)
    sample = list(dict.fromkeys(sample))
    print("B. sample size", len(sample), "(norm<=10: %d, all-column 40, centre-column 40, row-only %d, untested 15)"
          % (len(small), args.sample))
    fields, cache = {}, {}
    disagreements, killed = 0, 0
    for w in sample:
        t, col = sched[w]
        alive = surviving(w, t, col, fields, cache)
        names = " ".join(mask_name(x) for x in alive)
        if len(alive) < 4:
            killed += 1
        if names != author[w]["signs"] or author[w]["first_prime"]:
            disagreements += 1
        print("B.", w, "primes", len(t), "column", col or "-", "signs", names)
    print("B. profiles with a sign choice excluded:", killed, "; disagreements with the author's table:", disagreements)

    # Part B': the tests are not vacuous -- charts that pass the bare relation but fail the unit tests
    for w, p in (((1, 6, 5), 7), ((1, 6, 5), 41), ((6, 1, 7), 73), (col_all[0], sched[col_all[0]][1][0]),
                 (col_centre[0], sched[col_centre[0]][1][0])):
        F = fields.setdefault(p, Field(p))
        charts = cache.setdefault(p, F.charts())
        kinds = [row_kind(c, p) for c in w]
        col = sched[w][1]
        columns = ((0, 1, 2) if col[1] == "all" else (1,)) if col and p == col[0] else ()
        for x in masks(w):
            bare = sum(chart_ok(F, x, t, kinds, columns, use_units=False) for t in charts)
            full = sum(chart_ok(F, x, t, kinds, columns) for t in charts)
            print("B'. %s at %d: charts %d, pass bare relation %d, pass with unit tests %d"
                  % (x, p, len(charts), bare, full))

    # Part C: literal enumeration of every triple at small primes
    comparisons = 0
    for p in (5, 7, 13, 17, 23):
        F = fields.setdefault(p, Field(p))
        ROW_CACHE.clear()
        reduced = cache.setdefault(p, F.charts())
        everything = [(m, D, S) for m, D, S in product(range(p), repeat=3) if (m, D, S) != (0, 0, 0)
                      and all(F.square[(m + i * S + j * D) % p] for i in (-1, 0, 1) for j in (-1, 0, 1))]
        for w in small + col_all[:6] + col_centre[:6]:
            kinds = [row_kind(c, p) for c in w]
            col = sched[w][1]
            columns = ((0, 1, 2) if col[1] == "all" else (1,)) if col and p == col[0] else ()
            for x in masks(w):
                a = any(chart_ok(F, x, t, kinds, columns) for t in reduced)
                b = any(chart_ok(F, x, t, kinds, columns) for t in everything)
                assert a == b, (p, x)
                comparisons += 1
    print("C. reduced versus literal chart enumeration at 5,7,13,17,23:", comparisons, "comparisons agree")

    # Part D: the residue exclusion
    p, chart = 73, (3, 15, 6)
    F = fields.setdefault(p, Field(p))
    kinds = [row_kind(c, p) for c in (6, 1, 7)]
    bare = [chart_ok(F, x, chart, kinds, (), use_units=False) for x in masks((6, 1, 7))]
    full = [chart_ok(F, x, chart, kinds, ()) for x in masks((6, 1, 7))]
    print("D. (6,1,7) at 73, chart (3,15,6): bare relation per sign", bare, "with unit tests", full)


if __name__ == "__main__":
    main()
