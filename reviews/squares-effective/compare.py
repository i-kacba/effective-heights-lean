#!/usr/bin/env python3
"""Predicate-level comparison of the referee checker with squares/effective/sieve.py.

For every place (2, 3 and the certificate primes) and every local configuration, compare the
set of profiles allowed on one axis by the author's predicate with the set from checker.py.
Run from the repository root with: python3 -B reviews/squares-effective/compare.py BOUND
(-B keeps Python from writing bytecode next to the author's files.)
"""

import sys
from itertools import product

sys.path.insert(0, "squares/effective")
sys.path.insert(0, "reviews/squares-effective")
import sieve as A                      # author's code, read-only import
import checker as R                    # referee's code

bound = int(sys.argv[1])
special = ([0, 1, 1], [1, 1, 2], [1, 2, 3])
profs = [q for q in R.all_profiles(bound) if sorted(q) not in special]
n = len(profs)

mism = 0
checked = 0
# p = 2 and p = 3: author normalises m = 1 and uses (d, s) on the same grids
for label, rmod, mod, step in ((2, 128, 64, 8), (3, 9, 9, 3)):
    for d, s in product(range(0, rmod, step), repeat=2):
        mine = R.axis_small(label, d, s, profs)
        theirs = sum(1 << k for k, q in enumerate(profs) if A.allowed_additive(q, d, s, mod, rmod))
        checked += 1
        if mine != theirs:
            mism += 1
            diff = [profs[k] for k in range(n) if (mine ^ theirs) >> k & 1]
            print("mismatch", label, (d, s), diff[:10])
for p in A.CERTIFICATE_PRIMES:
    sq = R.sqrt_table(p)
    non = next(u for u in range(1, p) if u not in sq)
    orders = tuple(R.count_points((-d * d) % p, p, sq) // 4 for d in (1, non))
    assert sorted(orders) == sorted(A.possible_good_double_orders(p)), p
    mine_cfg = set(R.configs_odd(p))
    their_cfg = set(A.square_step_units(p))
    if mine_cfg != their_cfg:
        print("config sets differ at", p, sorted(mine_cfg ^ their_cfg)[:10])
        mism += 1
    for (m, d, s) in sorted(mine_cfg & their_cfg):
        for (dd, ss) in ((d, s), (s, d)):       # both axes of the configuration
            mine = R.axis_odd(p, m, dd, ss, profs, sq, orders)
            pred = A.modular_profile_test(p, dd, ss, 3 * bound, m)
            theirs = sum(1 << k for k, q in enumerate(profs) if pred(q))
            checked += 1
            if mine != theirs:
                mism += 1
                diff = [profs[k] for k in range(n) if (mine ^ theirs) >> k & 1]
                print("mismatch", p, (m, dd, ss), diff[:10])
print("profiles", n, "axis predicates compared", checked, "mismatches", mism)
