"""Referee check for claim 4 (the sample rank-three and rank-five lattices).

Marks follow the convention of ranks.gp: the mark at slot (r, c) of the mark
array omits row r and column c of the semi-magic root grid, has abscissa
4 * (product of the four retained roots) and ordinate 4 * (a^3 - b^3 - c^3),
where a^3 is the product of the two retained cube values in the omitted column.

(1) On a cyclic Latin root grid g_rc = s_{c-r} (the all-phases-one component
    named in the report) list all exact equalities between marks.
(2) In Cayley coordinates w (row and column products equal to one) solve the
    exact identity conditions of R_3 = <e_{0j} - e_{1,j+1}> symbolically and
    compare with the report's "w_{2j} = w_{0,j+2}" and R_5 as printed.
"""

from fractions import Fraction
from itertools import product

import sympy as sp


def marks(g):
    out = {}
    for r, c in product(range(3), repeat=2):
        rr = [i for i in range(3) if i != r]
        cc = [k for k in range(3) if k != c]
        x = 4 * g[rr[0]][cc[0]] * g[rr[0]][cc[1]] * g[rr[1]][cc[0]] * g[rr[1]][cc[1]]
        col = lambda k: g[rr[0]][k] ** 3 * g[rr[1]][k] ** 3
        y = 4 * (col(c) - sum(col(k) for k in cc))
        out[(r, c)] = (x, y)
    return out


s = (2, 3, 7)
latin = [[s[(c - r) % 3] for c in range(3)] for r in range(3)]
Z = marks(latin)
B = {pt[1] ** 2 - pt[0] ** 3 for pt in Z.values()}
assert len(B) == 1
print("(1) Latin grid", latin, "all marks on y^2 = x^3 +", B.pop())
equal = sorted((a, b) for a in Z for b in Z if a < b and Z[a] == Z[b])
print("    equal mark pairs:", equal)
print("    R_3 relations Z_{0j} = Z_{1,j+1}:", all(Z[(0, j)] == Z[(1, (j + 1) % 3)] for j in range(3)))
print("    Z_{2j} = Z_{0,j+1} for all j:      ", all(Z[(2, j)] == Z[(0, (j + 1) % 3)] for j in range(3)))
print("    Z_{2j} = Z_{0,j+2} (report's R_5): ", [Z[(2, j)] == Z[(0, (j + 2) % 3)] for j in range(2)])

# (2) Cayley coordinates.  Row 0 = (u0, u1, u2) with u0*u1*u2 = 1.
u0, u1 = sp.symbols("u0 u1")
u2 = 1 / (u0 * u1)
row0 = [u0, u1, u2]
row1 = [None] * 3
for jj in range(3):
    row1[(jj + 1) % 3] = row0[jj]          # Z_{0j} = Z_{1,j+1}
row2 = [sp.simplify(1 / (row0[c] * row1[c])) for c in range(3)]  # column products one
print("(2) forced last row:", row2)
print("    w_{2j} - w_{0,j+1}:", [sp.simplify(row2[jj] - row0[(jj + 1) % 3]) for jj in range(3)])
print("    w_{2j} - w_{0,j+2}:", [sp.simplify(row2[jj] - row0[(jj + 2) % 3]) for jj in range(3)])
# R_5 as printed adds w_{20} = w_{02} and w_{21} = w_{00}
sol = sp.solve([sp.numer(sp.together(row2[0] - row0[2])),
                sp.numer(sp.together(row2[1] - row0[0]))], [u0, u1], dict=True)
print("    R_5 as printed forces (u0, u1, u2) in:", [(t[u0], t[u1], sp.simplify(u2.subs(t))) for t in sol])
