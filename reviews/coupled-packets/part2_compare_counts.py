"""Compare the referee's independent orbit keys (part2_independent.py) with a
bounded.cpp-style output (Cramer charts), using the referee's complete invariant.

Usage: python3 -B part2_compare_counts.py DELTA KEYS_FILE BOUNDED_OUTPUT [BOUNDED_OUTPUT2]
"""
import sys
from ast import literal_eval
from part2_independent import fast_key


def chart_keys(fn, delta):
    keys = set()
    cur = None
    for line in open(fn):
        if line.startswith("delta"):
            cur = int(line.split()[1])
        elif line.startswith("(") and cur == delta:
            k = fast_key(list(literal_eval(line)))
            assert all(x % delta == 0 for x in k)
            keys.add(tuple(x // delta for x in k))
    return keys


def main():
    delta = int(sys.argv[1])
    mine = {tuple(map(int, l.split())) for l in open(sys.argv[2]) if l.strip()}
    print("referee independent orbits after sign screen:", len(mine))
    for fn in sys.argv[3:]:
        theirs = chart_keys(fn, delta)
        print(f"{__import__('os').path.basename(fn)}: {len(theirs)} orbits; in referee only {len(mine - theirs)}; in file only {len(theirs - mine)}")


if __name__ == "__main__":
    main()
