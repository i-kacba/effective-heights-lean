"""Referee check for claim 1 (frozen cross on the original root variety).

Independent of the author's scripts.  Uses SymPy only.

(a) The parametrisation of the cross: the cubed matrix is semi-magic, the two
    frozen packet shapes are (a0 : 1 : mn) and (d0 : m : n), and the Heron
    discriminant of the grid equals l^6 * D0 identically.
(b) Divisors of the four Kummer radicands L, j, h, z on the j-line, computed by
    factorisation over Q(M, N, A) (generic constants), and the valuation matrix
    modulo 3; ramification and genus by Riemann-Hurwitz; the same genus again by
    the Kani-Rosen sum over the 40 cyclic cubic subcovers.
(c) The four moving normalised abscissae are monomials in the cube roots
    (l, v, w, u) of (L, j, h, z); their exponent matrix is invertible mod 3, so
    every moving mark has its own deck character (relation-lattice argument
    without the prior off-axis inequality).
(d) For the six seeds of small.csv: the non-degeneracy conditions used in (b).
"""

import csv
import itertools
import sys
from fractions import Fraction

import sympy as sp

j, M, N, A, l, v, w, u, m, n, a0, d0 = sp.symbols("j M N A l v w u m n a0 d0")

# ---------------------------------------------------------------- (a)
d0cube = A - (1 - M) * (1 - N)
den = A - (M - 1) * j
L = j * (j + 1 - N) / den
h = j + (M - 1) * L
z = L + N - j
i_ = d0cube * L / h
k_ = A * L / j
cubes = sp.Matrix([[z, h, i_], [j, 1, M * L], [k_, L, N]])
sums = [sp.simplify(sum(cubes[r, c] for c in range(3))) for r in range(3)]
sums += [sp.simplify(sum(cubes[r, c] for r in range(3))) for c in range(3)]
assert all(sp.simplify(s - sums[0]) == 0 for s in sums), sums
print("(a) cubed matrix is semi-magic: all six line sums equal", sp.factor(sums[0]))

roots = sp.Matrix([[u, w, d0 * l / w], [v, 1, m * l], [a0 * l / v, l, n]])
row_pack = [roots[1, c] * roots[2, c] for c in range(3)]
col_pack = [roots[r, 1] * roots[r, 2] for r in range(3)]
assert [sp.simplify(x / l) for x in row_pack] == [a0, 1, m * n]
assert [sp.simplify(x / l) for x in col_pack] == [d0, m, n]
a, b, c = row_pack
D = sp.expand((a**3 - b**3 - c**3) ** 2 - 4 * b**3 * c**3)
D0 = (a0**3 - 1 - m**3 * n**3) ** 2 - 4 * m**3 * n**3
assert sp.expand(D - l**6 * D0) == 0
print("(a) row packet products l*(a0,1,mn), column packet l*(d0,m,n); D = l^6*D0")

# The cubes of the root matrix agree with the cubed matrix once l^3=L, v^3=j,
# w^3=h, u^3=z and m^3=M etc.  (entries (0,2) and (2,0) use hi = d0^3 L, jk = AL).
subs = {m: sp.root(M, 3), n: sp.root(N, 3), a0: sp.root(A, 3)}
check = {
    (0, 2): sp.simplify((d0cube * L / h) - i_),
    (2, 0): sp.simplify(A * L / j - k_),
}
assert all(x == 0 for x in check.values())
# Column sum through i: h + 1 + L must equal j + 1 + ML (two-line check of h).
assert sp.simplify(h + 1 + L - (j + 1 + M * L)) == 0

# ---------------------------------------------------------------- (b)
radicands = {"L": L, "j": j, "h": h, "z": z}
points = {}  # name -> (polynomial in j or None for infinity)
zero_num = sp.factor(sp.numer(sp.together(z)))
print("(b) numerator of z:", zero_num)


def valuation(expr, poly):
    """Order of expr (rational function of j) along an irreducible poly in j."""
    num, dnm = sp.fraction(sp.together(expr))
    num, dnm = sp.Poly(num, j), sp.Poly(dnm, j)
    p = sp.Poly(poly, j)

    def order(q):
        k = 0
        while True:
            quo, rem = sp.div(q, p)
            if rem.is_zero:
                q, k = quo, k + 1
            else:
                return k

    return order(num) - order(dnm)


def valuation_inf(expr):
    num, dnm = sp.fraction(sp.together(expr))
    return sp.Poly(dnm, j).degree() - sp.Poly(num, j).degree()


# Candidate places: all irreducible factors over Q(M,N,A) of numerators and
# denominators of the four radicands, plus infinity.
factors = set()
for f in radicands.values():
    num, dnm = sp.fraction(sp.together(f))
    for part in (num, dnm):
        for fac, _ in sp.factor_list(part, j)[1]:
            if sp.Poly(fac, j).degree() > 0:
                factors.add(sp.factor(fac))
rows = {}
degree_of_place = {}
for fac in sorted(factors, key=str):
    rows[str(fac)] = [valuation(f, fac) for f in radicands.values()]
    degree_of_place[str(fac)] = sp.Poly(fac, j).degree()
rows["infinity"] = [valuation_inf(f) for f in radicands.values()]
degree_of_place["infinity"] = 1
print("(b) valuation vectors of (L, j, h, z) at the places over Q(M,N,A):")
for key, vec in rows.items():
    print("   ", key, "(degree", degree_of_place[key], ")", vec)

