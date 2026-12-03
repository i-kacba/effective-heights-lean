"""Referee observation for claim 3 / job 1: on both cyclic Latin root grids the
three mixed-conic equations with diagonal designation coincide, so the
rank-three locus contains a rational curve of repeated-value grids with
positive real (indeed rational) points.  Also checks the torsion-quartic
packet sample used in claim 2."""
import sympy as sp

s0, s1, s2 = sp.symbols("s0 s1 s2", positive=True)
for name, g in (("g_rc = s_(c-r)", lambda r, c: (s0, s1, s2)[(c - r) % 3]),
                ("g_rc = s_(r-c)", lambda r, c: (s0, s1, s2)[(r - c) % 3])):
    conics = []
    for r in range(3):
        a, b, c = (g((r + 1) % 3, k) * g((r + 2) % 3, k) for k in ((r + 1) % 3, (r + 2) % 3, r))
        conics.append(sp.factor(c * (a + b) - a**2 - a * b - b**2))
    print(name, "three conics identical:", conics[0] == conics[1] == conics[2], ";", conics[0])
# rational positive point on the first orientation: s1 = 1, s2 = 2
sol = sp.solve(conics[0].subs({s1: 1, s2: 2}), s0)
print("positive point (s0, s1, s2) =", sol, "(1, 2): repeated cube values")

a, b, c = 366183614348580, 2232736001811420, 2384717461277761
print("torsion-quartic sample on (a^2+ab+b^2)^2 = (a+b)c^3:", (a*a + a*b + b*b) ** 2 == (a + b) * c**3,
      "; scalene:", len({a, b, c}) == 3)
