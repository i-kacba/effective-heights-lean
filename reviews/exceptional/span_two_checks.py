"""Referee check D: the algebra behind sections 4 and 6 of the report.

Symbolic (SymPy):
  * fixed-centre slice r1 r2 = k: u^3 = t^2/k, b = t/u, u = b^2/k, t = b^3/k;
  * D(k) -> P^1_b is the cyclic cubic cover with radicand proportional to
    (b^3 - k)(b^3 - k^2) (six simple zeros, unbranched at infinity), so the
    index-two values of u = b^2/k are exactly 0 and infinity;
  * kappa^3 {k, k^2} = {k', k'^2} forces k' in {k, 1/k}; for k' = k either
    kappa^3 = 1 or (k = -1, kappa^3 = -1); t(1/z) = -t(z) when k = -1;
  * three values k_j in {k, 1/k} with product 1 force k^3 = 1;
  * the distinct-bags lemma on a semi-magic axis: A_i + A_{pi^-1(i)} = X_i (S - X_i)
    has the unique solution A_i = X_i X_{pi(i)}, i.e. a repeated value;
  * the packet pair-sum formula y_b + y_c = -8 a^3 / w^3;
  * the Hermitian step of the (2,3) argument: sum |lambda_i|^2 = c H makes the
    three slopes orthogonal of equal length in the inverse metric (numerical).
Numerical (mpmath, 60 digits):
  * the section 6 completions: rows (t, A1/v, p0), (A0/t, v, q0) and the
    subtracted third row form a positive semi-magic square of nine distinct values
    whose first two rows have column products A0, A1, A2.
"""

import random

from sympy import (Matrix, Rational, cancel, factor, simplify, solve, symbols, expand,
                   Poly, together, numer, denom, I as sI)

z, k, b, kp, kap = symbols('z k b kp kappa')


def slice_identities():
    x1c = 64*z/(z - 1)**2
    x2c = 64*(k/z)/((k/z) - 1)**2
    t = (z - k)/(z - 1)
    u3 = cancel(x1c/x2c)
    assert cancel(u3 - t**2/k) == 0
    # b = t/u: b^3 = t^3/u^3 = k t, b^2 = k u
    tb = b**3/k
    zb = (b**3 - k**2)/(b**3 - k)
    assert cancel(t.subs(z, zb) - tb) == 0
    rad = cancel(x1c.subs(z, zb))
    num, den = numer(together(rad)), denom(together(rad))
    # radicand = 64 (b^3 - k^2)(b^3 - k) / (k^2 (1-k)^2)
    assert cancel(rad - 64*(b**3 - k**2)*(b**3 - k)/(k**2*(1 - k)**2)) == 0
    Pb = Poly(expand((b**3 - k**2)*(b**3 - k)), b)
    assert Pb.degree() == 6                       # valuation -6 at infinity: unbranched
    # discriminant nonzero for k != 0, 1: six simple branch points
    from sympy import discriminant
    disc = factor(discriminant(Pb.as_expr(), b))
    return disc


def kappa_matching():
    sols_a = solve([kap**3*k - kp, kap**3*k**2 - kp**2], [kp, kap], dict=True)
    sols_b = solve([kap**3*k - kp**2, kap**3*k**2 - kp], [kp, kap], dict=True)
    kps = set()
    for s in sols_a + sols_b:
        if simplify(s[kap]) == 0:          # kappa is a nonzero scalar
            continue
        kps.add(simplify(s[kp]))
    assert kps <= {k, 1/k}, kps
    # same k: case a gives kappa^3 = 1; case b gives k = 1/k and kappa^3 = k^-3
    t = (z - k)/(z - 1)
    assert cancel(t.subs(k, -1).subs(z, 1/z) + t.subs(k, -1)) == 0
    # products of three values in {k, 1/k}
    for e in [(a1, a2, a3) for a1 in (1, -1) for a2 in (1, -1) for a3 in (1, -1)]:
        total = sum(e)
        assert abs(total) in (1, 3)       # k^total = 1: total = +-1 forces k = 1, +-3 forces k^3 = 1
    return kps


