#!/usr/bin/env python3
"""Independent small-range reconstruction of the strengthened profile sieve."""

from collections import Counter
import csv
from fractions import Fraction
import gzip
from functools import lru_cache
from itertools import product
from math import gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAMPLE_BOUND = 12
PRIMES = (5, 7, 13, 17, 31, 79, 149)
POSITIONS = (-1, 0, 1)


def read(path):
    with gzip.open(path, "rt", encoding="ascii") as fh:
        return {(int(row["left"]), int(row["middle"]), int(row["right"])): row
                for row in csv.DictReader(fh)}


def words(q):
    a, b, c = q
    return ((a, b, c), (-a, b, c), (a, b, -c), (-a, b, -c))


def vp(value, p):
    if not value:
        return float("inf")
    power = 0
    while value % p == 0:
        value //= p
        power += 1
    return power


def cusp_coordinates(p, digits, with_parity=False):
    # Derive the integrating coefficients by the differential equation
    # (1+4s) f'(s) = -2f(s), f(0)=1, and use exact rational integration.
    uncertainty = digits+(p == 2)
    root_precision = p**uncertainty
    ring = p**digits
    stride, align = (8, 4) if p == 2 else (3, 3)
    roots = {}
    for z in range(1, root_precision, align):
        roots.setdefault(z*z % root_precision, z % ring)
    a = 1
    diff = []
    for i in range(digits):
        diff.append(Fraction(a, 4*i+1))
        a = -2*(2*i+1)*a//(i+1)
    weights = {}
    for D in range(0, root_precision, stride):
        integrated = [a*D**(2*i) for i, a in enumerate(diff)]
        coeffs = [x.numerator*pow(x.denominator, -1, ring) % ring for x in integrated]
        values = {z: sum(c*pow(z, 4*i+1, ring) for i, c in enumerate(coeffs)) % ring
                  for z in set(roots.values())}
        for S in range(0, root_precision, stride):
            W = []
            for i in POSITIONS:
                X = (1+i*S) % root_precision
                # Recover y directly from the cubic, then take z=X/y.
                Y = roots[X*(X*X-D*D) % root_precision]
                z = X*pow(Y, -1, ring) % ring
                if z % align != 1:
                    z = -z % ring
                W.append(values[z])
            vals = tuple(W)
            depth = min(vp(S, p), uncertainty)
            if with_parity:
                lower = min(vp(D, p), uncertainty)
                for parity in ((0, 1) if lower == uncertainty else (lower % 2,)):
                    key = vals, depth, parity
                    weights[key] = min(lower, weights.get(key, uncertainty))
            else:
                weights[vals, depth] = True
    return weights


def secants_check():
    # Compute actual cusp additions via the integral secant equation, with
    # independently generated w from contraction. Test the logarithm on sums.
    count = 0
    for p, d, k, scalars in ((2, 8, 9, (1, 3, 5, 7, 8, 9)),
                              (3, 3, 5, (1, 2, 3, 4, 5, 7))):
        def log(t):
            a, result = 1, 0
            for i in range(k):
                term = Fraction(a*d**(2*i)*t**(4*i+1), 4*i+1)
                result += term.numerator*pow(term.denominator, -1, p**k)
                a = -2*(2*i+1)*a//(i+1)
            return result % p**k

        for t, u in product(scalars, repeat=2):
            if t == u:
                continue
            drop = vp(t-u, p)
            large = p**(k+drop)
            def w(x):
                last, nxt = None, 0
                while last != nxt:
                    last, nxt = nxt, (x**3-d*d*x*nxt*nxt) % large
                return nxt
            slope = (w(t)-w(u))//p**drop * pow((t-u)//p**drop, -1, p**k)
            intercept = w(t)-t*slope
            v = (t+u-2*d*d*slope*intercept*pow(1-d*d*slope*slope, -1, p**k)) % p**k
            assert log(v) == (log(t)+log(u)) % p**k
            count += 1
    print("Cusp group-law secants cross-checked:", count)


def small_screen(q, charts2, charts3):
    all_signs = []
    for p, digits, charts in ((2, 9, charts2), (3, 5, charts3)):
        allowed = {}
        for u in words(q):
            C, delta = sum(u), u[2]-u[0]
            cut = vp(C or delta, p) + (1+(C == 0) if p == 2 else 0)
            for (W, depth, parity), vd in charts.items():
                if depth > cut or sum(a*b for a, b in zip(u, W)) % p**digits:
                    continue
                if not C:
                    if p == 3 and vp(delta, p) < depth+1:
                        continue
                    if p == 2 and (u[1] % 4 != 2 or vp(delta, p) != depth-1):
                        continue
                levels = [vp(C, p), vp(delta, p)+depth-(p == 2),
                          vp(u[0]+u[2], p)+2*depth+(1 if p == 3 else -3)]
                if levels.count(min(levels)) not in ((2, 3) if p == 3 else (2,)):
                    continue
                key = u, parity
                allowed[key] = min(vd, allowed.get(key, 16))
        all_signs.append(allowed)
    restrict = [i for i in range(3) if q[i] in (1, 3, 9, 27)]
    bounds = []
    for ((left, par2), d2), ((right, par3), d3) in product(
            all_signs[0].items(), all_signs[1].items()):
        if len({left[i]*right[i] > 0 for i in restrict}) > 1:
            continue
        b0 = {(0, 0): 144, (1, 0): 72, (0, 1): 48, (1, 1): 24}[par2, par3]
        bounds.append(max(b0*b0+(b0+1)**2,(2**d2*3**d3)**2))
    return min(bounds, default=None)


