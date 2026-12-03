"""Referee check of PART3 §2.2: footprints at p = 11 of the two remaining Delta = 6 arrays.

Independent of transverse_boundary.py: uses the referee's own F_p group law and
local tests (part2_local_check.Field) and the referee's own derivation of the
admissible reductions. For each array, in the basis (X, W), list every
reduction assignment (images of X, W) that some necessary local test admits:
  * good models k in {square, nonsquare}: images generating a subgroup of order
    >= 3, homogeneous packet equation on the reductions (for flex images on the
    square model and nonflex order-3 images on the nonsquare model the
    homogeneous equation is kept as the weaker test, so the list is a superset);
  * small images (order-2 subgroup, flex subgroup) with the leading-term tests;
  * all formal: slopes theta with sum theta^3 = 0 on every packet.
Asserts that every admissible assignment has W reducing to O and X not, and
that the only formal slope is (1:0) (theta(W) = 0, so W is deeper than X).
Usage: python3 -B part3_boundary_check.py
"""
from math import gcd
from part2_local_check import Field, PACKETS


def boards():
    for e in (1, -1):
        # rows: X, e[2]W, -X-W ; -[6]W, -X+[4]W, X-W ; -X+[3]W, X-[5]W, [4]W
        yield e, [(1, 0), (0, 2 * e), (-1, -1), (0, -6), (-1, 4), (1, -1), (-1, 3), (1, -5), (0, 4)]


def main():
    p = 11
    F = Field(p)
    n = p + 1
    for e, lab in boards():
        admissible = []
        # good models, large images (homogeneous packet equation)
        for ci, (k, mult) in enumerate(F.curves):
            for i in range(n):
                for j in range(n):
                    order = n // gcd(n, gcd(i, j))
                    if order <= 2:
                        continue
                    pts = [mult[(x * i + y * j) % n] for x, y in lab]
                    ok = True
                    for pk in PACKETS:
                        Y = [1 if pts[t] is None else pts[t][1] for t in pk]
                        Z = [0 if pts[t] is None else 1 for t in pk]
                        if (Y[0] * Y[1] * Z[2] + Y[0] * Y[2] * Z[1] + Y[1] * Y[2] * Z[0] + k * Z[0] * Z[1] * Z[2]) % p:
                            ok = False
                            break
                    if ok:
                        admissible.append(("good", ci, i % n, j % n))
        # small images: eps(X), eps(W) in Z/m, leading slopes
        for m in (2, 3):
            for ex in range(m):
                for ew in range(m):
                    if not (ex or ew):
                        continue
                    eps = [(x * ex + y * ew) % m for x, y in lab]
                    for a, b in [(1, 0)] + [(t, 1) for t in range(p)]:
                        th = [(a * x + b * y) % p for x, y in lab]
                        good = True
                        for pk in PACKETS:
                            nz = [t for t in pk if eps[t]]
                            if not nz:
                                good = sum(pow(th[t], 3, p) for t in pk) % p == 0
                            elif len(nz) == 2 and sum(eps[t] for t in nz) % m == 0:
                                good = (th[nz[0]] + th[nz[1]]) % p == 0
                            elif m == 3 and len(nz) == 3 and len({eps[t] for t in nz}) == 2:
                                single = next(t for t in nz if [eps[u] for u in nz].count(eps[t]) == 1)
                                good = th[single] == 0
                            else:
                                good = False
                            if not good:
                                break
                        if good:
                            admissible.append(("small", m, ex, ew))
        formal = [(a, b) for a, b in [(1, 0)] + [(t, 1) for t in range(p)]
                  if all(sum(pow((a * x + b * y) % p, 3, p) for x, y in (lab[t] for t in pk)) % p == 0 for pk in PACKETS)]
        # W reduces to O in good models iff its index j == 0; in small images iff ew == 0
        w_zero = all((r[3] == 0) if r[0] == "good" else (r[3] == 0) for r in admissible)
        x_nonzero = all((r[2] != 0) for r in admissible)
        print(f"epsilon={e}: admissible good {sum(r[0]=='good' for r in admissible)}, "
              f"small {sum(r[0]=='small' for r in admissible)}, formal slopes {formal}; "
              f"W reduces to O in all: {w_zero}; X does not: {x_nonzero}")
        assert w_zero and x_nonzero and formal == [(1, 0)]


if __name__ == "__main__":
    main()
