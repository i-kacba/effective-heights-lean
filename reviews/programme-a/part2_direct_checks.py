"""Direct implementations, written from the definitions, of the finite enumerations of PART2
whose completeness carries a proof.  No code is shared with the author's scripts.

1. Scalar footprints (section 4).  The normalised mark image V is the closure of the full cubic
   Kummer preimage of the Cayley torus T = {w in G_m^9 : products over each mark row and
   column equal 1}; edges of K_{3,3} are marks (r,c).
   - Order two: points of V in E[2]^9.  Readings w = 1 (origin) or w = -1 (two-torsion,
     three abscissae x^3 = -16).  The -1 entries form an even subgraph of K_{3,3}.
   - Order three: points of V in E[1-omega]^9 = {O,(0,4),(0,-4)}^9, readings 1, oo, 0.  A
     point with zeros on S0 and poles on Soo lies in the closure of T iff some real
     circulation is >0 on S0, <0 on Soo, 0 elsewhere, iff the digraph (S0 oriented
     row->column, Soo column->row) has every edge on a directed cycle.
   - Fibre of a relation matrix R (integer rows): sum_i R_ji P_i = O, computed in
     E[2] = F_2^2 and E[1-omega] = Z/3.
2. Direct point count over F_p, p = 2 mod 3, in semi-magic order from the definition: equal
   row and column sums of cubes, nonzero cells, D != 0, and in each omitted row r the mixed
   conic c(a+b) = a^2+ab+b^2 on the paired products (c the diagonal slot) for some cube-root
   phases.  (a) direct_count: F_p-rational roots, nine distinct cells (the physical-type
   points; none expected below large p).  (b) direct_value_count: all F_p-points of the
   value curve off the circulant Latin component, to be compared with the author's additive
   count (smooth + singular) and with the unoriented torus count.
3. Signed semi-magic squares of cubes with all |roots| <= B, nine distinct nonzero entries:
   direct row-sum enumeration (not the additive gap method).

Usage: python3 part2_direct_checks.py
"""

import sys
from itertools import combinations, permutations, product
from math import gcd

EDGES = [(r, c) for r in range(3) for c in range(3)]   # mark (r,c) = edge row r - column c


# ------------------------------------------------------------------ 1. footprints
def even_subgraphs():
    for bits in product((0, 1), repeat=9):
        if all(sum(bits[3*r + c] for c in range(3)) % 2 == 0 for r in range(3)) and \
           all(sum(bits[3*r + c] for r in range(3)) % 2 == 0 for c in range(3)):
            yield bits


def totally_cyclic(signs):
    """signs[e] in {0, +1 (row->col), -1 (col->row)}; every used edge on a directed cycle."""
    adj = {}
    for (r, c), s in zip(EDGES, signs):
        if s == 1:
            adj.setdefault(("r", r), []).append(("c", c))
        elif s == -1:
            adj.setdefault(("c", c), []).append(("r", r))

    def reach(a, b):
        seen, stack = {a}, [a]
        while stack:
            u = stack.pop()
            if u == b:
                return True
            for v in adj.get(u, []):
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        return False

    for (r, c), s in zip(EDGES, signs):
        if s == 1 and not reach(("c", c), ("r", r)):
            return False
        if s == -1 and not reach(("r", r), ("c", c)):
            return False
    return True


# E[2] \ {O} = the three nonzero vectors of F_2^2
TWO = [(1, 0), (0, 1), (1, 1)]


def order_two_points():
    for sub in even_subgraphs():
        support = [i for i in range(9) if sub[i]]
        for vals in product(TWO, repeat=len(support)):
            point = [(0, 0)]*9
            for i, v in zip(support, vals):
                point[i] = v
            yield point


def order_three_points():
    for signs in product((0, 1, -1), repeat=9):
        if totally_cyclic(signs):
            yield list(signs)           # label in Z/3: 0 = O, +-1 = the two flexes


def in_fibre_two(point, R):
    for row in R:
        a = sum(c*point[i][0] for i, c in enumerate(row)) % 2
        b = sum(c*point[i][1] for i, c in enumerate(row)) % 2
        if a or b:
            return False
    return True


def in_fibre_three(point, R):
    return all(sum(c*point[i] for i, c in enumerate(row)) % 3 == 0 for row in R)


def three_conic_words():
    """Row r of the mark array: +1 at the off slots (r,r+-1), -1 at the diagonal (r,r)."""
    R = []
    for r in range(3):
        row = [0]*9
        for c in range(3):
            row[3*r + c] = -1 if c == r else 1
        R.append(row)
    return R


EXAMPLE = [[1, 0, 0, 0, 0, -1, -1, 2, -1], [0, 1, 0, 0, 0, 0, 0, 1, 1],
           [0, 0, 1, 0, 0, -1, -1, 2, -3], [0, 0, 0, 1, 0, -2, 2, 1, 1],
           [0, 0, 0, 0, 1, -2, -3, 2, -2]]


def footprints():
    two = list(order_two_points())
    three = list(order_three_points())
    print(f"footprints on V: order two {len(two)}, order three {len(three)}, order six 1 (origin)")
    R3 = three_conic_words()
    print("three-conic zero fibre: order two", sum(in_fibre_two(p, R3) for p in two),
          "order three", sum(in_fibre_three(p, R3) for p in three))
    print("rank-five example fibre: order two", sum(in_fibre_two(p, EXAMPLE) for p in two),
          "order three", sum(in_fibre_three(p, EXAMPLE) for p in three))


