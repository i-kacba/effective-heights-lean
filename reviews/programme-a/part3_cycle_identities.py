"""Symbolic checks of the identities behind PART3's three-cycle and rectangle exclusions.

Three-cycle c = r + 1 (unit cells a_i at (i, i+1)).  Off cells: e_i^+ = cell (i+1, i), the
forward root from row i+1 to the unit column of row i-1, and e_i^- = cell (i-1, i+2) = (i-1, i-1),
the reverse root (indices mod 3).  The packet omitting row i has paired products
x_i = a_{i-1} e_i^+ (column i, designated), y_i = a_{i+1} e_i^- (column i+2) and
c_i = product in column i+1.  Checked here:
  (1) the labelling covers the six off cells once, c_i = e_{i+1}^+ e_{i-1}^-, and the conic
      x(y+c) = y^2+yc+c^2 equals (x-y)(y+c) - c^2;
  (2) the semi-magic sums give z_i - (e_i^-)^3 = L and a_i^3 = C + z_i, with z_i = (e_i^+)^3;
  (3) x_i^3 - y_i^3 = (z_{i-1} - z_{i+1}) z_i + a_{i+1}^3 L under (2).
Rectangle (relabelled limit [[0,0,0],[1,0,-1],[-1,0,1]]):
  (4) with a = 1 and the six line sums, (ac)^3 - (bd)^3 = v^3 - w^3 - (S - v^3)(v^3 - q^3), and
      S - v^3 = u^3 + w^3; the first-row conic equals (ac - bd)(vw + bd) - (vw)^2.
Usage: python3 part3_cycle_identities.py
"""

from sympy import expand, symbols

ap = symbols("a0:3")
ep = symbols("ep0:3")    # e_i^+
em = symbols("em0:3")    # e_i^-
g = {}
for i in range(3):
    g[(i, (i + 1) % 3)] = ap[i]
for i in range(3):
    g[((i + 1) % 3, i)] = ep[i]                 # forward root: row i+1, column i
    g[((i - 1) % 3, (i - 1) % 3)] = em[i]       # reverse root: row i-1, column i-1
assert len(g) == 9, "the labelling must cover all nine cells exactly once"

for i in range(3):
    s, t = (i + 1) % 3, (i - 1) % 3
    P = [g[(s, j)]*g[(t, j)] for j in range(3)]
    x, y, c = P[i], P[(i + 2) % 3], P[(i + 1) % 3]
    assert expand(x - ap[(i - 1) % 3]*ep[i]) == 0
    assert expand(y - ap[(i + 1) % 3]*em[i]) == 0
    assert expand(c - ep[(i + 1) % 3]*em[(i - 1) % 3]) == 0
    # designated slot is column i: off slots are columns i+1 (forward) and i-1 (backward)
    a_, b_, c_ = P[(i + 1) % 3], P[(i - 1) % 3], P[i]
    conic = c_*(a_ + b_) - a_**2 - a_*b_ - b_**2
    assert expand(conic - ((x - y)*(y + c) - c**2)) == 0
print("(1) labelling, products and conic form verified")

# (2): impose the six line sums by expressing the unit cubes and the reverse cubes
Ls, Cs = symbols("L C")
z = [e**3 for e in ep]
sub = {}
A3 = [Cs + z[i] for i in range(3)]
W3 = [z[i] - Ls for i in range(3)]
rows = [sum((A3[i] if (r, c) == (i, (i + 1) % 3) else 0) for i in range(3))
        for r in range(3) for c in range(3)]


def cube(cell):
    r, c = cell
    for i in range(3):
        if cell == (i, (i + 1) % 3):
            return A3[i]
        if cell == ((i + 1) % 3, i):
            return z[i]
        if cell == ((i - 1) % 3, (i - 1) % 3):
            return W3[i]


line_sums = [expand(sum(cube((r, c)) for c in range(3))) for r in range(3)] + \
            [expand(sum(cube((r, c)) for r in range(3))) for c in range(3)]
assert all(expand(s_ - line_sums[0]) == 0 for s_ in line_sums)
print("(2) with a_i^3 = C + z_i and (e_i^-)^3 = z_i - L all six line sums agree:", line_sums[0])

for i in range(3):
    x3 = A3[(i - 1) % 3]*z[i]
    y3 = A3[(i + 1) % 3]*W3[i]
    rhs = (z[(i - 1) % 3] - z[(i + 1) % 3])*z[i] + A3[(i + 1) % 3]*Ls
    assert expand(x3 - y3 - rhs) == 0
print("(3) x_i^3 - y_i^3 = (z_{i-1} - z_{i+1}) z_i + a_{i+1}^3 L verified")

P3, Q3, U3, V3 = symbols("P3 Q3 U3 V3")
S = P3 + U3 + Q3
W3r = S - U3 - V3
B3r = S - 1 - V3
C3r = S - P3 - 1
D3r = S - Q3 - B3r
assert expand(C3r + W3r + D3r - S) == 0
assert expand(1*C3r - B3r*D3r - (V3 - W3r - (S - V3)*(V3 - Q3))) == 0
assert expand((S - V3) - (U3 + W3r)) == 0
ac, bd, vw = symbols("ac bd vw")
assert expand(ac*(vw + bd) - vw**2 - vw*bd - bd**2 - ((ac - bd)*(vw + bd) - vw**2)) == 0
print("(4) rectangle identities verified")