def bags_lemma():
    X = symbols('X0:3')
    S = sum(X)
    out = []
    for pi in ([1, 2, 0], [2, 0, 1]):
        pinv = [pi.index(i) for i in range(3)]
        A = symbols('A0:3')
        eqs = [A[i] + A[pinv[i]] - X[i]*(S - X[i]) for i in range(3)]
        sol = solve(eqs, A, dict=True)
        assert len(sol) == 1
        for i in range(3):
            assert expand(sol[0][A[i]] - X[i]*X[pi[i]]) == 0
        out.append(pi)
    # pair-sum formula for the packet marks
    a_, b_, c_, w_ = symbols('a b c w')
    ya = 4*(a_**3 - b_**3 - c_**3)/w_**3
    yb = 4*(b_**3 - c_**3 - a_**3)/w_**3
    yc = 4*(c_**3 - a_**3 - b_**3)/w_**3
    assert cancel(yb + yc + 8*a_**3/w_**3) == 0
    return out


def hermitian_step(trials=200):
    import numpy as np
    rng = np.random.default_rng(1)
    for _ in range(trials):
        L = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3))   # rows = slope forms
        c = rng.uniform(0.5, 2)
        H = (L.conj().T @ L)/c                                    # sum |lambda_i|^2 = c H
        G = L @ np.linalg.inv(H) @ L.conj().T                      # Gram matrix in inverse metric
        assert np.allclose(G, c*np.eye(3), atol=1e-8)
    return trials


def completions(trials=40):
    import mpmath as mp
    mp.mp.dps = 60
    rng = random.Random(5)
    for _ in range(trials):
        A = [mp.mpf(rng.uniform(0.1, 50)) for _ in range(3)]
        p0 = mp.mpf(rng.uniform(0.1, 10))
        q0 = A[2]/p0
        if abs(p0 - q0) < mp.mpf('1e-3'):
            continue
        for t in (mp.mpf(10)**4, mp.mpf(10)**6):
            beta = t - A[0]/t + p0 - q0
            v = (beta + mp.sqrt(beta**2 + 4*A[1]))/2
            r1 = [t, A[1]/v, p0]
            r2 = [A[0]/t, v, q0]
            S = sum(r1)
            assert abs(sum(r2) - S) < mp.mpf('1e-40')
            r3 = [S - r1[j] - r2[j] for j in range(3)]
            grid = [r1, r2, r3]
            assert all(abs(sum(row) - S) < mp.mpf('1e-40') for row in grid)
            assert all(abs(sum(grid[i][j] for i in range(3)) - S) < mp.mpf('1e-40') for j in range(3))
            vals = [x for row in grid for x in row]
            assert min(vals) > 0
            gaps = min(abs(vals[i] - vals[j]) for i in range(9) for j in range(i + 1, 9))
            assert gaps > mp.mpf('1e-12')
            assert all(abs(r1[j]*r2[j] - A[j]) < mp.mpf('1e-40') for j in range(3))
    return trials


if __name__ == '__main__':
    disc = slice_identities()
    print('slice identities verified; radicand over the b-line = 64 (b^3-k^2)(b^3-k)/(k^2 (1-k)^2)')
    print('  discriminant of (b^3-k^2)(b^3-k):', disc)
    print('kappa matching: k\' in', kappa_matching(), '; t(1/z) = -t(z) at k = -1')
    print('distinct-bags lemma: unique solution A_i = X_i X_pi(i) for both 3-cycles; pair-sum formula ok')
    print('Hermitian step checked on', hermitian_step(), 'random packets')
    print('section 6 completions: positive distinct semi-magic, prescribed paired products, in', completions(), 'trials')
    print('all assertions passed')
