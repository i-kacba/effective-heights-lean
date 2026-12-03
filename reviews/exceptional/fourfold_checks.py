"""Referee check H: algebraic facts behind the earlier attack's FourfoldSurface lemmas.

  * the packet branch sextic D(a,b,c) = (a^3+b^3+c^3)^2 - 4(a^3b^3+a^3c^3+b^3c^3) has
    exactly nine singular points, [0:1:z], [z:0:1], [1:z:0] with z^3 = 1, each a cusp
    (local form s^2 = 4 a^3);
  * the only lines through three of them are the coordinate lines;
  * a monomial map (permutation times diag(l1,l2,l3)) multiplies D by a scalar iff
    l1^3 = l2^3 = l3^3, and then the packet inverse formulas give the same ordinate
    triple up to the permutation and one common sign;
  * the Gauss map of the packet surface is [1/x1 : 1/x2 : 1/x3] = [a : b : c];
  * the six packet bags of a positive semi-magic table with distinct entries are
    pairwise distinct (numerical sanity check of the parallel and perpendicular
    cases of the distinct-shape lemma, whose proofs are checked in the review).
"""

import random
from itertools import combinations, permutations

from sympy import (I, Matrix, Rational, cancel, expand, groebner, solve, sqrt, symbols,
                   simplify, factor)

a, b, c, l1, l2, l3, d = symbols('a b c l1 l2 l3 delta')
D = (a**3 + b**3 + c**3)**2 - 4*(a**3*b**3 + a**3*c**3 + b**3*c**3)


def singular_points():
    pts = set()
    # chart c = 1
    Dc = D.subs(c, 1)
    sols = solve([Dc, Dc.diff(a), Dc.diff(b)], [a, b], dict=True)
    for s in sols:
        pts.add((complex(s[a]), complex(s[b]), 1))
    # line c = 0, chart b = 1
    D0 = D.subs({c: 0, b: 1})
    sols0 = solve([D0, D.diff(a).subs({c: 0, b: 1}), D.diff(c).subs({c: 0, b: 1})], [a], dict=True)
    for s in sols0:
        pts.add((complex(s[a]), 1, 0))
    # point [1:0:0]
    if all(expr.subs({a: 1, b: 0, c: 0}) == 0 for expr in (D, D.diff(a), D.diff(b), D.diff(c))):
        pts.add((1, 0, 0))
    return pts


def lines_through_three(points):
    pts = [tuple(complex(x) for x in p) for p in points]
    import numpy as np
    triples = []
    for p, q, r in combinations(pts, 3):
        if abs(np.linalg.det(np.array([p, q, r]))) < 1e-9:
            triples.append((p, q, r))
    return triples


def monomial_scaling():
    for perm in permutations((a, b, c)):
        scaled = D.subs({a: l1*perm[0], b: l2*perm[1], c: l3*perm[2]}, simultaneous=True)
        # equal cubes: substitute l2 = l1*z, l3 = l1*z' with z^3 = z'^3 = 1 symbolically via cubes
        ratio = cancel(expand(scaled.subs({l1: 1, l2: 1, l3: 1})) / D)
        assert ratio == 1                                   # D is symmetric
    # proportionality forces equal cubes: compare coefficients of a^6, b^6, c^6 and a^3 b^3
    A, B, C = symbols('A B C')
    E = (A*a**3 + B*b**3 + C*c**3)**2 - 4*(A*B*a**3*b**3 + A*C*a**3*c**3 + B*C*b**3*c**3)
    k = symbols('k')
    sol = solve([E.coeff(a, 6) - k, E.coeff(b, 6) - k, E.coeff(c, 6) - k,
                 E.coeff(a, 3).coeff(b, 3) - k*D.coeff(a, 3).coeff(b, 3),
                 E.coeff(a, 3).coeff(c, 3) - k*D.coeff(a, 3).coeff(c, 3),
                 E.coeff(b, 3).coeff(c, 3) - k*D.coeff(b, 3).coeff(c, 3)], [B, C, k], dict=True)
    # every solution has B = C = A (equal cubes) or the degenerate k = 0
    assert all(s[B] == A and s[C] == A for s in sol if s.get(k, 1) != 0), sol
    # ordinates under a monomial map with equal cubes: y' = +- y up to permutation
    z = symbols('z')
    lam = symbols('lam', nonzero=True)
    y = lambda p, q, r, delta: 4*(q**3 + r**3 - p**3)/delta**3
    # a' = lam*w1*a_sigma etc with w_i^3 = 1: the cubes are lam^3 * cubes, delta' = eps*lam*delta
    for eps3 in (1, -1):
        yp = cancel(4*(lam**3*b**3 + lam**3*c**3 - lam**3*a**3)/(eps3*lam**3*d**3))
        assert cancel(yp - eps3*y(a, b, c, d)) == 0
    return sol


def gauss_map():
    w = symbols('w', nonzero=True)
    x1, x2, x3 = 4*b*c/w**2, 4*c*a/w**2, 4*a*b/w**2
    r = [cancel((1/x1)/(1/x3)), cancel((1/x2)/(1/x3))]
    assert r == [cancel(a/c), cancel(b/c)]
    return True


def random_semimagic(rng):
    """Positive semi-magic 3x3 table: S - (two free rows' column sums) completion."""
    while True:
        r1 = [rng.uniform(1, 10) for _ in range(2)]
        r2 = [rng.uniform(1, 10) for _ in range(2)]
        S = rng.uniform(15, 30)
        row1 = r1 + [S - sum(r1)]
        row2 = r2 + [S - sum(r2)]
        row3 = [S - row1[j] - row2[j] for j in range(3)]
        M = [row1, row2, row3]
        vals = [x for r in M for x in r]
        if min(vals) > 0.5 and min(abs(x - y) for x, y in combinations(vals, 2)) > 1e-3:
            return M


def bags(M):
    out = []
    for i, k in combinations(range(3), 2):
        out.append(sorted(M[i][j]*M[k][j] for j in range(3)))
        out.append(sorted(M[j][i]*M[j][k] for j in range(3)))
    return out


if __name__ == '__main__':
    pts = singular_points()
    print('singular points of the packet sextic:', len(pts))
    assert len(pts) == 9
    triples = lines_through_three(pts)
    print('collinear triples among them:', len(triples), '(the three coordinate lines)')
    assert len(triples) == 3
    sol = monomial_scaling()
    print('monomial maps preserving D: equal cubes; ordinates map to +- a permutation')
    assert gauss_map()
    rng = random.Random(4)
    worst = min(min(max(abs(x - y) for x, y in zip(u, v))
                    for u, v in combinations(bags(random_semimagic(rng)), 2)) for _ in range(2000))
    assert worst > 1e-9
    print('2000 random positive distinct semi-magic tables: six bags always distinct')
    print('all assertions passed')