def finite_add(p, D, P, Q):
    if P is None or Q is None:
        return Q if P is None else P
    x, y = P
    u, v = Q
    if x == u and (y+v) % p == 0:
        return None
    if P == Q:
        slope = (3*x*x-D*D)*pow(2*y, p-2, p) % p
    else:
        slope = (y-v)*pow(x-u, p-2, p) % p
    X = (slope*slope-x-u) % p
    return X, (-y-slope*(X-x)) % p


def multiple(p, d, P, n):
    if n < 0:
        P = (P[0], -P[1] % p)
        n = -n
    result = None
    for _ in range(n):
        result = finite_add(p, d, result, P)
    return result


def direct_charts(p):
    sq = {x*x % p for x in range(p)}
    # Projectivize the nine cells by squares. For zero centre, a nonzero
    # normalized step is a square because a cell equals that step.
    for m, d, s in list(product((1,), range(p), range(p)))+[(0, 1, s) for s in range(p)]+[(0, 0, 1)]:
        if all((m+i*s+j*d) % p in sq for i, j in product(POSITIONS, repeat=2)):
            yield m, d, s


@lru_cache(maxsize=None)
def direct_cone(p, q):
    # Parameterize the projective coefficient line, then evaluate the conic.
    pivot = next(i for i, a in enumerate(q) if a % p)
    i, j = (k for k in range(3) if k != pivot)
    for u, v in [(x, 1) for x in range(p)]+[(1, 0)]:
        x = [0]*3
        x[i], x[j] = u, v
        x[pivot] = -(q[i]*u+q[j]*v)*pow(q[pivot], p-2, p) % p
        if (x[0]**2-2*x[1]**2+x[2]**2) % p == 0:
            return True
    return False


