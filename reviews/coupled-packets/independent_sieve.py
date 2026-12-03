"""Referee's independent re-enumeration of the Delta <= 3 boards (coupled-packets, section 5).

Differences from the report's scripts (lattice_sieve.py, short_boards.py):
  * labels are enumerated in actual lattice coordinates, in the GL2(Z) normal
    frames v1 = (g, 0), v2 = (beta, Delta/g), 0 <= beta < Delta/g, not in Cramer
    numerators over Hermite normal forms;
  * boards are assembled by row-pair completion over the whole frame, with no
    lexicographic row conventions;
  * orbits under GL2(Z) x (row perms x column perms x transpose) are identified by
    the 9x9 matrix of pairwise determinants (complete invariant for spanning
    configurations that generate the same lattice), minimised over the 72 grid
    symmetries and a global sign;
  * the word classification is by absolute values and sign pattern, written from
    the identity table of classical/packet-rank2 section 2, not copied.

Hypotheses encoded (exactly those of the report's exclusion):
  marks generate a torsion-free group of rank two (labels = points), the largest
  absolute pair determinant in the generated lattice is Delta, every rank-two
  packet word has sup-norm <= 2, rank-one packets need a repeated mark, at most
  one equal pair (inside one packet), at most two opposite pairs.

Usage: python3 -B independent_sieve.py [Delta]   (default 3; Delta = 1, 2 also run)
Prints the maximum label count, the number of orbits before the sign/axis screen,
the survivors, and writes survivors to out/independent_survivors.txt.
"""
import sys
from itertools import combinations, permutations, product
from math import gcd

ANY_WORD = False


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def neg(v):
    return (-v[0], -v[1])


def unoriented(v):
    return v if (v[0] > 0 or (v[0] == 0 and v[1] > 0)) else neg(v)


