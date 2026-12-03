"""Referee check of PART4 section 1 (claim (ii)): incidence characters on K_{3,3}.

Independent computation from the six packet equations (product of readings = 1
along each row and column of the packet array).
  1. Distinct labels: the integer character lattice supported on a set S of cells
     is nonzero iff S contains an edge cut; all cuts by size; the 3-edge cuts are
     exactly the six stars; for (r, s) row/column vertices on one side the cut size
     is 3(r+s) - 2rs.
  2. Consequences: no character with support of size <= 2; the chord character
     pattern (1,1,2) never fits a star; minimal cuts that are not stars have
     size 4 or 5.
  3. One repeated label (cells 0,1 equal; labels 1,1,2/3,4,5/6,7,8): the general
     solution, its integrality, proportional pairs, minimal dependencies of size
     <= 4 among the eight columns, and all signed chord characters
     +-e_P +-e_Q +-2 e_S (P,Q,S distinct labels) in the rational row span.
Usage: python3 -B part4_incidence_check.py
"""
from itertools import combinations, product
from fractions import Fraction

ROWS = [(0, 1, 2), (3, 4, 5), (6, 7, 8)]
COLS = [(0, 3, 6), (1, 4, 7), (2, 5, 8)]
PACKETS = ROWS + COLS


def rank(rows):
    M = [[Fraction(x) for x in r] for r in rows]
    rk = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def in_rowspace(rows, v):
    return rank(rows + [v]) == rank(rows)


def distinct_labels():
    rows = [[1 if c in p else 0 for c in range(9)] for p in PACKETS]
    # characters supported in S: the row space restricted to vectors vanishing off S
    def supported(S):
        off = [c for c in range(9) if c not in S]
        # dimension of {x in rowspace : x_c = 0 for c off S} = rank(rows) - rank of rows restricted to off
        return rank(rows) - rank([[r[c] for c in off] for r in rows]) if off else rank(rows)
    # cuts: boundary of a vertex set A (row vertices 0..2, col vertices 3..5)
    cuts = {}
    for mask in range(1, 63):
        A = {v for v in range(6) if mask >> v & 1}
        if len(A) == 6:
            continue
        cut = frozenset(3 * i + j for i in range(3) for j in range(3) if ((i in A) != ((3 + j) in A)))
        r = sum(1 for v in A if v < 3)
        s = len(A) - r
        assert len(cut) == 3 * (r + s) - 2 * r * s
        cuts[cut] = len(cut)
    min_size = min(cuts.values())
    three = [c for c, n in cuts.items() if n == 3]
    stars = [frozenset(p) for p in PACKETS]
    assert min_size == 3 and set(three) == set(stars)
    for k in range(0, 10):
        for S in combinations(range(9), k):
            has_char = supported(set(S)) > 0
            contains_cut = any(c <= set(S) for c in cuts)
            assert has_char == contains_cut, S
    sizes = sorted({n for n in cuts.values()})
    print("distinct labels: character supported in S <=> S contains a cut; cut sizes", sizes,
          "; 3-edge cuts = the six stars; no character on <= 2 cells")
    # chord pattern coefficients (1,1,2) on three cells never lies in the row span
    for S in combinations(range(9), 3):
        for coeffs in product((1, -1), (1, -1), (2, -2)):
            for perm in set(__import__("itertools").permutations(coeffs)):
                v = [0] * 9
                for c, a in zip(S, perm):
                    v[c] = a
                assert not in_rowspace(rows, v)
    print("distinct labels: no (1,1,2)-pattern chord character on any three cells")


def repeated_label():
    # labels: cell -> label index (1-based); board (1,1,2 / 3,4,5 / 6,7,8)
    lab = [1, 1, 2, 3, 4, 5, 6, 7, 8]
    rows = [[sum(1 for c in p if lab[c] == L) for L in range(1, 9)] for p in PACKETS]
    sol = lambda a, b, c: [a, -2 * a, b, c, -b - c, -a - b, -a - c, 2 * a + b + c]
    # the stated parametrisation solves all six equations and spans the kernel
    for a, b, c in product(range(-2, 3), repeat=3):
        x = sol(a, b, c)
        assert all(sum(r[i] * x[i] for i in range(8)) == 0 for r in rows)
    assert 8 - rank(rows) == 3
    cols = [sol(1, 0, 0), sol(0, 1, 0), sol(0, 0, 1)]
    vec = [tuple(cols[t][i] for t in range(3)) for i in range(8)]   # column i in (a,b,c)-space
    print("repeated label: columns in (a,b,c) coordinates:", vec)
    # proportional pairs
    prop = [(i + 1, j + 1) for i, j in combinations(range(8), 2) if rank([list(vec[i]), list(vec[j])]) < 2]
    print("  proportional pairs:", prop)
    # minimal dependent subsets of size 3 and 4
    def dependent(I):
        return rank([list(vec[i]) for i in I]) < len(I)
    minimal = []
    for k in (2, 3, 4):
        for I in combinations(range(8), k):
            if dependent(I) and not any(set(J) <= set(I) for J in minimal):
                minimal.append(I)
    m3 = sorted("".join(str(i + 1) for i in I) for I in minimal if len(I) == 3)
    m4 = [I for I in minimal if len(I) == 4]
    all4 = [I for I in combinations(range(8), 4) if not any(set(J) <= set(I) for J in minimal if len(J) < 4)]
    print("  minimal 3-dependencies:", m3)
    print("  minimal 4-dependencies are exactly the 4-sets containing no smaller dependency:",
          len(m4) == len(all4) and set(m4) == set(all4), f"({len(m4)} sets)")
    # signed chord characters +-e_P +-e_Q +-2e_S with distinct labels, in the row span
    found = []
    for P, Q, S in product(range(8), repeat=3):
        if len({P, Q, S}) < 3 or P > Q:
            continue
        for sp, sq, ss in product((1, -1), repeat=3):
            x = [0] * 8
            x[P] += sp; x[Q] += sq; x[S] += 2 * ss
            # a character x on labels is forced iff sum_i x_i * column_i = 0
            if all(sum(x[i] * vec[i][t] for i in range(8)) == 0 for t in range(3)):
                found.append(((sp, P + 1), (sq, Q + 1), (2 * ss, S + 1)))
    norm = sorted({tuple(sorted(f)) for f in found})
    print("  forced chord characters (sign, label):", norm)


if __name__ == "__main__":
    distinct_labels()
    repeated_label()
