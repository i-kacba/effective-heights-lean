"""Referee check of the repaired screens (commit 8cb35da).

Feeds every datum of the referee's own enumeration (part2_signs_compare.all_data,
with the forced-slot options used there) to the author's compiled production
screens (check_sign_screen.cpp built with and without -DCHECK_TORSION) and
compares with the referee's direct implementation of the condition
(part2_signs_compare.direct). For the torsion screen an equal pair must be
negative (both outside S), which is the extra valid cut of torsion_small.cpp;
inside one packet this coincides with "both or neither".

Usage: python3 -B part2_repair_check.py BOUNDED_CHECKER TORSION_CHECKER
"""
import subprocess
import sys
from part2_signs_compare import LINES, all_data, direct


def data():
    for opp, eq in all_data():
        yield opp, eq, [-1] * 6, 0, 0
        for k in range(6):
            for slot in LINES[k]:
                pos = [-1] * 6
                pos[k] = slot
                yield opp, eq, pos, 1, 0
                yield opp, eq, pos, 0, 1


def encode(opp, eq, pos, nA, nC):
    kind = 1 if nA else 2 if nC else 0
    nums = [kind, *pos, len(opp), *(i for p in opp for i in p), len(eq), *(i for p in eq for i in p)]
    return " ".join(map(str, nums))


def main(bounded, torsion):
    rows = list(data())
    want = [direct(*r) for r in rows]
    stdin = "\n".join(encode(*r) for r in rows) + "\n"
    for prog in (bounded, torsion):
        out = subprocess.run([prog], input=stdin, text=True, capture_output=True, check=True).stdout.split()
        got = [x == "1" for x in out]
        assert len(got) == len(want)
        bad = sum(g != w for g, w in zip(got, want))
        print(f"{prog.rsplit('/', 1)[-1]}: {len(got):,} data, {sum(got):,} accepted, {bad} mismatches with the referee's direct condition")


if __name__ == "__main__":
    main(*sys.argv[1:])
