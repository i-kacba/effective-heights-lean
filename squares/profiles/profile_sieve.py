#!/usr/bin/env python3
"""Strengthen the refereed one-axis profile table by exact local tests."""

import argparse
import csv
import gzip
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import lru_cache
from io import TextIOWrapper
from itertools import product
from math import comb, isqrt, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"effective"))
from check_certificate import condition, families, field_add, signs, square_roots

OFFSETS = (-1, 0, 1)
PRECISION = {2: 9, 3: 5}
ALIGNED = {2: 4, 3: 3}
SIEVE_LIMIT = 947


def valuations(x, p, bound):
    """Lower valuation from a residue modulo p**bound."""
    for k in range(bound):
        if x % p:
            return k
        x //= p
    return bound


def norm(q):
    return max(q)


def discriminant(q):
    a, b, c = q
    return 2*(a*a+c*c)-b*b


def orientation(q, j):
    return signs(q)[j]


def total_and_difference(q, j):
    a, b, c = orientation(q, j)
    return a+b+c, c-a


def depth_ok(total, difference, p, depth):
    loss = (1 if total else 2) if p == 2 else 0
    return (total or difference) % p**max(0, depth-loss) == 0


def valuation_gate(a, b, c, p, depth):
    """Minimum valuation must occur twice in the exact local logarithms."""
    infinite = 100
    def order(x):
        return valuations(x, p, infinite)
    first = order(a+b+c)
    odd = order(c-a)+depth-(p == 2)
    even = order(a+c)+2*depth+(-3 if p == 2 else 1)
    least = min(first, odd, even)
    count = (first, odd, even).count(least)
    return count == 2 if p == 2 else count >= 2


def zero_cusp_refinement(total, difference, middle, p, depth, exact_depth):
    if total:
        return True
    if p == 3:
        return difference % 3**(depth+1) == 0
    if middle % 4 != 2:
        return False
    power = 2**(depth-1)
    return difference % power == 0 and (not exact_depth or difference % (2*power) != 0)


