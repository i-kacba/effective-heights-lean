"""Referee diagnostic: compare the report's 452 orbits with the independent count.

Imports the report's short_boards.py read-only (run with python -B: no bytecode is
written into the report folder) and the referee's independent_sieve.py. Both orbit
lists are mapped to the referee's complete invariant: the matrix of pairwise
determinants, minimised over the 72 grid symmetries and a global sign. For the
report's Cramer numerators n_i (which generate an index-Delta lattice) every
determinant is Delta times the determinant in a basis of the generated lattice, so
the invariant of a report board is the referee invariant divided by Delta.

Usage (from this folder): python3 -B compare_orbits.py
"""
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "classical", "coupled-packets"))
import short_boards as sb                      # noqa: E402  (report's script, read-only)
import independent_sieve as ind                # noqa: E402

D = 3


def inv_of_report_board(flat):
    key = ind.canonical(list(flat))
    assert all(x % D == 0 for x in key)
    return tuple(x // D for x in key)


def main():
    theirs = {}
    for B in sb.admissible_boards(D):
        theirs.setdefault(sb.normalize(B), tuple(sum(B, ())))
    print("report: boards normalised to", len(theirs), "orbit keys")
    mine = {}
    for v1, v2 in ind.frames(D):
        for b in ind.boards_in_frame(v1, v2, D):
            mine.setdefault(ind.canonical(b), b)
    print("referee: orbits", len(mine))
    their_inv = {}
    for key, flat in theirs.items():
        their_inv.setdefault(inv_of_report_board(flat), []).append((key, flat))
    print("report keys mapped to the referee invariant:", len(their_inv),
          "; keys per invariant:", dict(Counter(len(v) for v in their_inv.values())))
    missing = [k for k in their_inv if k not in mine]
    extra = [k for k in mine if k not in their_inv]
    print("invariants in report only:", len(missing), "; in referee only:", len(extra))
    # Which referee pre-screen condition removes the report-only orbits?
    reasons = Counter()
    killed_by_report_screen = 0
    for k in missing:
        key, flat = their_inv[k][0]
        b = list(flat)
        if not sb.geometric_sign_screen(key):
            killed_by_report_screen += 1
        opp = sum(b[i] == ind.neg(b[j]) for i in range(9) for j in range(i + 1, 9))
        eq = sum(b[i] == b[j] for i in range(9) for j in range(i + 1, 9))
        tags = []
        if opp > 2:
            tags.append(f"{opp} opposite cell pairs")
        if eq > 1:
            tags.append(f"{eq} equal cell pairs")
        if not tags:
            tags.append("other")
        reasons[", ".join(tags)] += 1
    print("report-only orbits by reason:", dict(reasons))
    print("report-only orbits removed by the report's own sign/axis screen:",
          killed_by_report_screen, "of", len(missing))
    dup = [v for v in their_inv.values() if len(v) > 1]
    if dup:
        print("example: two report keys with the same GL2(Z) x grid invariant")
        for key, flat in dup[0]:
            print("   key ", key)
            print("   board", flat)
    # Check the report's normalize() for orientation dependence on one duplicate.
    surv_theirs = [flat for key, flat in theirs.items() if sb.geometric_sign_screen(key)]
    surv_inv = {inv_of_report_board(f) for f in surv_theirs}
    surv_mine = {k for k, b in mine.items() if ind.sign_screen(b)}
    print("survivor invariants: report", len(surv_inv), "referee", len(surv_mine),
          "equal sets:", surv_inv == surv_mine)


if __name__ == "__main__":
    main()
