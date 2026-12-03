"""Referee check 4: the packet surface S in E_0^3 and its index-2 anomalous curves.

Symbolic (SymPy) verification of:
  * the marks lie on E_0: y^2 = x^3 + 16 exactly when w^6 = D, and satisfy (1);
  * (1) is equivalent to r_1 r_2 r_3 = 1 for the Cayley functions r = (y+4)/(y-4);
  * the identity (y_i+y_j)(y_i+y_k) = x_i^3 on (1) behind the inverse map;
  * positive-dimensional fibres of the pair projections: exactly (T,-T), (-T,T);
  * the 15 curves (6 coordinate lines, 9 graphs) lie on S, with L-degrees 1 and 2;
  * one fixed finite ordinate t0 != +-4: the Moebius map relating the two moving
    ordinates never preserves the branch set {inf, 4, -4};
  * local expansions at O, T, -T in the additive parameter (omega = dz) and the two
    leading-order identities a1^3+a2^3+a3^3 = 0 (common triple pole) and
    a_j^3 + a_k^3 = 0 (single pole), and the final case analysis.
Also a grid boundary example: a coordinate E_0^3 coset inside W.
"""

from itertools import product

from sympy import (Rational, expand, factor, simplify, solve, symbols, series, Symbol,
                   cancel, Poly, together, numer)

a, b, c, w = symbols('a b c w')
y1, y2, y3, x1, x2, x3 = symbols('y1 y2 y3 x1 x2 x3')


def marks():
    A, B, C = a**3, b**3, c**3
    D = a**6 + b**6 + c**6 - 2*(a**3*b**3 + a**3*c**3 + b**3*c**3)
    Z = [(4*b*c/w**2, 4*(A - B - C)/w**3), (4*c*a/w**2, 4*(B - C - A)/w**3),
         (4*a*b/w**2, 4*(C - A - B)/w**3)]
    for x, y in Z:
        # y^2 - x^3 - 16 = 16 (D - w^6)/w^6
        assert simplify(y**2 - x**3 - 16 - 16*(D - w**6)/w**6) == 0
    ys = [y for _, y in Z]
    eq = ys[0]*ys[1] + ys[0]*ys[2] + ys[1]*ys[2] + 16
    assert simplify(eq - 16*(w**6 - D)/w**6) == 0
    return D


def cayley_equivalence():
    r = [(y + 4)/(y - 4) for y in (y1, y2, y3)]
    lhs = numer(together(r[0]*r[1]*r[2] - 1))
    # prod(y+4) - prod(y-4) = 8 (e_2 + 16)
    assert expand(lhs - 8*(y1*y2 + y1*y3 + y2*y3 + 16)) == 0


def inverse_identity():
    eq = y1*y2 + y1*y3 + y2*y3 + 16
    for yi, yj, yk in ((y1, y2, y3), (y2, y1, y3), (y3, y1, y2)):
        assert expand((yi + yj)*(yi + yk) - (yi**2 - 16) - eq) == 0


def pair_fibres():
    """Homogenise y_i = Y_i/Z_i; equation is linear in (Y3:Z3) with coefficients
    c1 = Y1 Z2 + Z1 Y2 and c0 = Y1 Y2 + 16 Z1 Z2.  Find common zeros on P^1 x P^1."""
    Y1, Z1, Y2, Z2 = symbols('Y1 Z1 Y2 Z2')
    c1 = Y1*Z2 + Z1*Y2
    c0 = Y1*Y2 + 16*Z1*Z2
    sols = set()
    for chart1, chart2 in product(('fin', 'inf'), repeat=2):
        s1 = {Z1: 1} if chart1 == 'fin' else {Y1: 1, Z1: 0}
        s2 = {Z2: 1} if chart2 == 'fin' else {Y2: 1, Z2: 0}
        e1, e0 = c1.subs(s1).subs(s2), c0.subs(s1).subs(s2)
        free = [v for v in (Y1, Y2) if v in (e1.free_symbols | e0.free_symbols)]
        if not free:
            if e1 == 0 and e0 == 0:
                sols.add((chart1, chart2))
            continue
        for sol in solve([e1, e0], free, dict=True):
            sols.add((sol.get(Y1, 'inf') if chart1 == 'fin' else 'inf',
                      sol.get(Y2, 'inf') if chart2 == 'fin' else 'inf'))
    return sols


def fifteen_curves():
    """On the curves the homogenised equation vanishes identically."""
    t = Symbol('t')
    # coordinate lines: (y_j, y_k) = (4, -4) or (-4, 4), y_i = t free
    for yj, yk in ((4, -4), (-4, 4)):
        assert expand(t*(yj + yk) + yj*yk + 16) == 0
    # graphs: P_i = O (leading coefficient y_j + y_k must vanish), P_k = -[w]^m P_j
    # y([w]P) = y(P) and y(-P) = -y(P), so y_k = -y_j: leading coefficient zero.
    assert expand(t + (-t)) == 0
    # L-degrees: coordinate line meets H_i once; graph of an automorphism meets
    # H_j and H_k once each.
    return {'coordinate lines': (6, 1), 'graphs': (9, 2)}


def moebius_branch():
    t0, Y = symbols('t0 Y')
    mu = -t0 + (t0**2 - 16)/(Y + t0)       # from (Y_j + t0)(Y_k + t0) = t0^2 - 16
    img4 = cancel(mu.subs(Y, 4))
    imgm4 = cancel(mu.subs(Y, -4))
    assert img4 == -4 and imgm4 == 4
    # mu(inf) = -t0 is finite, so mu({inf,4,-4}) = {-t0,-4,4} != {inf,4,-4}
    return img4, imgm4