# ------------------------------------------------------------------ 2. direct point count
def direct_count(p):
    assert p % 3 == 2
    k = pow(3, -1, p - 1)
    root = [pow(v, k, p) for v in range(p)]
    total = 0
    for v01, v02, v10, v11 in product(range(p), repeat=4):
        S = (1 + v01 + v02) % p
        v12 = (S - v10 - v11) % p
        v20 = (S - 1 - v10) % p
        v21 = (S - v01 - v11) % p
        v22 = (S - v02 - v12) % p
        vals = (1, v01, v02, v10, v11, v12, v20, v21, v22)
        if 0 in vals or len(set(vals)) < 9:
            continue
        g = [[root[vals[3*r + c]] for c in range(3)] for r in range(3)]
        ok = True
        for r in range(3):
            s, u = [i for i in range(3) if i != r]
            prod_ = [g[s][c]*g[u][c] % p for c in range(3)]
            a, b, c = prod_[(r + 1) % 3], prod_[(r - 1) % 3], prod_[r]
            if (c*(a + b) - a*a - a*b - b*b) % p:
                ok = False
                break
        if not ok:
            continue
        s, u = 1, 2
        P = [g[s][c]*g[u][c] % p for c in range(3)]
        a3, b3, c3 = (x**3 % p for x in P)
        if ((a3 - b3 - c3)**2 - 4*b3*c3) % p == 0:
            continue
        total += 1
    return total


def direct_value_count(p):
    """F_p-points of the VALUE curve (image of the root locus under cubing), p = 2 mod 3:
    a semi-magic cube grid lies on it iff for every omitted row some cube-root phases make
    the root conic hold.  Phases live in F_{p^2} = F_p(omega); only the phases of a and b
    relative to c matter (the conic is homogeneous), and section 5 shows that per-packet
    choices are realised simultaneously (J - I is invertible mod 3 in each column)."""
    assert p % 3 == 2
    k = pow(3, -1, p - 1)
    root = [pow(v, k, p) for v in range(p)]

    def mul(x, y):                      # (x0 + x1 w)(y0 + y1 w), w^2 = -1 - w
        return ((x[0]*y[0] - x[1]*y[1]) % p, (x[0]*y[1] + x[1]*y[0] - x[1]*y[1]) % p)

    W = [(1, 0), (0, 1), (p - 1, p - 1)]          # 1, w, w^2
    total = 0
    for v01, v02, v10, v11 in product(range(p), repeat=4):
        S = (1 + v01 + v02) % p
        v12 = (S - v10 - v11) % p
        v20 = (S - 1 - v10) % p
        v21 = (S - v01 - v11) % p
        v22 = (S - v02 - v12) % p
        vals = (1, v01, v02, v10, v11, v12, v20, v21, v22)
        if 0 in vals:
            continue
        # drop the circulant Latin component (value depends only on c - r); all other
        # points of the residual curve count, including those with one repeated cell
        if all(vals[3*r + c] == vals[(c - r) % 3] for r in range(3) for c in range(3)):
            continue
        g = [[root[vals[3*r + c]] for c in range(3)] for r in range(3)]
        P0 = [g[1][c]*g[2][c] % p for c in range(3)]
        a3, b3, c3 = (x**3 % p for x in P0)
        if ((a3 - b3 - c3)**2 - 4*b3*c3) % p == 0:
            continue
        ok = True
        for r in range(3):
            s, u = [i for i in range(3) if i != r]
            prod_ = [g[s][c]*g[u][c] % p for c in range(3)]
            a, b, c = prod_[(r + 1) % 3], prod_[(r - 1) % 3], prod_[r]
            hit = False
            for wa in W:
                A = mul((a, 0), wa)
                for wb in W:
                    B = mul((b, 0), wb)
                    lhs = mul((c, 0), ((A[0] + B[0]) % p, (A[1] + B[1]) % p))
                    rhs = [(x + y + z) % p for x, y, z in zip(mul(A, A), mul(A, B), mul(B, B))]
                    if lhs[0] == rhs[0] and lhs[1] == rhs[1]:
                        hit = True
                        break
                if hit:
                    break
            if not hit:
                ok = False
                break
        total += ok
    return total


# ------------------------------------------------------------------ 3. signed scan
def signed_direct(B):
    """Every square (a b c / d e f / g h i): row 0 and column 0 share a and satisfy
    b + c = d + g; then e is free and f, h, i are forced.  Enumerate all of them."""
    cube = {n**3: n for n in range(-B, B + 1) if n}
    vals = sorted(cube)
    pairs = {}
    for b, c in permutations(vals, 2):
        pairs.setdefault(b + c, []).append((b, c))
    found = set()
    for a in vals:
        for s2, lst in pairs.items():
            S = a + s2
            for (b, c) in lst:
                for (d, g) in lst:
                    if len({a, b, c, d, g}) < 5:
                        continue
                    for e in vals:
                        f, h, i = S - d - e, S - b - e, b + e - g
                        if f in cube and h in cube and i in cube:
                            entries = (a, b, c, d, e, f, g, h, i)
                            if len(set(entries)) == 9:
                                roots = [cube[x] for x in entries]
                                if gcd(*roots) == 1:
                                    found.add(tuple(sorted(roots)))
    return found


if __name__ == "__main__":
    footprints()
    for p in map(int, sys.argv[1:] or ["11", "17", "23", "29", "41"]):
        print(f"p={p}: direct nine-distinct points with F_p roots {direct_count(p)}; "
              f"direct F_p-points of the value curve off the Latin component "
              f"{direct_value_count(p)}", flush=True)
    for B in (12, 25):
        f = signed_direct(B)
        print(f"signed semi-magic squares of cubes, |roots| <= {B}, nine distinct nonzero "
              f"entries, primitive (as root multisets): {len(f)}")