def residue_log(t, d, p, precision):
    """Formal cusp logarithm modulo p**precision for p|d and integral t."""
    M = p**precision
    value = t
    g = ((d*d)*(t**4)) % M
    term = g
    for k in range(1, precision):
        denom = 4*k+1
        power = p**valuations(denom, p, precision)
        # Recompute at the required higher precision if dividing by p.
        if power == 1:
            numerator = comb(2*k, k)*term % M
        else:
            numerator = (comb(2*k, k)*pow(d*d*t**4, k, M*power)
                         % (M*power))//power
        value += (-1)**k*numerator*t*pow(denom//power, -1, M)
        term = term*g % M
    return value % M


def unit_roots(p, exponent):
    M = p**exponent
    align = ALIGNED[p]
    return {t*t % M: t for t in range(M) if t % align == 1}


def small_charts(p):
    """All normalized step residues and logarithm weights at the small places."""
    k = PRECISION[p]
    root_exp = k+(p == 2)
    M, R = p**k, p**root_exp
    roots = unit_roots(p, root_exp)
    step = 8 if p == 2 else 3
    for d in range(0, R, step):
        # The extra dyadic root digit is only for taking square roots modulo M.
        for s in range(0, R, step):
            xs = [1+i*s for i in OFFSETS]
            tau = [roots[x*pow(x*x-d*d, -1, R) % R] for x in xs]
            ell = [residue_log(t, d, p, k) for t in tau]
            quotient = pow(ell[1], -1, M)
            yield (d, s, valuations(d, p, root_exp), valuations(s, p, root_exp),
                   ell[0]*quotient % M, ell[2]*quotient % M)


def small_tables(p, profiles):
    """Store representative charts by orientation and possible twist parity."""
    k = PRECISION[p]
    M = p**k
    root_exp = k+(p == 2)
    pool = set(profiles)
    end_pairs = sorted({(a, c) for a, _, c in profiles})
    retained = {q: {} for q in profiles}
    groups = {}
    for d, s, vd, vs, left, right in small_charts(p):
        for parity in ((0, 1) if vd == root_exp else (vd % 2,)):
            key = left, right, vs, parity
            if key not in groups or vd < groups[key][2]:
                groups[key] = (d, s, vd)
    limit = max(map(norm, profiles))
    for (left, right, vs, parity), (d, s, vd) in groups.items():
        for j in range(4):
            a0, _, c0 = orientation((1, 1, 1), j)
            for a, c in end_pairs:
                b = (-a0*a*left-c0*c*right) % M
                q = (a, b, c)
                if b > limit or q not in pool:
                    continue
                total, diff = a0*a+b+c0*c, c0*c-a0*a
                if not depth_ok(total, diff, p, vs):
                    continue
                if not zero_cusp_refinement(total, diff, b, p, vs, vs < root_exp):
                    continue
                if vs < root_exp and not valuation_gate(a0*a, b, c0*c, p, vs):
                    continue
                key = (j, parity)
                old = retained[q].get(key)
                if old is None or vd < old[2]:
                    retained[q][key] = (d, s, vd)
    return retained, len(groups)


def rigid_at_small_places(q):
    # At a prime of a row content the scaled finite mark has order dividing
    # the coefficient. An order divisible by three forces (3/p)=1.
    return tuple(i for i, n in enumerate(q) if n in (1, 3, 9, 27))


def compatible_signs(q, j, k):
    fixed = rigid_at_small_places(q)
    if len(fixed) <= 1:
        return True
    u, v = orientation(q, j), orientation(q, k)
    return len({u[i] == v[i] for i in fixed}) == 1


def small_pairs(q, at_two, at_three):
    for (j, jparity), (d, s, vd) in at_two.items():
        for (k, kparity), (dd, ss, wd) in at_three.items():
            if compatible_signs(q, j, k):
                n0 = 2**jparity*3**kparity
                b = 4*n0*(6//n0)**2
                A = max((b+1)**2+b*b, (2**vd*3**wd)**2)
                yield A, (j, jparity, d, s, k, kparity, dd, ss)


@lru_cache(maxsize=None)
def min_centre(A, r):
    # Integer certificate for (2e^2)^2000>A^r. Decimal only seeds the bracket.
    with localcontext() as ctx:
        ctx.prec = max(60, A.bit_length()*r//4000+12)
        seed = int((Decimal(A).ln()*r/4000-Decimal(2).ln()/2).exp())
    target = A**r
    e = max(65, seed)
    while (2*e*e)**2000 <= target:
        e += 1
    while e > 65 and (2*(e-1)**2)**2000 > target:
        e -= 1
    return e


def height_exponent(q):
    return max(isqrt(3*(1000*norm(q))**2)//2,
               isqrt(1000**2*sum(x*x for x in q)//3))


def small_depth_cap(q, p):
    caps = []
    for j in range(4):
        total, diff = total_and_difference(q, j)
        if total:
            caps.append(valuations(total, p, 16)+(p == 2))
        elif p == 3:
            caps.append(valuations(diff, p, 16)-1)
        elif q[1] % 4 == 2:
            caps.append(valuations(diff, p, 16)+1)
    return max(caps)


def nonunit_depth_cap(q):
    """Bound the combined shared and good ramified-torsion part of F_S."""
    factors = []
    for j in range(4):
        total, diff = total_and_difference(q, j)
        factors.append(abs(total//2) if total else abs(diff))
    assert all(factors)
    return 4*prod(factors)


@lru_cache(maxsize=None)
def primes(limit):
    return tuple(p for p in range(2, limit+1)
                 if all(p % q for q in range(2, isqrt(p)+1)))


def point_order(p, d, point):
    running = field_add(point, point, p, d)
    k = 2
    while running is not None:
        running = field_add(running, point, p, d)
        k += 1
    return k


def unit_hubs(p, cutoff):
    """Good collapsed board families with a nonzero ordinate on the D-axis."""
    roots = square_roots(p)
    hubs = {}
    for d in range(1, (p+1)//2):
        if (1+d) % p not in roots or (1-d) % p not in roots:
            continue
        ordinate = roots[(1-d*d) % p][0]
        if ordinate == 0:
            continue
        order = point_order(p, d, (1, ordinate))
        if order <= cutoff:
            hubs.setdefault((order, (3-d*d) % p == 0), (1, d, 0, ordinate))
    return hubs


def cone_possible(p, q):
    return discriminant(q) % p in square_roots(p)


def unit_hub_allows(p, order, critical, total, diff):
    return total % order == 0 if total else diff % p**(1+critical) == 0


def odd_reason(p, m, d, s, q):
    """Necessity on an admissible normalized residue from families(p)."""
    if d and not s:
        y2 = (m*(m*m-d*d)) % p
        if not y2:
            return "torsion cone" if cone_possible(p, q) else ""
        order = point_order(p, d, (m, square_roots(p)[y2][0]))
        critical = (3*m*m-d*d) % p == 0
        if any(unit_hub_allows(p, order, critical, *total_and_difference(q, j))
               for j in range(4)):
            return "unit-ordinate"
        return ""
    if condition(p, m, d, s)(q):
        return "existing predicate"
    return ""


def tighten_odd(p, profiles):
    """Return exclusions and regular witnesses for words failing the cone."""
    # The old shortcut applies precisely when a collapsed finite torsion
    # chart exists. Else the original exact projection is unchanged.
    if p % 8 == 3:
        roots = square_roots(p)
        critical_steps = [d for d in roots.get(3, ())
                          if (1+d) % p in roots and (1-d) % p in roots]
        if not critical_steps:
            return [], {}
        left = [q for q in profiles if any(not C and v % p == 0 and v % (p*p)
                for C, v in (total_and_difference(q, j) for j in range(4)))]
    else:
        left = [q for q in profiles if not cone_possible(p, q)]
    if not left:
        return [], {}
    witnesses = {}
    hubs = unit_hubs(p, 3*max(map(norm, left)))
    after = []
    for q in left:
        sums = [total_and_difference(q, j) for j in range(4)]
        hub = next((h for (order, critical), h in hubs.items()
                    if any(unit_hub_allows(p, order, critical, total, diff)
                           for total, diff in sums)), None)
        if hub is not None:
            witnesses[q] = hub[:3]
        else:
            after.append(q)
    if not after:
        return [], witnesses
    seen = set()
    for m, d, s in families(p):
        if d and not s:
            # Good hubs were checked above, or these are failed torsion cones.
            # The central-zero normalized chart is always torsion when s=0.
            continue
        key = m, d*d % p, s
        if key in seen:
            continue
        seen.add(key)
        accept = condition(p, m, d, s)
        still = []
        for q in after:
            if accept(q):
                witnesses[q] = (m, d, s)
            else:
                still.append(q)
        if not still:
            return [], witnesses
        after = still
    return after, witnesses


def each_sum_witness(sums, highest=222):
    witnesses = {}
    if not sums:
        return witnesses
    for p in primes(947):
        if p < 5:
            continue
        hubs = unit_hubs(p, highest)
        for total in sums - witnesses.keys():
            if total % p == 0:
                continue
            for (order, critical), (_, d, _, y) in hubs.items():
                if not critical and total % order == 0:
                    witnesses[total] = (p, d, y, order)
                    break
        if len(witnesses) == len(sums):
            return witnesses
    # For p=3 mod 4 the doubled group has order (p+1)/4.
    # Only scan later primes where some missing sum has an odd common
    # divisor with that order or where the doubled group can have order 4.
    from math import gcd

    for p in primes(4000):
        if p <= 947 or p % 4 != 3:
            continue
        missing = {c for c in sums-witnesses.keys()
                   if gcd(c, (p+1)//4) > 2 and c % p}
        if not missing:
            continue
        hubs = unit_hubs(p, highest)
        for total in missing:
            for (order, critical), (_, d, _, y) in hubs.items():
                if not critical and total % order == 0:
                    witnesses[total] = (p, d, y, order)
                    break
        if len(witnesses) == len(sums):
            return witnesses
    raise AssertionError(f"Missing regular torsion witnesses: {sums-witnesses.keys()}")


def hub_orientation(q):
    # Reverse the third coefficient at the 13 equal-endpoint survivors,
    # whose middle coefficient is at least four.
    return 2 if q[0] == q[2] else 0


def exact_cusp_pair(q):
    """Sufficient criterion for Hensel families at both 2 and 3."""
    allowed = []
    for p, minimum in ((2, 2), (3, 1)):
        allowed.append([j for j in range(4)
                        for C, diff in [total_and_difference(q, j)]
                        if C and valuations(C, p, 16) >= minimum and diff % p])
    return next(((j, k) for j in allowed[0] for k in allowed[1]
                 if compatible_signs(q, j, k)), None)


@lru_cache(maxsize=None)
def opposite_floor(e):
    power = e**23
    low, high = 0, e+1
    while low+1 < high:
        mid = (low+high)//2
        if mid**50 <= power:
            low = mid
        else:
            high = mid
    return high


def input_rows(bound):
    source = HERE.parent/"effective"/"single-axis-74.csv.gz"
    with gzip.open(source, "rt", encoding="ascii") as f:
        for row in csv.DictReader(f):
            q = tuple(int(row[x]) for x in ("left", "middle", "right"))
            if norm(q) <= bound:
                yield q, row["first_prime"]


def write_csv(path, fields, rows):
    with path.open("wb") as raw, gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as zipped:
        with TextIOWrapper(zipped, encoding="ascii", newline="") as stream:
            out = csv.writer(stream, lineterminator="\n")
            out.writerow(fields)
            out.writerows(rows)


def legacy_refinements(original):
    """Count the two zero-sum refinements on the original cusp moduli."""
    from check_certificate import cusp_data

    removals = {}
    for p in (2, 3):
        charts = []
        root = 128 if p == 2 else 9
        root_exp = 7 if p == 2 else 2
        for _, d, s in families(p):
            modulus, weights, _, _ = cusp_data(p, d*d % root, s)
            dep = valuations(s, p, root_exp)
            charts.append((modulus, weights, dep))
        removed = []
        for q in original:
            if not any((sum(a*w for a, w in zip((a, b, c), weights)) % modulus == 0
                        and depth_ok(a+b+c, c-a, p, dep)
                        and zero_cusp_refinement(a+b+c, c-a, b, p, dep, dep < root_exp))
                       for a, b, c in signs(q) for modulus, weights, dep in charts):
                removed.append(q)
        removals[p] = removed
    return removals


def run_sieve(bound, limit):
    rows = list(input_rows(bound))
    original = sorted((q for q, p in rows if not p), key=lambda q: (norm(q), q))
    candidates = [q for q in original if norm(q) >= 5]
    print("baseline", len(rows), len(original), "first twenty", original[:20], flush=True)
    by_two, size2 = small_tables(2, candidates)
    by_three, size3 = small_tables(3, candidates)
    data = {}
    dropped = {q: "norm floor" for q in original if norm(q) < 5}
    for q in candidates:
        opts = list(small_pairs(q, by_two[q], by_three[q]))
        if opts:
            A, witness = min(opts)
            data[q] = (A, height_exponent(q), witness)
        else:
            dropped[q] = "2/3 log and sign compatibility"
    print("small-chart pattern counts", size2, size3, "after 2/3", len(data), flush=True)
    profiles = list(data)
    failed_cone = {q: 0 for q in profiles}
    relevant = [p for p in primes(limit) if p >= 5]
    for i, p in enumerate(relevant):
        rejects, witness = tighten_odd(p, profiles)
        rejected_set = set(rejects)
        for q in rejects:
            dropped[q] = str(p)
        if p % 8 != 3:
            for q in witness:
                failed_cone[q] |= 1 << i
        profiles = [q for q in profiles if q not in rejected_set]
        if rejected_set:
            print("odd-prime", p, "removed", len(rejects), "surviving", len(profiles), flush=True)
    totals = {sum(orientation(q, hub_orientation(q))) for q in profiles}
    assert all(c >= 4 and c % 2 == 0 for c in totals)
    hubs = each_sum_witness(totals)
    return rows, original, profiles, data, dropped, failed_cone, hubs, relevant


def output_rows(profiles, data, failed_cone, hubs):
    fields = ("left", "middle", "right", "norm", "signed_sums", "discriminant",
              "depth_2_cap", "depth_3_cap", "nonunit_depth_product_cap", "height_A",
              "height_exponent", "centre_floor", "opposite_content_floor",
              "unit_ordinate_content_floor", "small_chart_witness", "exact_cusp_pair",
              "failed_cone_mask", "unit_hub_orientation", "unit_hub_prime",
              "unit_hub_step", "unit_hub_y", "unit_hub_order")
    yield fields
    for q in profiles:
        A, r, witness = data[q]
        e = min_centre(A, r)
        total_floor = opposite_floor(e)
        cap = nonunit_depth_cap(q)
        unit_floor = (total_floor-1)//cap+1
        j = hub_orientation(q)
        C, delta = total_and_difference(q, j)
        assert delta
        small = exact_cusp_pair(q)
        yield (*q, norm(q), " ".join(str(sum(c)) for c in signs(q)), discriminant(q),
               small_depth_cap(q, 2), small_depth_cap(q, 3), cap, A, r, e,
               total_floor, unit_floor, " ".join(map(str, witness)),
               "" if small is None else " ".join(map(str, small)),
               hex(failed_cone[q]), j, *hubs[C])


def record(path, rows, check, zipped=True):
    if check:
        loader = gzip.open if zipped else Path.open
        with loader(path, "rt" if zipped else "r", encoding="ascii", newline="") as source:
            from itertools import zip_longest

            for expected, line in zip_longest(rows, csv.reader(source)):
                assert expected is not None and list(map(str, expected)) == line, (path.name, line)
        return
    if zipped:
        stream = iter(rows)
        write_csv(path, next(stream), stream)
    else:
        with path.open("w", encoding="ascii", newline="") as target:
            csv.writer(target, lineterminator="\n").writerows(rows)


def export(bound, limit, check):
    rows, original, profiles, data, dropped, failed_cone, hubs, relevant = run_sieve(bound, limit)
    record(HERE/f"residual-{bound}.csv.gz", output_rows(profiles, data, failed_cone, hubs), check)
    def removals():
        yield "left", "middle", "right", "first_new_obstruction"
        yield from ((*q, dropped[q]) for q in original if q in dropped)
    record(HERE/f"removed-{bound}.csv.gz", removals(), check)
    tables = [Counter(map(norm, qs)) for qs in
              ([q for q, _ in rows], original, data, profiles)]
    def counts():
        yield "norm", "input_profiles", "input_survivors", "after_small_primes", "residual"
        yield from ((n, *(table[n] for table in tables)) for n in range(1, bound+1))
    record(HERE/f"counts-{bound}.csv", counts(), check, zipped=False)
    print("odd-prime bit order", relevant, flush=True)
    by_place = legacy_refinements(original)
    print("old cusp tables plus zero-sum refinement only:",
          {p: len(qs) for p, qs in by_place.items()}, flush=True)
    for p, qs in by_place.items():
        low = [q for q in qs if norm(q) <= 5]
        print("low norm excluded by extra zero-sum digit at", p, low, flush=True)
    print("residual", len(profiles), "first twenty", profiles[:20], flush=True)
    print("unit hubs", len(hubs), "max prime", max((p for p, *_ in hubs.values()), default=0), flush=True)
    print("exact Hensel cusp pairs", sum(exact_cusp_pair(q) is not None for q in profiles), flush=True)


def print_residues(q, p):
    if p in PRECISION:
        M = p**PRECISION[p]
        print("D,S modulo", M*p**(p == 2), "formal log modulo", M)
        for d, s, _, vs, left, right in small_charts(p):
            valid = []
            for j in range(4):
                a, b, c = orientation(q, j)
                root_exp = PRECISION[p]+(p == 2)
                if (a*left+b+c*right) % M or not depth_ok(a+b+c, c-a, p, vs):
                    continue
                if not zero_cusp_refinement(a+b+c, c-a, b, p, vs, vs < root_exp):
                    continue
                if vs < root_exp and not valuation_gate(a, b, c, p, vs):
                    continue
                valid.append(j)
            if valid:
                print(1, d, s, valid)
        return
    for m, d, s in families(p):
        reason = odd_reason(p, m, d, s, q)
        if reason:
            print(m, d, s, reason)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=74)
    parser.add_argument("--prime-limit", type=int, default=SIEVE_LIMIT)
    parser.add_argument("--residues", type=int, nargs=4, metavar=("A", "B", "C", "P"))
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="generate the certificate files")
    mode.add_argument("--check", action="store_true", help="verify the certificate files")
    mode.add_argument("--conditional-height", nargs=5, metavar=("A", "B", "C", "SLOPE", "INTERCEPT"))
    args = parser.parse_args()
    if not 5 <= args.bound <= 74 or not 5 <= args.prime_limit <= SIEVE_LIMIT:
        parser.error("this replay uses the bound-74 baseline and odd primes through 947")
    if args.residues:
        a, b, c, p = args.residues
        if p not in primes(SIEVE_LIMIT):
            parser.error("residue query needs a prime through 947")
        print_residues((a, b, c), p)
    elif args.conditional_height:
        *q, slope, intercept = args.conditional_height
        lower = (max(map(int, q))-Fraction(intercept))/Fraction(slope)
        print("Conditional lower bound on log(e):", lower)
    elif args.write or args.check:
        export(args.bound, args.prime_limit, args.check)
    else:
        run_sieve(args.bound, args.prime_limit)