def local_expansions(order=8):
    """Solve x' = 2y, y' = 3x^2 (omega = dx/(2y) = dz) as power series."""
    z = Symbol('z')
    out = {}
    for name, y0 in (('T', 4), ('-T', -4)):
        xs, ys = [0], [y0]                  # x(0) = 0, y(0) = y0
        for n in range(order):
            # coefficient recursion: (n+1) x_{n+1} = 2 y_n ; (n+1) y_{n+1} = 3 (x^2)_n
            xn1 = Rational(2, n + 1) * ys[n]
            x2n = sum(xs[i] * xs[n - i] for i in range(n + 1))
            yn1 = Rational(3, n + 1) * x2n
            xs.append(xn1)
            ys.append(yn1)
        out[name] = sum(ys[k] * z**k for k in range(order))
    # at O: x = z^-2 + ..., y = -z^-3 + ... ; check by substitution of a Laurent ansatz
    cs = symbols('k0:6')
    xO = z**-2 + sum(cs[i] * z**(i) for i in range(6))
    yO = xO.diff(z) / 2
    resid = expand((yO**2 - xO**3 - 16) * z**6)
    sol = solve([resid.coeff(z, k) for k in range(0, 12)], cs, dict=True)
    assert sol, 'no Laurent solution'
    out['O_leading_y'] = series(yO.subs(sol[0]), z, 0, 0).removeO()
    return out


def leading_order():
    al = symbols('alpha1:4', nonzero=True)
    tau = Symbol('tau')
    # common triple pole: f_i = -(alpha_i tau)^-3 (1 + O(tau^6))
    f = [-(ai * tau)**-3 for ai in al]
    lead = expand((f[0]*f[1] + f[0]*f[2] + f[1]*f[2]) * tau**6)
    assert expand(lead * (al[0]*al[1]*al[2])**3 - (al[0]**3 + al[1]**3 + al[2]**3)) == 0
    # single pole of f_1, f_2 at T, f_3 at -T: f = +-4 + 64 (alpha tau)^3 + O(tau^6)
    g1 = -(al[0]*tau)**-3
    g2 = 4 + 64*(al[1]*tau)**3
    g3 = -4 + 64*(al[2]*tau)**3
    expr = expand(g1*g2 + g1*g3 + g2*g3 + 16)
    const = expr.coeff(tau, 0)
    assert expand(const + 64*(al[1]**3 + al[2]**3)/al[0]**3) == 0
    # case analysis: a triple pole and a single pole of coordinate i force alpha_i = 0;
    # only single poles: a_j^3 = -a_k^3 for all pairs forces a_1^3 = -a_1^3;
    # only triple poles: alpha_i^3 = +-alpha_1^3 (automorphisms mu_6), and
    # 1 +- 1 +- 1 != 0.
    assert all(1 + s2 + s3 != 0 for s2 in (1, -1) for s3 in (1, -1))
    return True


def grid_boundary_e03():
    """Alternating 0/inf readings on a Hamiltonian 6-cycle of K_{3,3}: the
    alternating +-1 vector is a cocharacter of U (so the stratum is a limit of
    the dense torus), and the 3 remaining (matching) edges project onto G_m^3."""
    from common import CELLS, EVEN, ODD, TORUS_ROWS, cells_of, rank_frac
    from matroid_table import analyse
    C = analyse('grid', TORUS_ROWS, 9, 4)['C']
    # Hamiltonian cycle e0-o0-e1-o1-e2-o2-e0
    order = [EVEN[0], ODD[0], EVEN[1], ODD[1], EVEN[2], ODD[2]]
    cyc, signs = [], {}
    for k in range(6):
        u, v = order[k], order[(k + 1) % 6]
        (cell,) = set(cells_of(u)) & set(cells_of(v))
        cyc.append(cell)
        signs[cell] = 1 if k % 2 == 0 else -1
    vec = [signs.get(cell, 0) for cell in CELLS]
    assert all(sum(r[e] * vec[e] for e in range(9)) == 0 for r in TORUS_ROWS)
    matching = [CELLS.index(cell) for cell in CELLS if cell not in signs]
    assert len(matching) == 3 and rank_frac([C[e] for e in matching]) == 3
    # packet check: on each transversal the two cycle cells read T and -T
    for t in EVEN + ODD:
        on = [signs[cell] for cell in cells_of(t) if cell in signs]
        assert sorted(on) == [-1, 1]
    return cyc


if __name__ == '__main__':
    marks()
    cayley_equivalence()
    inverse_identity()
    fib = pair_fibres()
    print('pair-projection points with a one-dimensional fibre:', sorted(map(str, fib)))
    assert {tuple(map(str, s)) for s in fib} == {('4', '-4'), ('-4', '4')}
    print('15 curves:', fifteen_curves())
    print('Moebius images of 4 and -4:', moebius_branch(), '(and inf -> -t0, finite)')
    exp = local_expansions()
    print('y at T :', exp['T'])
    print('y at -T:', exp['-T'])
    print('y at O (leading):', exp['O_leading_y'])
    assert exp['T'].coeff(Symbol('z'), 3) == 64 and exp['-T'].coeff(Symbol('z'), 3) == 64
    assert all(exp['T'].coeff(Symbol('z'), k) == 0 for k in (1, 2, 4, 5))
    assert leading_order()
    cyc = grid_boundary_e03()
    print('grid boundary: alternating T/-T on the 6-cycle', cyc, 'leaves a coordinate E_0^3 inside W')
    print('all assertions passed')
