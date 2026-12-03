"""Independent re-check of the line lemma of exotic/generic (referee script).

Claim: a value line through a physical point (nine positive, pairwise distinct
entries) meets at least four distinct cell-zero points.

Reduction (as in the report): a line with b <= 3 distinct zeros through a
physical point gives a real additive grid w_ij = P_i - Q_j in R^2 whose nine
entries lie on b open rays; in a basis (A, B) of the two outer rays the middle
ray is A + B.  Each cell e has a label in {A, B, M} and w_e = k_e * dir(label),
k_e > 0, with k_e pairwise distinct inside each label (physical distinctness).

This script differs from the author's in every step:
  * unknowns are the six vertex vectors P_i, Q_j in R^2 (Q_0 = 0), not the k_e;
  * no symmetry reduction: all 3^9 labelings that use A and B are tested;
  * infeasibility of {k_e > 0} is certified by Gordan's alternative: an explicit
    nonnegative, nonzero lambda with sum lambda_e k_e = 0 on the solution space,
    found by enumerating supports and verified by direct substitution.
Exact rational arithmetic throughout (fractions.Fraction).
"""
from fractions import Fraction
from itertools import combinations, product
from collections import Counter

CELLS = [(i, j) for i in range(3) for j in range(3)]
A, B, M = 0, 1, 2


def nullspace(rows, ncols):
    """Basis of {x : row . x = 0 for all rows}, exact."""
    mat = [[Fraction(x) for x in r] for r in rows]
    piv_cols, r = [], 0
    for c in range(ncols):
        p = next((i for i in range(r, len(mat)) if mat[i][c] != 0), None)
        if p is None:
            continue
        mat[r], mat[p] = mat[p], mat[r]
        pv = mat[r][c]
        mat[r] = [x / pv for x in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c] != 0:
                f = mat[i][c]
                mat[i] = [x - f * y for x, y in zip(mat[i], mat[r])]
        piv_cols.append(c)
        r += 1
    free = [c for c in range(ncols) if c not in piv_cols]
    basis = []
    for f in free:
        v = [Fraction(0)] * ncols
        v[f] = Fraction(1)
        for i, c in enumerate(piv_cols):
            v[c] = -mat[i][f]
        basis.append(v)
    return basis


# unknown vector: P0x,P0y,P1x,P1y,P2x,P2y,Q1x,Q1y,Q2x,Q2y  (Q0 = 0)
def coord(i, j, t):
    """Linear functional (length 10) giving coordinate t of w_ij = P_i - Q_j."""
    row = [0] * 10
    row[2 * i + t] += 1
    if j > 0:
        row[6 + 2 * (j - 1) + t] -= 1
    return row


def analyse(labels):
    eqs, mags = [], []
    for e, (i, j) in enumerate(CELLS):
        x, y = coord(i, j, 0), coord(i, j, 1)
        if labels[e] == A:      # w = (k, 0)
            eqs.append(y)
            mags.append(x)
        elif labels[e] == B:    # w = (0, k)
            eqs.append(x)
            mags.append(y)
        else:                   # w = (k, k)
            eqs.append([a - b for a, b in zip(x, y)])
            mags.append(x)
    S = nullspace(eqs, 10)      # columns of S span the solution space
    gam = [tuple(sum(Fraction(m[c]) * s[c] for c in range(10)) for s in S)
           for m in mags]       # k_e restricted to S, in the basis S
    forced = any(labels[e] == labels[f] and gam[e] == gam[f]
                 for e, f in combinations(range(9), 2))
    cert = gordan_certificate(gam, len(S))
    return forced, cert


def gordan_certificate(gam, dim):
    """lambda >= 0, nonzero, with sum lambda_e gam_e = 0, or None."""
    for size in range(1, 10):
        for J in combinations(range(9), size):
            # dependencies among the columns gam_e, e in J
            rows = [[gam[e][c] for e in J] for c in range(dim)]
            ker = nullspace(rows, size) if dim else [[Fraction(1)] * size]
            if len(ker) != 1:
                continue
            v = ker[0]
            if all(x > 0 for x in v) or all(x < 0 for x in v):
                lam = [Fraction(0)] * 9
                for e, x in zip(J, v):
                    lam[e] = abs(x)
                # verify by substitution
                assert all(sum(lam[e] * gam[e][c] for e in range(9)) == 0
                           for c in range(dim))
                assert all(x >= 0 for x in lam) and any(lam)
                return lam
    return None


def main():
    tally = Counter()
    survivors = []
    for labels in product((A, B, M), repeat=9):
        used = set(labels)
        if not {A, B} <= used:
            continue            # need both outer rays; {A,M} or {B,M} is a relabelled 2-ray case
        forced, cert = analyse(labels)
        kind = "3 rays" if M in used else "2 rays"
        tally[(kind, "forced repeat" if forced else "-",
               "no positive k (certified)" if cert else "positive k exists")] += 1
        if not forced and cert is None:
            survivors.append(labels)
    for key in sorted(tally):
        print(key, tally[key])
    print("labelings tested:", sum(tally.values()))
    print("survivors (would contradict the lemma):", len(survivors))
    assert not survivors


if __name__ == "__main__":
    main()
