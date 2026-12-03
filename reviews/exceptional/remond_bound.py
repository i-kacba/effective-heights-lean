"""Referee check A: the threshold function, the first cut and the degree bound M.

Sources (checked at the text, Comment. Math. Helv. 84 (2009) 835-863):
  * Remond, Lemma 2.5: deg X' <= (deg X)^nu, nu = 2^g; in the proof
    deg X' <= rho N deg X <= g (deg X)^(lambda+1), N = (deg X)^lambda,
    lambda = 2^(dim X) (Hoa), rho <= g, and deg X >= 2 for 0 < dim X < g.
  * Lemma 2.6: deg <X> <= (deg X)^p, p = g^2.
  * Proposition 3.2: maximal mu-anomalous Y in X has
    deg Y <= (deg X)^((p nu + 1)^(dim X - 1)), provided (*) holds:
    0 <= mu(psi o phi) - mu(phi) <= rk phi - rk(psi o phi).
  * Section 4: Z^{(r)}_{X,an} = Z_X(mu) with mu(phi) = max(0, r - 1 - rk phi);
    Habegger's exceptional set at index s is the case r = s + 1.
All degrees are for one fixed very ample L on A (here the Segre class 3L).
"""

from fractions import Fraction
from itertools import combinations
from math import factorial, log10

from common import TORUS_ROWS, rank_frac
import sys
sys.path.insert(0, '.')


def tau(s, rank):
    return max(0, s - rank)


def check_composition():
    """(*) for every pair of ranks 0 <= rk(psi phi) <= rk(phi) <= 9 and s = 6, 7."""
    for s in (6, 7):
        for r1 in range(10):
            for r2 in range(r1 + 1):
                diff = tau(s, r2) - tau(s, r1)
                assert 0 <= diff <= r1 - r2
    return True


def matroid_counts():
    # integral cycle basis of the torus U (as in the Stage 0 review), then the
    # number of dominant 4-coordinate projections containing a given cell
    from itertools import product
    small = [v for v in product((-1, 0, 1), repeat=9)
             if any(v) and all(sum(a * b for a, b in zip(r, v)) == 0 for r in TORUS_ROWS)]
    basis = []
    for v in small:
        if rank_frac(basis + [list(v)]) > len(basis):
            basis.append(list(v))
        if len(basis) == 4:
            break
    C = [[basis[t][e] for t in range(4)] for e in range(9)]
    dominant = [I for I in combinations(range(9), 4) if rank_frac([C[e] for e in I]) == 4]
    per_cell = [sum(1 for I in dominant if e in I) for e in range(9)]
    return len(dominant), per_cell


if __name__ == '__main__':
    assert check_composition()
    print('threshold tau(phi) = max(0, s - rk phi) satisfies Remond (*) for s = 6, 7 and all ranks')

    ndom, per_cell = matroid_counts()
    L4V = factorial(4) * ndom * 3 ** 5                        # L^4.[V]
    seg_V = 3 ** 4 * L4V                                      # (3L)^4.[V]
    first_cut = 2 * 3 ** 3 * L4V                              # (2L).(3L)^3.[V]
    assert (L4V, seg_V, first_cut) == (472392, 38263752, 25509168)
    assert Fraction(2, 3) * seg_V == first_cut
    # boundary cuts: {P_i = O} has class H_i, flexes 2 H_i
    HiL3V = factorial(3) * per_cell[0] * 3 ** 5               # H_i.L^3.[V]
    assert len(set(per_cell)) == 1
    origin_cut = 3 ** 3 * HiL3V
    flex_cut = 2 * origin_cut
    print(f'L^4.V = {L4V}, Segre degree {seg_V}, first cut 2L.(3L)^3.V = {first_cut}')
    print(f'boundary cuts: origin {origin_cut}, flexes {flex_cut} (both below the first cut)')
    assert flex_cut <= first_cut

    # nu = 13 for inputs of dimension <= 3 (g = 9): 9 d^(1 + 2^dim) <= d^13 for d >= 2
    g = 9
    for dim in (1, 2, 3):
        lam = 2 ** dim
        for d in range(2, 200):
            assert g * d ** (lam + 1) <= d ** 13
    print('modified Lemma 2.5 constant: g (deg X)^(1 + 2^dim X) <= (deg X)^13 for dim X <= 3, deg X >= 2')

    p, nu = g * g, 13
    exponent = (p * nu + 1) ** 2
    assert exponent == 1110916
    # induction inequality of Prop. 3.2 for dim X = 2, 3
    for k in (1, 2):
        assert 1 + p * nu * (p * nu + 1) ** (k - 1) <= (p * nu + 1) ** k
    remond_exponent = (p * 2 ** g + 1) ** 2
    print(f'exponent (p nu + 1)^2 = {exponent} (Remond\'s own nu = 2^9 would give {remond_exponent})')
    log10M = exponent * log10(first_cut)
    print(f'M = {first_cut}^{exponent} = 10^{log10M:.4e}')
    # coefficient bound h! M^h and size of the enumeration in (2)
    for s in (6, 7):
        for h in range(1, 12 - s):
            coef_log = log10(factorial(h)) + h * log10M
            entries = (9 - h) * 9
            # each entry a + b w with |a|,|b| <= 2 h! M^h
            count_log = entries * 2 * (log10(4) + coef_log)
            print(f'  s = {s}, h = {h}: coefficients up to 10^{coef_log:.3e}, '
                  f'matrices to scan ~ 10^{count_log:.3e}')
    print('all assertions passed')
