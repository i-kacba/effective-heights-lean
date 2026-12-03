"""Referee's recount of the strengthened 3-adic test on the single-axis table.

Definition used (no code shared with squares/): a magnitude profile (a,b,c)
survives at v_3(step)=h>=1 iff some signing (e1 a, e2 b, e3 c), e in {+-1}^3,
has C = e1 a + e2 b + e3 c with 3^h | C when C != 0, or 3^(h+1) | (e3 c - e1 a)
when C = 0.  Survival at h=1 is necessary for every h, so "excluded at every
height" means "fails at h = 1".

Usage: python3 -B table177.py [--compare]
"""

import csv
import gzip
import sys
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def survives(q, h=1):
    a, b, c = q
    for e1, e2, e3 in product((1, -1), repeat=3):
        C = e1*a + e2*b + e3*c
        if C != 0 and C % 3**h == 0:
            return True
        if C == 0 and (e3*c - e1*a) % 3**(h + 1) == 0:
            return True
    return False


def read_table():
    with gzip.open(ROOT/"squares/effective/single-axis-74.csv.gz", "rt") as fh:
        rows = list(csv.DictReader(fh))
    alive = {(int(r["left"]), int(r["middle"]), int(r["right"])) for r in rows if not r["first_prime"]}
    return rows, alive


def main():
    rows, alive = read_table()
    assert len(rows) == 176213 and len(alive) == 20349
    excluded = sorted(q for q in alive if not survives(q))
    # Monotonicity in h: nothing excluded at h=1 survives at h=2,3.
    assert all(not survives(q, h) for q in excluded for h in (2, 3))
    # Second characterization derived by hand: all three entries prime to 3,
    # balanced (2 max = sum), and 9 does not divide the endpoint difference of the
    # zero-sum signing.
    def balanced_bad(q):
        if any(x % 3 == 0 for x in q) or 2*max(q) != sum(q):
            return False
        a, b, c = q
        signed = [x if x != max(q) else -x for x in q] if q.count(max(q)) == 1 else None
        assert signed is not None
        return (signed[2] - signed[0]) % 9 != 0
    assert excluded == sorted(q for q in alive if balanced_bad(q))
    # Old (h=1, cusp) test alone already passes every table survivor.
    old = [q for q in alive if not any(
        (sum(e*x for e, x in zip(s, q)) % 3 == 0) for s in product((1, -1), repeat=3))]
    assert not old
    # Survivors of norm <= 5: three of norm 3-4 (removed by the refereed norm-five
    # lemma) and the four norm-five rows named in the report.
    assert sorted(q for q in alive if max(q) <= 5) == [(0, 5, 1), (1, 3, 2), (1, 3, 4),
                                                      (1, 4, 5), (2, 3, 5), (2, 5, 3), (3, 1, 4)]
    balanced = [q for q in alive if 2*max(q) == sum(q)]
    print("table survivors", len(alive), "balanced", len(balanced),
          "excluded by the extra 3-adic digit", len(excluded))
    print("norm <= 12:", [q for q in excluded if max(q) <= 12])
    print("first by norm:", sorted(excluded, key=lambda q: (max(q), q))[:12])
    if "--compare" in sys.argv:
        compare(excluded)
    return excluded


def compare(excluded):
    import importlib.util
    import inspect
    mine = set(excluded)
    # (1) squares/profile-curves/crosscheck.py: re-run its profiles() body returning its set.
    sys.path.insert(0, str(ROOT/"squares/profile-curves"))
    spec = importlib.util.spec_from_file_location("pc_cross", ROOT/"squares/profile-curves/crosscheck.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    src = inspect.getsource(mod.profiles).replace(
        'print("first profiles", first, "refined exclusions", len(fail))', "return fail")
    ns = dict(vars(mod))
    exec(src, ns)
    theirs = ns["profiles"]()
    print("profile-curves crosscheck set equal:", theirs == mine)
    assert theirs == mine
    # (2) squares/profiles/crosscheck.py (other author): its 'extra' list.
    spec = importlib.util.spec_from_file_location("pr_cross", ROOT/"squares/profiles/crosscheck.py")
    mod2 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod2)
    residual = mod2.read(ROOT/"squares/profiles/residual-74.csv.gz")
    removed = mod2.read(ROOT/"squares/profiles/removed-74.csv.gz")
    old3 = mod2.cusp_coordinates(3, 2)
    extra = set()
    for q in residual.keys() | removed.keys():
        if not any((sum(a*w for a, w in zip(u, weights)) % 9 == 0 and
                    (mod2.vp(sum(u), 3) >= depth if sum(u) else mod2.vp(u[2]-u[0], 3) > depth))
                   for u in mod2.words(q) for weights, depth in old3):
            extra.add(q)
    print("profiles/ (other author) union of residual and removed:", len(residual.keys() | removed.keys()),
          "; its 177-set equal:", extra == mine)
    assert extra == mine


if __name__ == "__main__":
    main()
