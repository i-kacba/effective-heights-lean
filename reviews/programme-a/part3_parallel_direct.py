"""Direct recount of PART3 section 3 (parallel triples on the displayed branches).

A parallel triple puts its three designated positive slots on the diagonal.  Each row
carries a branch type; the nonsymmetric types (B on the negative side, E on the positive
side) also carry a role order: which of their two off slots is the forward one.  The
symmetries preserving the diagonal and the set of row packets are the simultaneous row and
column permutations sigma in S3.  sigma moves row r to sigma(r) and maps the forward slot
(r, r+1) to (sigma r, sigma(r+1)), which is forward iff sigma is a rotation; reflections
exchange forward and backward.  Triples with three identical decorated rows are excluded
(same graph, so equal shapes and a repeated entry).
Written from this definition; it does not reuse the author's script.
"""

from itertools import permutations, product


def orbits(types, ordered):
    decorated = [(t, o) for t in types for o in ((+1, -1) if t in ordered else (0,))]
    rows = range(3)
    seen, reps = set(), []
    for trip in product(decorated, repeat=3):
        if trip[0] == trip[1] == trip[2] or trip in seen:
            continue
        orbit = set()
        for sigma in permutations(rows):
            # rotations of Z/3 preserve r -> r+1; reflections reverse it
            rotation = all((sigma[(r + 1) % 3] - sigma[r]) % 3 == 1 for r in rows)
            new = [None]*3
            for r in rows:
                t, o = trip[r]
                new[sigma[r]] = (t, o if rotation else -o)
            orbit.add(tuple(new))
        seen |= orbit
        reps.append(min(orbit))
    return reps


neg = orbits("AB", "B")
pos = orbits("CDEF", "E")
print("negative discriminant (A, B):", len(neg), "orbits")
print("positive discriminant (C, D, E, F):", len(pos), "orbits")
from collections import Counter
print("negative by multiset:", dict(Counter("".join(sorted(t for t, _ in r)) for r in neg)))
cnt = Counter(sum(1 for t, _ in r if t == "E") for r in pos)
print("positive by number of E packets (0,1,2,3):", [cnt.get(k, 0) for k in range(4)])
