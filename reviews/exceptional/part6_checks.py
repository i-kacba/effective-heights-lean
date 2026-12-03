"""Referee checks for the author's PART5 (finite-place excess), own code.

(1) The 512 pole supports: classify every subset of the nine slots (edges of
    K_{3,3}: rows and columns of the 3x3 grid are the six packets) with no
    packet containing exactly two poles.
(2) Fermat cubic x^3 + y^3 + z^3 = 0: projective point counts over F_7, F_13.
(3) Formal group of y^2 = x^3 + 16 at O in t = -x/y: w(t), y(t), the invariant
    differential and the formal logarithm.  Checks: y = -t^-3 (1 + O(t^6)) with
    integral coefficients, the logarithm has only exponents 1 mod 6 with
    integral numerators, the strict valuation gain at p = 5 for depth >= 1/6,
    and its failure at p = 7 (why 7 with ramification index 6 is excluded).
(4) The target count: the 54 (centre, packet, phase) choices, the maximum
    norm of det(A_e, A_b + zeta A_c) under |minor| <= 112, the total
    54 * 224^2; the isogeny count N(delta) for small determinants by brute
    force over F_727 (all of E[6] rational there); the actual total for the
    PART4 lattice witness.
(5) The phase filter on the PART4 lattice witness, with and without the
    unit-determinant exclusion (which uses the fixed-tuple input).
(6) Every constant of sections 2 and 5, with 50-digit logarithms.
"""

from fractions import Fraction
from itertools import combinations, product

from mpmath import mp, mpf, log
from sympy import factorint

mp.dps = 50

ROWS = [(0, 1, 2), (3, 4, 5), (6, 7, 8)]
COLS = [(0, 3, 6), (1, 4, 7), (2, 5, 8)]
PACKETS = ROWS + COLS


# ---------------------------------------------------------------- (1)
def supports():
    kinds = {}
    for k in range(10):
        for supp in combinations(range(9), k):
            s = set(supp)
            counts = [len(s & set(pk)) for pk in PACKETS]
            if 2 in counts:
                continue
            full = [pk for pk, c in zip(PACKETS, counts) if c == 3]
            if not full:
                kind = f'matching {k}'
            elif k == 9:
                kind = 'full array'
            elif len(full) == 1 and s == set(full[0]):
                kind = 'one full packet'
            elif len(full) == 2 and s == set(full[0]) | set(full[1]):
                kind = 'row and column'
            else:
                kind = 'OTHER'
            kinds[kind] = kinds.get(kind, 0) + 1
    return kinds


# ---------------------------------------------------------------- (2)
def fermat_projective(p):
    pts = set()
    for x, y, z in product(range(p), repeat=3):
        if (x, y, z) == (0, 0, 0) or (x**3 + y**3 + z**3) % p:
            continue
        # normalise: first nonzero coordinate 1
        first = next(c for c in (x, y, z) if c)
        inv = pow(first, p - 2, p)
        pts.add(tuple(c * inv % p for c in (x, y, z)))
    return len(pts)


# ---------------------------------------------------------------- (3)
def series(N=43):
    """Power series in t up to t^N (lists of Fractions)."""
    def mul(a, b):
        c = [Fraction(0)] * (N + 1)
        for i, ai in enumerate(a):
            if ai:
                for j in range(N + 1 - i):
                    c[i + j] += ai * b[j]
        return c
    # w = t^3 + 16 w^3, iterate
    w = [Fraction(0)] * (N + 1)
    for _ in range(N):
        w3 = mul(mul(w, w), w)
        new = [16 * c for c in w3]
        new[3] += 1
        w = new
    # w = t^3 * u(t), u = 1 + ...; y = -1/w = -t^-3 / u
    u = w[3:] + [Fraction(0)] * 3
    inv_u = [Fraction(0)] * (N + 1)
    inv_u[0] = 1 / u[0]
    for n in range(1, N + 1):
        inv_u[n] = -sum(u[k] * inv_u[n - k] for k in range(1, n + 1)) / u[0]
    # x = t / w = t^-2 / u.  omega = dx / (2y) = (dx/dt) / (2y) dt.
    # x = t^-2 * inv_u, y = -t^-3 * inv_u.
    # dx/dt = sum_n (n-2) inv_u[n] t^(n-3); 2y = -2 t^-3 inv_u
    # omega/dt = -(sum_n (n-2) inv_u[n] t^n) / (2 inv_u)   (power series in t)
    num = [Fraction(n - 2) * inv_u[n] for n in range(N + 1)]
    inv_inv_u = u  # 1/inv_u = u
    q = mul(num, inv_inv_u)
    omega = [-c / 2 for c in q]
    logc = [Fraction(0)] + [omega[n] / (n + 1) for n in range(N)]   # log = sum omega_n t^(n+1)/(n+1)
    return w, inv_u, omega, logc


def vp(fr, p):
    fr = Fraction(fr)
    if fr == 0:
        return float('inf')
    n, d = fr.numerator, fr.denominator
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    while d % p == 0:
        d //= p
        e -= 1
    return e