def word_type(a, b, c):
    """Classify a packet (ordered triple of signed labels). Returns (type, word) or None."""
    if a == neg(b) or b == neg(c) or a == neg(c):
        return None                      # y_a + y_b = -8 c^3 != 0: no opposites in a packet
    if a == b == c:
        return None                      # all-equal packet: twist y^2 = x^3 - 48 has rank one
    w = (det(b, c), det(c, a), det(a, b))
    g = gcd(*w)
    if g == 0:                           # rank one inside the packet
        return ("rank1-repeat", None) if len({a, b, c}) < 3 else None
    w = tuple(x // g for x in w)
    if max(map(abs, w)) > 2:
        # hypothesis: local word sup-norm <= 2. With --any-word such words are kept
        # as unclassified packets (no sign information), to test the extension.
        return ("unclassified", w) if ANY_WORD else None
    absw = tuple(sorted(map(abs, w)))
    nz = [x for x in w if x]
    if absw == (0, 1, 1):
        return ("equality", w) if nz[0] == -nz[1] else None          # P_a = P_c ; P_a + P_c = O impossible
    if absw == (1, 1, 1):
        return ("A", w) if len({x > 0 for x in w}) == 2 else None     # (1,1,1): no real point
    if absw == (0, 1, 2):
        two = next(x for x in w if abs(x) == 2)
        one = next(x for x in w if abs(x) == 1)
        return ("B", w) if two * one < 0 else None                   # 2P_a + P_c = O: Fermat
    if absw == (1, 1, 2):
        two = next(x for x in w if abs(x) == 2)
        ones = [x for x in w if abs(x) == 1]
        if ones[0] == ones[1] and ones[0] * two < 0:
            return ("C", w)                                          # 2P_a = P_b + P_c, line a = b + c
        return None                                                  # (-2,-1,1) genus one, (2,1,1) positive coeffs
    if absw == (1, 2, 2):
        return ("D/octic", w)                                        # all sign patterns undetermined or realised
    return None                                                      # (0,0,1) torsion mark; non-primitive impossible


def frames(delta):
    for g in range(1, delta + 1):
        if delta % g:
            continue
        gamma = delta // g
        for beta in range(gamma):
            yield (g, 0), (beta, gamma)


def frame_vectors(v1, v2, delta):
    g, gamma, beta = v1[0], v2[1], v2[0]
    out = set()
    for y in range(-gamma, gamma + 1):
        for x in range(-3 * delta - 3, 3 * delta + 4):
            v = (x, y)
            if v == (0, 0):
                continue
            if abs(det(v1, v)) <= delta and abs(det(v, v2)) <= delta:
                out.add(unoriented(v))
    return sorted(out)


def max_clique(vectors, delta, must):
    best = 0
    def rec(chosen, cand):
        nonlocal best
        best = max(best, len(chosen))
        for i, v in enumerate(cand):
            if len(chosen) + len(cand) - i <= best:
                return
            rec(chosen + [v], [w for w in cand[i + 1:] if abs(det(v, w)) <= delta])
    start = [v for v in vectors if v not in must and all(abs(det(v, m)) <= delta for m in must)]
    rec(list(must), start)
    return best


CELLS = [(r, c) for r in range(3) for c in range(3)]
ADD = [((r + c) % 3, (r - c) % 3) for r, c in CELLS]
SYMS = []
for rp in permutations(range(3)):
    for cp in permutations(range(3)):
        for tr in (False, True):
            perm = []
            for r, c in CELLS:
                rr, cc = rp[r], cp[c]
                if tr:
                    rr, cc = cc, rr
                perm.append(3 * rr + cc)
            SYMS.append(perm)


def canonical(board):
    best = None
    for perm in SYMS:
        nb = [None] * 9
        for i, j in enumerate(perm):
            nb[j] = board[i]
        dm = tuple(det(nb[i], nb[j]) for i in range(9) for j in range(i + 1, 9))
        for eps in (1, -1):
            key = tuple(eps * x for x in dm)
            if best is None or key < best:
                best = key
    return best


def packets_of(board):
    rows = [[3 * r + c for c in range(3)] for r in range(3)]
    cols = [[3 * r + c for r in range(3)] for c in range(3)]
    return rows, cols


def global_ok(board, delta):
    dets = [det(board[i], board[j]) for i in range(9) for j in range(i + 1, 9)]
    if max(map(abs, dets)) != delta or gcd(*dets) != 1:
        return False
    equal = [(i, j) for i in range(9) for j in range(i + 1, 9) if board[i] == board[j]]
    opp = [(i, j) for i in range(9) for j in range(i + 1, 9) if board[i] == neg(board[j])]
    if len(equal) > 1 or len(opp) > 2:
        return False
    for i, j in equal:                   # equal marks must share a packet
        if CELLS[i][0] != CELLS[j][0] and CELLS[i][1] != CELLS[j][1]:
            return False
    rows, cols = packets_of(board)
    types_r = [word_type(*[board[k] for k in p])[0] for p in rows]
    types_c = [word_type(*[board[k] for k in p])[0] for p in cols]
    allt = types_r + types_c
    if "A" in allt and "C" in allt:
        return False
    for t in ("A", "C"):
        if allt.count(t) > 2 or (t in types_r and t in types_c):
            return False
    return True


def sign_screen(board):
    rows, cols = packets_of(board)
    signs = set()
    forced = {}
    for p in rows + cols:
        t, w = word_type(*[board[k] for k in p])
        if t == "A":
            signs.add(-1)
            slot = next(k for k in range(3) if all(w[k] * w[m] < 0 for m in range(3) if m != k))
        elif t == "C":
            signs.add(1)
            slot = next(k for k in range(3) if abs(w[k]) == 2)
        else:
            continue
        for k in range(3):
            if forced.get(p[k], k == slot) != (k == slot):
                return False
            forced[p[k]] = (k == slot)
    if len(signs) == 2:
        return False
    equal = [(i, j) for i in range(9) for j in range(i + 1, 9) if board[i] == board[j]]
    opp = [(i, j) for i in range(9) for j in range(i + 1, 9) if board[i] == neg(board[j])]
    opp_axes = []
    for i, j in opp:
        shared = [a for a in (0, 1) if ADD[i][a] == ADD[j][a]]
        assert len(shared) == 1          # opposite marks never share a packet (word_type)
        opp_axes.append((shared[0], ADD[i][shared[0]]))
    if len({a for a, _ in opp_axes}) < len(opp_axes):
        return False                     # at most one abscissa collision per additive family
    for size in range(4):
        if signs == {1} and size != 3:
            continue
        for S in combinations(range(9), size):
            S = set(S)
            if any((k in S) != v for k, v in forced.items()):
                continue
            if any(CELLS[i][0] == CELLS[j][0] or CELLS[i][1] == CELLS[j][1] for i, j in combinations(S, 2)):
                continue                 # at most one positive ordinate per packet
            if any((i in S) == (j in S) for i, j in opp):
                continue
            if any((i in S) != (j in S) for i, j in equal):
                continue
            for ro in permutations(range(3)):
                for co in permutations(range(3)):
                    order = (ro, co)
                    if any(order[a][0] != val for a, val in opp_axes):
                        continue         # collisions only on the smallest additive row / column
                    rank = [(ro.index(ADD[k][0]), co.index(ADD[k][1])) for k in range(9)]
                    if any(rank[j][0] <= rank[i][0] and rank[j][1] <= rank[i][1]
                           for i in S for j in range(9) if j not in S):
                        continue         # positive ordinates form a lower set
                    return True
    return False


def boards_in_frame(v1, v2, delta):
    labels = frame_vectors(v1, v2, delta)
    signed = labels + [neg(v) for v in labels]
    compat = {(u, v): abs(det(u, v)) <= delta for u in signed for v in signed}
    triples = [t for t in product(signed, repeat=3)
               if compat[t[0], t[1]] and compat[t[1], t[2]] and compat[t[0], t[2]] and word_type(*t)]
    completions = {}
    for a, b, c in triples:
        completions.setdefault((a, b), []).append(c)
    found = set()
    for r0 in triples:
        if not (r0[0] <= r0[1] <= r0[2]):
            continue                     # column permutation: sort row 0
        for r1 in triples:
            if not all(compat[x, y] for x in r0 for y in r1):
                continue
            cells = list(r0) + list(r1)
            eq = [(i, j) for i in range(6) for j in range(i + 1, 6) if cells[i] == cells[j]]
            if len(eq) > 1 or any(i // 3 != j // 3 and i % 3 != j % 3 for i, j in eq):
                continue                 # one equal pair at most, inside one packet
            if sum(cells[i] == neg(cells[j]) for i in range(6) for j in range(i + 1, 6)) > 2:
                continue
            opts = []
            for j in range(3):
                cand = [z for z in completions.get((r0[j], r1[j]), [])
                        if all(compat[z, x] for x in cells)
                        and all(z != cells[k] or k % 3 == j for k in range(6))]
                opts.append(cand)
            if not all(opts):
                continue
            for r2 in product(*opts):
                if not word_type(*r2):
                    continue
                board = list(r0) + list(r1) + list(r2)
                if not all(compat[board[i], board[j]] for i in range(6, 9) for j in range(i + 1, 9)):
                    continue
                us = {unoriented(v) for v in board}
                if unoriented(v1) not in us or unoriented(v2) not in us:
                    continue
                if not global_ok(board, delta):
                    continue
                found.add(tuple(board))
    return found


def main():
    global ANY_WORD
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    ANY_WORD = "--any-word" in sys.argv
    delta = int(args[0]) if args else 3
    first = int(args[1]) if len(args) > 1 else 1
    suffix = "_anyword" if ANY_WORD else ""
    for d in range(first, delta + 1):
        best = 0
        orbit_rep = {}
        for v1, v2 in frames(d):
            vecs = frame_vectors(v1, v2, d)
            best = max(best, max_clique(vecs, d, [unoriented(v1), unoriented(v2)]))
            for b in boards_in_frame(v1, v2, d):
                orbit_rep.setdefault(canonical(b), b)
        print(f"Delta={d}: max unoriented labels {best}; orbits before sign screen {len(orbit_rep)}", flush=True)
        surv = [b for k, b in sorted(orbit_rep.items()) if sign_screen(b)]
        print(f"Delta={d}: survivors of the sign/axis screen {len(surv)}", flush=True)
        if d == delta:
            with open(f"out/independent_survivors{suffix}_D{d}.txt", "w") as fh:
                for b in surv:
                    print(b)
                    fh.write(repr(tuple(b)) + "\n")


if __name__ == "__main__":
    main()