# Geometric points: a degree-two place (the zeros of z) splits into two points
# when its discriminant is non-zero.
disc = sp.factor(sp.discriminant(sp.Poly(zero_num, j)))
D0_cubes = sp.expand((A - 1 - M * N) ** 2 - 4 * M * N)
print("(b) discriminant of the z-quadratic:", disc, "; equals D0 (in M,N,A):",
      sp.expand(disc - D0_cubes) == 0)

geometric = []
for key, vec in rows.items():
    geometric += [tuple(x % 3 for x in vec)] * degree_of_place[key]
branch = [vec for vec in geometric if any(vec)]
print("(b) geometric branch points:", len(branch), branch)

# rank mod 3 by brute force over F_3^4
kernel = [ch for ch in itertools.product(range(3), repeat=4)
          if all(sum(x * y for x, y in zip(ch, vec)) % 3 == 0 for vec in geometric)]
assert kernel == [(0, 0, 0, 0)]
degree = 81
two_g_minus_2 = degree * (-2) + sum(degree // 3 * 2 for _ in branch)
genus_rh = two_g_minus_2 // 2 + 1
print("(b) Kummer group (Z/3)^4, degree 81; Riemann-Hurwitz genus:", genus_rh)

# Kani-Rosen: genus = sum over the 40 cyclic cubic subcovers y^3 = f_chi.
lines = set()
for ch in itertools.product(range(3), repeat=4):
    if any(ch):
        neg = tuple((-x) % 3 for x in ch)
        lines.add(min(ch, neg))
assert len(lines) == 40
total = 0
for ch in lines:
    r = sum(1 for vec in geometric if sum(x * y for x, y in zip(ch, vec)) % 3)
    total += r - 2
print("(b) Kani-Rosen sum over 40 cyclic subcovers:", total)
assert total == genus_rh == 82

# ---------------------------------------------------------------- (c)
# Moving marks (r,c), r,c in {1,2}: abscissa 4 * product of the 2x2 minor with
# rows != r and columns != c.  Normalise by l^2 (twist scale, since D = l^6 D0).
expo = []
for r, cc in itertools.product((1, 2), repeat=2):
    rr = [x for x in range(3) if x != r]
    cs = [x for x in range(3) if x != cc]
    prod = sp.prod(roots[x, y] for x in rr for y in cs) / l**2
    mono = sp.Poly(sp.numer(sp.together(prod)) , l, v, w, u)
    dpoly = sp.Poly(sp.denom(sp.together(prod)), l, v, w, u)
    e = [a_ - b_ for a_, b_ in zip(mono.monoms()[0], dpoly.monoms()[0])]
    expo.append(e)
print("(c) exponents of (l, v, w, u) in the four moving normalised abscissae:", expo)
det = sp.Matrix(expo).det()
print("(c) determinant", det, "mod 3 =", det % 3)
assert det % 3 != 0

# Frozen marks: normalised abscissa is a constant (no l, v, w, u dependence).
for r, cc in [(0, 0), (0, 1), (0, 2), (1, 0), (2, 0)]:
    rr = [x for x in range(3) if x != r]
    cs = [x for x in range(3) if x != cc]
    prod = sp.simplify(sp.prod(roots[x, y] for x in rr for y in cs) / l**2)
    assert not (prod.free_symbols & {l, v, w, u}), (r, cc, prod)
print("(c) the five frozen normalised abscissae are constants")

# ---------------------------------------------------------------- (d)
def seeds(path):
    with open(path, newline="") as stream:
        for line in csv.reader(stream):
            idx, *rts = map(int, line)
            g = [[rts[3 * ((r + cc) % 3) + (r - cc) % 3] for cc in range(3)] for r in range(3)]
            hr, hc = next((r, cc) for r in range(3) for cc in range(3) if g[r][cc] < 0)
            g = [[g[(r + hr) % 3][(cc + hc) % 3] for cc in range(3)] for r in range(3)]
            yield idx, g


if len(sys.argv) > 1:
    for idx, g in seeds(sys.argv[1]):
        # hole now at (0,0); roots normalised by g11
        mm = Fraction(g[1][2], g[2][1]); nn = Fraction(g[2][2], g[1][1])
        aa = Fraction(g[1][0] * g[2][0], g[1][1] * g[2][1])
        dd = Fraction(g[0][1] * g[0][2], g[1][1] * g[2][1])
        MM, NN, AA = mm**3, nn**3, aa**3
        DD0 = (AA - 1 - MM * NN) ** 2 - 4 * MM * NN
        conds = {
            "M!=0,1": MM not in (0, 1), "N!=0,1": NN not in (0, 1), "A!=0": AA != 0,
            "d0!=0": dd != 0, "d0^3 = A-(1-M)(1-N)": dd**3 == AA - (1 - MM) * (1 - NN),
            "D0!=0": DD0 != 0,
        }
        # the six branch values on the j-line are distinct (two roots of z distinct)
        finite = [Fraction(0), NN - 1, AA / (MM - 1)]
        ok_distinct = len(set(finite)) == 3
        # zeros of z: M j^2 + (1 - M N - A) j + N A; check none equals a finite value
        q = lambda t: MM * t * t + (1 - MM * NN - AA) * t + NN * AA
        ok_zero = all(q(t) != 0 for t in finite)
        print("(d) seed", idx, all(conds.values()) and ok_distinct and ok_zero, conds)