# ---------------------------------------------------------------- Eisenstein helpers
def emul(a, b):
    return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0] - a[1]*b[1])


def eadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def esub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def enorm(a):
    return a[0]*a[0] - a[0]*a[1] + a[1]*a[1]


ZETA = [(1, 0), (0, 1), (-1, -1)]


def edet(r, s):
    return esub(emul(r[0], s[1]), emul(r[1], s[0]))


def as_eis(row):
    return ((row[0], 0), (row[1], 0))


def matched(rows, b, c, z):
    return tuple(eadd(as_eis(rows[b])[k], emul(z, as_eis(rows[c])[k])) for k in range(2))


def choices():
    out = []
    for e in range(9):
        for pk in PACKETS:
            if e in pk:
                b, c = [i for i in pk if i != e]
                for z in ZETA:
                    out.append((e, pk, b, c, z))
    return out


# ---------------------------------------------------------------- (4)
def max_delta_norm(cap=112):
    best = 0
    for p1, p2 in ((cap, cap), (cap, -cap), (-cap, cap), (-cap, -cap)):
        for z in ZETA:
            best = max(best, enorm(eadd((p1, 0), emul(z, (p2, 0)))))
    return best


def kernel_counts():
    """|ker M| on E(F_p)^2 versus N(det M) for Eisenstein 2x2 matrices with det | 6."""
    p = 727
    sq = {}
    for y in range(p):
        sq.setdefault(y * y % p, []).append(y)
    pts = [None] + [(x, y) for x in range(p) for y in sq.get((x**3 + 16) % p, [])]

    def add(P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        (x1, y1), (x2, y2) = P, Q
        if x1 == x2 and (y1 + y2) % p == 0:
            return None
        lam = (3*x1*x1*pow(2*y1, p-2, p) if x1 == x2 else (y2-y1)*pow(x2-x1, p-2, p)) % p
        x3 = (lam*lam - x1 - x2) % p
        return (x3, (lam*(x1 - x3) - y1) % p)

    def neg(P):
        return None if P is None else (P[0], -P[1] % p)

    w = next(x for x in range(2, p) if (x*x + x + 1) % p == 0)

    def rot(P):
        return None if P is None else (P[0]*w % p, P[1])

    def imul(P, n):
        if n < 0:
            P, n = neg(P), -n
        R = None
        for _ in range(n):
            R = add(R, P)
        return R

    def emulp(a, P):
        return add(imul(P, a[0]), imul(rot(P), a[1]))

    e3 = [P for P in pts if P is None or imul(P, 3) is None]
    e2 = [P for P in pts if P is None or imul(P, 2) is None]
    e6 = list({add(a, b) for a in e3 for b in e2})
    assert len(e3) == 9 and len(e2) == 4 and len(e6) == 36
    # matrices (a, b; c, d) whose determinants divide 6, so the kernel lies in E[6]^2
    mats = [((1, 0), (0, 0), (0, 0), (2, 0)), ((1, 0), (1, 0), (1, 0), (-1, 0)),
            ((1, 0), (0, 1), (0, 1), (1, 0)), ((2, 1), (1, 0), (1, 0), (1, 1)),
            ((1, -1), (0, 0), (1, 0), (2, 0)), ((2, 0), (1, 0), (1, 0), (2, 0)),
            ((1, 1), (2, 0), (1, 0), (1, -1))]
    rows = []
    for a, b, c, d in mats:
        det = esub(emul(a, d), emul(b, c))
        n = enorm(det)
        ker = sum(1 for P in e6 for Q in e6
                  if add(emulp(a, P), emulp(b, Q)) is None and add(emulp(c, P), emulp(d, Q)) is None)
        rows.append((det, n, ker))
    return rows


def witness_total():
    W = [(1, 0), (0, -1), (-1, -1), (-3, -4), (4, -3), (-6, -1), (-1, -6), (-7, 2), (2, 7)]
    total = 0
    for e, pk, b, c, z in choices():
        d = edet(as_eis(W[e]), matched(W, b, c, z))
        total += enorm(d)
    return total


# ---------------------------------------------------------------- (5)
def phase_filter(rows, units_excluded):
    ok = []
    for e in range(9):
        r = [i for i in ROWS[e // 3] if i != e]
        c = [i for i in COLS[e % 3] if i != e]
        good = []
        for z1, z2 in product(ZETA, repeat=2):
            m1, m2 = matched(rows, r[0], r[1], z1), matched(rows, c[0], c[1], z2)
            if m1 == m2 or edet(m1, m2) != (0, 0):
                continue
            d1, d2 = enorm(edet(as_eis(rows[e]), m1)), enorm(edet(as_eis(rows[e]), m2))
            if d1 == 0 or d2 == 0 or (units_excluded and (d1 == 1 or d2 == 1)):
                continue
            good.append((z1, z2))
        ok.append(len(good))
    return ok


# ---------------------------------------------------------------- (6)
def constants():
    M = 3**9 - 1
    dA = 18 * 254042
    DC = 3 * 508084
    h2 = (243 + 5*M + 20000) * dA
    B_sec2 = h2 + 10**6 * DC
    B_target = h2 + 10**6 * DC + 2 * DC * 81
    logH_extreme = 6 * (mpf(B_sec2) + mpf('0.04'))
    # two-step real propagation constant of Programme B II under rho >= 5/6 log H + 1
    prop = 1 - (log(2) + 2*log(16)) / 6
    # first application: e_max - spread > 1/2 log H + log(4)/6 for every H
    first_margin = 1 - log(2)/6 - log(16)/6 - log(4)/6
    M0 = 18 * log(2058 * mpf(97)**3)
    local = 1 + M0 + 54*(log(484) + log(50176)) + 81*log(mpf(448)**2) + 3*log(6*mpf(448)**2)
    targets = 54 * 224**2
    S_bound = local + targets * mpf(B_target)
    ell, F = mpf('5.1e19'), mpf('6e12')
    total_lt = 5*(ell/6 + F) + 6*mpf('5.7e18') + 6     # coefficient of R is 6
    logH = ell/6 + F + mpf('8e19')
    logZ = 9*(logH + mpf('0.635')) + 7
    small_prime_charges = {2: log(2) + log(448**2)/2, 3: log(3) + log(448**2)/2, 7: log(448**2)}
    return dict(M=M, dA=dA, DC=DC, h2=h2, B_sec2=B_sec2, B_target=B_target,
                logH_extreme=logH_extreme, prop_const=prop, first_margin=first_margin,
                word_cap=7*97, spread_const_equal=(2058*97**3 == 6*679**3), M0=M0, local=local,
                targets=targets, S_bound=S_bound, total_lt=total_lt, logZ=logZ,
                small_prime_charges=small_prime_charges, charge_cap=log(6*mpf(448)**2))


if __name__ == '__main__':
    s = supports()
    print('(1) pole supports with no two-pole packet:', s, ' total', sum(s.values()))
    assert s == {'matching 0': 1, 'matching 1': 9, 'matching 2': 18, 'matching 3': 6,
                 'one full packet': 6, 'row and column': 9, 'full array': 1}
    f7, f13 = fermat_projective(7), fermat_projective(13)
    print('(2) projective Fermat cubic points: F_7', f7, ' F_13', f13, ' (7, 13 = 1 mod 3)')
    assert f7 == f13 == 9 and 7 % 3 == 13 % 3 == 1

    w, inv_u, omega, logc = series()
    y_reg = inv_u                                   # y = -t^-3 * inv_u
    assert all(c.denominator == 1 for c in y_reg) and y_reg[0] == 1
    assert all(c == 0 for n, c in enumerate(y_reg) if n % 6)
    assert all(c.denominator == 1 for c in omega)
    nonzero = [n for n, c in enumerate(logc) if c]
    assert all(n % 6 == 1 for n in nonzero)
    # term logc[n] t^n at v(t) = delta >= 1/6 gains over t iff v(logc[n]) + (n - 1) delta > 0
    gain5 = all(vp(logc[n], 5) + Fraction(n - 1, 6) > 0 for n in nonzero if n > 1)
    gain7_fails = vp(logc[7], 7) + Fraction(6, 6) <= 0
    assert gain7_fails
    assert gain5
    print('(3) formal group of y^2 = x^3 + 16: y = -t^-3 (1 + ...), regular factor integral with only t^(6j);'
          ' invariant differential integral; log exponents', nonzero[:6], '...;'
          ' strict gain at p = 5, depth 1/6, for every exponent up to', nonzero[-1],
          '; at p = 7 the t^7 term has v = 7/6 - 1 = 1/6: no strict gain')

    ch = choices()
    md = max_delta_norm()
    print('(4) target choices:', len(ch), ' max N(delta) with |minor| <= 112:', md,
          ' total bound', len(ch) * md)
    assert len(ch) == 54 and md == 224**2 and len(ch) * md == 2709504
    kc = kernel_counts()
    print('    kernel sizes on E(F_727)^2 versus N(det):', kc)
    assert all(n == k for _, n, k in kc)
    print('    PART4 lattice witness: sum of N(delta) over the 54 choices =', witness_total())

    W = [(1, 0), (0, -1), (-1, -1), (-3, -4), (4, -3), (-6, -1), (-1, -6), (-7, 2), (2, 7)]
    print('(5) witness, admissible phase pairs per centre: without unit test', phase_filter(W, False),
          ' with unit test', phase_filter(W, True))

    c = constants()
    print('(6) constants:')
    for k, v in c.items():
        print('   ', k, '=', mp.nstr(v, 12) if hasattr(v, 'ae') or isinstance(v, type(mpf(1))) else v)
    assert c['B_sec2'] < 2.1e12 and c['B_target'] < 2.1e12
    assert c['logH_extreme'] < 1.3e13
    assert c['prop_const'] > -0.04 and c['first_margin'] > 0
    assert c['word_cap'] == 679 and c['spread_const_equal']
    assert c['S_bound'] < mpf('5.7e18')
    assert c['total_lt'] < mpf('8e19') and c['logZ'] < mpf('8.1e20')
    assert all(v < c['charge_cap'] for v in c['small_prime_charges'].values())
    print('all assertions passed')