@lru_cache(maxsize=None)
def finite_double_possible(p, c):
    nonsquare = next(a for a in range(1, p) if pow(a, (p-1)//2, p) == p-1)
    for D in (1, nonsquare):
        for P in product(range(p), repeat=2):
            x, y = P
            if (y*y-x**3+D*D*x) % p:
                continue
            Q = finite_add(p, D, P, P)
            if Q and multiple(p, D, Q, c) is None:
                return True
    return False


def direct_predicate(p, m, d, s, q):
    xs = [(m+i*s) % p for i in POSITIONS]
    if d and not s and (m*(m*m-d*d)) % p == 0:
        return direct_cone(p, q)
    if not d:
        if 0 in xs:
            c = q[xs.index(0)]
            return c % p == 0 or finite_double_possible(p, c)
        t = [next(z for z in range(p) if z*z*x % p == 1) for x in xs]
        return any(sum(a*b for a, b in zip(u, t)) % p == 0
                   and (s or sum(u) or (u[2]-u[0]) % p == 0) for u in words(q))
    pts = [(x, next(y for y in range(p) if (y*y-x*(x*x-d*d)) % p == 0)) for x in xs]
    for u in words(q):
        if not s and not sum(u) and (u[2]-u[0]) % p**(1+((3*m*m-d*d) % p == 0)):
            continue
        total = None
        for P, n in zip(pts, u):
            total = finite_add(p, d, total, multiple(p, d, P, n))
        if total is None:
            return True
    return False


def direct_odd(q, p, chart_list):
    for m, d, s in chart_list:
        if direct_predicate(p, m, d, s, q):
            return True
    return False


def check_certificate():
    baseline = read(HERE.parent/"effective"/"single-axis-74.csv.gz")
    residual = read(HERE/"residual-74.csv.gz")
    removed = read(HERE/"removed-74.csv.gz")
    assert len(baseline) == 176213 and len(residual) == 14663 and len(removed) == 5686
    assert residual.keys().isdisjoint(removed)
    assert residual.keys() | removed.keys() == {q for q, u in baseline.items() if not u["first_prime"]}
    charts2, charts3 = cusp_coordinates(2, 9, with_parity=True), cusp_coordinates(3, 5, with_parity=True)
    sample = sorted(q for q in (residual.keys() | removed.keys()) if max(q) <= SAMPLE_BOUND)
    direct_live = []
    for q in sample:
        predicted = q in residual or removed[q]["first_new_obstruction"].isdigit()
        # The norm-floor exclusions happen before processing the cusp tests.
        A = small_screen(q, charts2, charts3) if max(q) >= 5 else None
        assert predicted == bool(A), q
        if q in residual:
            assert A == int(residual[q]["height_A"]), q
        if predicted:
            direct_live.append(q)
    print("Independent 2/3 enumeration:", len(sample), "words,", len(direct_live), "survive")
    for p in PRIMES:
        charts = sorted(direct_charts(p), key=lambda x: (x[2] != 0, x[1] == 0))
        keep = [q for q in direct_live if direct_odd(q, p, charts)]
        assert set(direct_live)-set(keep) == {q for q in direct_live if q in removed
                                            and removed[q]["first_new_obstruction"] == str(p)}
        direct_live = keep
    assert set(direct_live) == set(sample)&residual.keys()
    print("Independent odd-prime chart and tangent-cone replay:", PRIMES, len(direct_live), "survive")
    checked = set()
    exact_pairs = 0
    for q, row in residual.items():
        signs = words(q)
        pairs = []
        for j, k in product(range(4), repeat=2):
            u, v = signs[j], signs[k]
            if not (sum(u) and sum(u) % 4 == 0 and (u[2]-u[0]) % 2):
                continue
            if not (sum(v) and sum(v) % 3 == 0 and (v[2]-v[0]) % 3):
                continue
            comparisons = [u[i]*v[i] for i in range(3) if q[i] in (1, 3, 9, 27)]
            if all(x > 0 for x in comparisons) or all(x < 0 for x in comparisons):
                pairs.append(f"{j} {k}")
        assert row["exact_cusp_pair"] == next(iter(pairs), "")
        exact_pairs += bool(pairs)
        p, d, y, order = (int(row["unit_hub_"+name]) for name in ("prime", "step", "y", "order"))
        u = words(q)[int(row["unit_hub_orientation"])]
        assert u[0] != u[2] and sum(u) % order == 0 and sum(u) % p != 0
        assert (3-d*d) % p != 0
        if (p, d, y, order) in checked:
            continue
        checked.add((p, d, y, order))
        assert all(p % i for i in range(2, isqrt(p)+1))
        assert y % p and (y*y-1+d*d) % p == 0
        assert all(pow((1+i*d) % p, (p-1)//2, p) == 1 for i in POSITIONS)
        assert all(multiple(p, d, (1, y), i) is not None for i in range(1, order))
        assert multiple(p, d, (1, y), order) is None
    print("Unit-ordinate hub witnesses:", len(checked), "distinct, all verified by repeated addition")
    assert exact_pairs == 11072
    print("Small-prime exact Hensel pairs:", exact_pairs, "checked independently")
    for q in (set(sample)&residual.keys()) | {q for q in residual if max(q) == 74 and q[0] == 1}:
        row = residual[q]
        e, A, r = (int(row[name]) for name in ("centre_floor", "height_A", "height_exponent"))
        assert e >= 65 and (2*e*e)**2000 > A**r
        assert e == 65 or (2*(e-1)**2)**2000 <= A**r
        c, unit, cap = (int(row[name]) for name in (
            "opposite_content_floor", "unit_ordinate_content_floor", "nonunit_depth_product_cap"))
        assert (c-1)**50 <= e**23 < c**50
        assert (unit-1)*cap < c <= unit*cap
        def admissible(k):
            return 4*k*k <= 3*(1000*max(q))**2 or 3*k*k <= 1000**2*sum(x*x for x in q)
        assert admissible(r) and not admissible(r+1)
    print("Integer height and depth brackets independently checked on the norm-12 and boundary samples")
    old3 = cusp_coordinates(3, 2)
    extra = []
    for q in residual.keys() | removed.keys():
        if not any((sum(a*w for a, w in zip(u, weights)) % 9 == 0 and
                    (vp(sum(u), 3) >= depth if sum(u) else vp(u[2]-u[0], 3) > depth))
                   for u in words(q) for weights, depth in old3):
            extra.append(q)
    assert len(extra) == 177 and (1, 4, 5) in extra
    print("Extra triadic zero-sum digit on the original mod-9 table:", len(extra), "exclusions")


def check_opposite_jets():
    for D, a in product((Fraction(1, 3), Fraction(2, 5), Fraction(-2, 3)),
                        (Fraction(3, 7), Fraction(-2, 7), Fraction(2))):
        V = [1+j*D for j in POSITIONS]
        f = [x*x for x in V]
        g = [-j*a*x/2 for j, x in zip(POSITIONS, V)]
        h = [Fraction(1, 5)+3*j*j*a*a/4 for j in POSITIONS]
        det = sum(f[i]*(g[(i+1)%3]*h[(i+2)%3]-g[(i+2)%3]*h[(i+1)%3]) for i in range(3))
        assert det == -a*(D*D/5+3*a*a/4)
    print("Opposite-log determinant cross-checked at nine rational specializations")


if __name__ == "__main__":
    secants_check()
    check_certificate()
    check_opposite_jets()
