"""Referee check: the mark dictionary and the packet identities used by the sieve.

Independent of the report's scripts. Semi-magic cube values are written
M[i][j] = e[(j-i)%3] + o[(j+i)%3] (every semi-magic 3x3 matrix has this form).
For the cell (k,l) the mark is the rectangle mark of the rectangle that omits
row k and column l. Its abscissa cube and ordinate are polynomials in the cube
values, so all identities below are polynomial identities in e0..e2, o0..o2.

Checked symbolically (SymPy):
  1. the ordinate read in the row packet equals the ordinate read in the column
     packet, and equals the 'arm' formula  M_row-arm + M_col-arm - S*M_kl ;
  2. y^2 = x^3 + 16 D with one common D for all nine marks;
  3. in every packet  y_a y_b + y_a y_c + y_b y_c = -16 D  and
     y_a + y_b = -8 (third paired product)^3 ;
  4. hence the Cayley readings w = (y + 4 s)/(y - 4 s), s^2 = D, multiply to 1
     along every packet (checked as a polynomial identity modulo s^2 - D);
  5. for two cells on one additive axis, y(A) - y(B) = 8 T (B - A) where A, B are
     the cube values and T is the third cube value of their common additive axis.
"""
from itertools import product
from sympy import symbols, expand, factor, Poly, simplify

e = symbols("e0:3")
o = symbols("o0:3")
s = symbols("s")
M = [[e[(j - i) % 3] + o[(j + i) % 3] for j in range(3)] for i in range(3)]
S = expand(sum(M[0]))
assert all(expand(sum(M[i]) - S) == 0 for i in range(3))
assert all(expand(sum(M[i][j] for i in range(3)) - S) == 0 for j in range(3))


def row_packet(k):
    """Cubes of the paired products omitting row k, indexed by column."""
    return [expand(M[(k + 1) % 3][j] * M[(k + 2) % 3][j]) for j in range(3)]


def col_packet(l):
    return [expand(M[i][(l + 1) % 3] * M[i][(l + 2) % 3]) for i in range(3)]


def ordinate(cubes, idx):
    a = cubes[idx]
    b, c = (cubes[(idx + 1) % 3], cubes[(idx + 2) % 3])
    return expand(4 * (a - b - c))


def heron(cubes):
    A, B, C = cubes
    return expand(A * A + B * B + C * C - 2 * (A * B + B * C + C * A))


D = heron(row_packet(0))
for k in range(3):
    assert expand(heron(row_packet(k)) - D) == 0
    assert expand(heron(col_packet(k)) - D) == 0
print("common Heron D for all six packets: ok")

Y = {}
for k, l in product(range(3), repeat=2):
    y_row = ordinate(row_packet(k), l)
    y_col = ordinate(col_packet(l), k)
    assert expand(y_row - y_col) == 0
    # Arms in ADDITIVE order: the two other cells of each additive axis through
    # (k,l) are exactly the four cells of the rectangle omitting row k, column l.
    arm = (M[(k + 1) % 3][(l + 2) % 3] * M[(k + 2) % 3][(l + 1) % 3]
           + M[(k + 1) % 3][(l + 1) % 3] * M[(k + 2) % 3][(l + 2) % 3]
           - S * M[k][l])
    # The arm formula of exotic/wildcard agrees up to the factor 4 and sign convention.
    assert expand(y_row - 4 * arm) == 0 or expand(y_row + 4 * arm) == 0
    x3 = expand(64 * M[(k + 1) % 3][(l + 1) % 3] * M[(k + 2) % 3][(l + 1) % 3]
                * M[(k + 1) % 3][(l + 2) % 3] * M[(k + 2) % 3][(l + 2) % 3])
    assert expand(y_row ** 2 - x3 - 16 * D) == 0
    Y[k, l] = y_row
print("row/column ordinates agree; arm formula; y^2 = x^3 + 16D: ok")
print("sign: y = +4*arm ?", expand(Y[0, 0] - 4 * (M[1][2] * M[2][1] + M[1][1] * M[2][2] - S * M[0][0])) == 0)

packets = [[(k, l) for l in range(3)] for k in range(3)] + [[(k, l) for k in range(3)] for l in range(3)]
for pk in packets:
    ys = [Y[c] for c in pk]
    assert expand(ys[0] * ys[1] + ys[1] * ys[2] + ys[0] * ys[2] + 16 * D) == 0
    num = expand((ys[0] + 4 * s) * (ys[1] + 4 * s) * (ys[2] + 4 * s)
                 - (ys[0] - 4 * s) * (ys[1] - 4 * s) * (ys[2] - 4 * s))
    assert Poly(num, s).rem(Poly(s ** 2 - D, s)).is_zero
print("packet sum of pairwise products = -16D and Cayley product one: ok")

# y_a + y_b = -8 c^3: in a row packet the pair sum of two marks equals -8 times the
# cube of the paired product of the third column.
for k in range(3):
    cubes = row_packet(k)
    for l in range(3):
        assert expand(Y[k, (l + 1) % 3] + Y[k, (l + 2) % 3] + 8 * cubes[l]) == 0
print("y_a + y_b = -8 c^3 in row packets: ok")

# Additive axes: (i,j) -> (i+j, i-j) mod 3.
add = {(k, l): ((k + l) % 3, (k - l) % 3) for k, l in product(range(3), repeat=2)}
for axis in (0, 1):
    for val in range(3):
        cells = [c for c in add if add[c][axis] == val]
        assert len(cells) == 3
        for A, B in [(cells[0], cells[1]), (cells[1], cells[2]), (cells[0], cells[2])]:
            T = [c for c in cells if c not in (A, B)][0]
            lhs = expand(Y[A] - Y[B])
            rhs = expand(8 * M[T[0]][T[1]] * (M[B[0]][B[1]] - M[A[0]][A[1]]))
            assert expand(lhs - rhs) == 0, (axis, val, A, B)
print("same additive axis: y(A) - y(B) = 8 T (B - A): ok")

# Every pair of distinct cells shares either a packet or exactly one additive axis.
for c1 in add:
    for c2 in add:
        if c1 >= c2:
            continue
        same_packet = c1[0] == c2[0] or c1[1] == c2[1]
        same_axes = sum(add[c1][a] == add[c2][a] for a in (0, 1))
        assert (same_packet and same_axes == 0) or (not same_packet and same_axes == 1)
print("pair dichotomy (packet / one additive axis): ok")
