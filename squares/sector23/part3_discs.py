"""First obstructing place for each bounded two-support word, and independent certificate comparison."""
from functools import cache
from math import isqrt


def division_denom(q, x, p):
    """Division polynomial on y²=x³-x, with 2y removed at even indices."""
    four_y = 16 * (x**3 - x)**2 % p

    @cache
    def w(n):
        if n <= 4:
            return (0, 1, 1, 3*x**4-6*x*x-1, 2*(x**6-5*x**4-5*x*x+1))[n] % p
        m = n // 2
        if n % 2:
            lhs = w(m+2)*w(m)**3
            rhs = w(m-1)*w(m+1)**3
            return (lhs*four_y-rhs if m % 2 == 0 else lhs-rhs*four_y) % p
        return w(m)*(w(m+2)*w(m-1)**2-w(m-2)*w(m+1)**2) % p

    return w(q)


def entries(n, d, p):
    """Three signed numerator forms and their common denominator, homogenized."""
    delta = (-1)**((n-1)//2)
    r = (n*n-1)//4
    if d is None:
        return (1,delta*n,1), delta
    b = n if d == 0 else pow(d,2*r,p)*division_denom(n,pow(d,-1,p),p) % p
    nums = []
    for e in (-1,0,1):
        den = (1-e*d) % p
        slope = 3*e*e-1
        norm = delta*pow(slope,r,p)
        if den:
            u = (e+slope*d*pow(den,-1,p)) % p
            v = pow(den,2*r,p)*division_denom(n,u,p)
        else:
            v = n*pow(slope*d,2*r,p)
        nums.append(v*pow(norm,-1,p) % p)
    return tuple(nums), b


def unit(a, b, adjacent):
    if adjacent:
        return (-1)**((b-1)//2) if a%8 in (1,7) else None
    if a%8 not in (1,7) or b%8 not in (1,7):
        return None
    return int(a%8 != b%8)


def residue_charts(row, p, local, all_columns=True):
    left,middle,right = row
    adjacent = bool(middle)
    a,b = (right,middle) if adjacent else (left,right)
    twist = unit(a,b,adjacent)
    assert twist is not None
    sq = {j*j%p for j in range(p)}
    roots = [j for j in range(p) if j*j%p==(2 if adjacent else -1)%p]
    old, new = [], []
    for d in [None, *range(p)]:
        if d is None:
            if -1 % p not in sq:
                continue
        elif (1+d)%p not in sq or (1-d)%p not in sq:
            continue
        na,da = local(a,d,p)
        nb,db = local(b,d,p)
        ratios = [(x*da%p,y*db%p) for x,y in zip(nb,na)]
        assert all(u or v for u,v in ratios)
        if adjacent:
            if any((2*v*v-u*u)%p not in sq for u,v in ratios):
                continue
            fits = all((u+t*v)*twist*(1+t)%p in sq
                       for u,v in (ratios if all_columns else ratios[1:2]) for t in roots)
        else:
            if any((2*(u*u+v*v))%p not in sq for u,v in ratios):
                continue
            fits = all((u+t*v)*(1+t)*t**twist%p in sq
                       for u,v in (ratios if all_columns else ratios[1:2]) for t in roots)
        old.append(d)
        if fits:
            new.append(d)
    return old, new


def source_rows():
    import csv, gzip
    from pathlib import Path
    table = Path(__file__).resolve().parents[1]/"profiles"/"residual-74.csv.gz"
    with gzip.open(table,"rt") as source:
        rows = [tuple(int(r[k]) for k in ("left","middle","right")) for r in csv.DictReader(source)]
    return sorted(r for r in rows if 0 in r)


def classify(limit=307, all_columns=True):
    rows = source_rows()
    result = {}
    for row in rows:
        l,m,r = row
        if unit(r if m else l,m or r,bool(m)) is None:
            result[row] = 2
    for p in range(5,limit+1,2):
        if any(p%k==0 for k in range(2,isqrt(p)+1)):
            continue
        local = cache(entries)
        for row in rows:
            if row in result:
                continue
            if not residue_charts(row,p,local,all_columns)[1]:
                result[row] = p
        local.cache_clear()
    return [(r,result.get(r,0)) for r in rows]


def seven_control():
    """Independent test of the two saturated boundary pairs at 7."""
    squares = {0, 1, 2, 4}

    def boundary(a, b):
        delta = (-1)**((b-1)//2)
        return (2*b*b-a*a) % 7 in squares and all(
            (a+t*b)*pow(delta*(1+t), -1, 7) % 7 in squares for t in (3, -3))

    excluded = []
    checked = 0
    local = cache(entries)
    for a in range(1, 56, 2):
        if a % 8 not in (1, 7):
            continue
        for b in range(1, 28, 2):
            if a % 7 == b % 7 == 0:
                continue
            expected = ([0] if boundary(a,b) else []) + ([1,6] if boundary(b,a) else [])
            assert residue_charts((0,b,a), 7, local)[1] == expected, (a,b)
            checked += 1
            if a == 1 and not expected:
                excluded.append(b)
    assert excluded == [3,7,9,11,17,19,21,25]
    print("Adjacent residue pairs checked at 7:", checked, "excluded q modulo 28:", excluded)


def rational_control():
    """Compare the shifted forms with direct chord additions on E_4896/Q."""
    from fractions import Fraction

    step = 4896
    seed = (Fraction(145**2), Fraction(127*145*161))
    x0, y0 = seed
    assert y0*y0 == x0*(x0*x0-step*step)
    point = seed
    comparisons = 0
    xs = {}
    for n in range(1, 14):
        x, y = point
        xs[n] = x/step
        if n % 2:
            for h in (-1, 0, 1):
                cell = x-h*step
                assert isqrt(cell.numerator)**2 == cell.numerator
                assert isqrt(cell.denominator)**2 == cell.denominator
            for p in (31, 41, 73, 97, 103):
                if x.denominator % p == 0:
                    continue
                d = step*pow(int(x0), -1, p) % p
                nums, den = entries(n, d, p)
                for h, numerator in zip((-1, 0, 1), nums):
                    diff = den**2*(x-h*step)-numerator**2*(x0-h*step)
                    assert diff.numerator % p == 0 and diff.denominator % p
                    comparisons += 1
        slope = (3*x*x-step*step)/(2*y) if n==1 else (y-y0)/(x-x0)
        nx = slope*slope-x-x0
        point = nx, slope*(x-nx)-y
    from math import log, log1p

    def real_height(x):
        w = float(1/x)
        value = log(float(x))/2
        for k in range(1, 28):
            value += log1p(w*w)/4**k
            w = 4*w*(1-w*w)/(1+w*w)**2
        return value

    errors = []
    for n in (3, 5, 7, 9, 11):
        lhs = real_height(xs[n+1])+real_height(xs[n-1])
        rhs = 2*(real_height(xs[1])+real_height(xs[n]))-log(float(abs(xs[n]-xs[1])))
        errors.append(abs(lhs-rhs))
    assert max(errors) < 2e-12
    print("Real parallelogram, maximum absolute discrepancy:", max(errors))
    return comparisons


def verify(recompute_independent=False):
    import csv
    from collections import Counter
    from pathlib import Path

    middle = dict(classify(all_columns=False))
    three = dict(classify(all_columns=True))
    table = Path(__file__).resolve().parents[1] / "profiles" / "two-support-74.csv"
    with table.open(newline="", encoding="ascii") as source:
        records = list(csv.DictReader(source))
    assert len(middle) == len(three) == 103 and len(records) == 206
    checked = set()
    for entry in records:
        raw = tuple(int(entry[k]) for k in ("left", "middle", "right"))
        row = min(raw, raw[::-1])
        assert middle[row] == int(entry["first_middle_column_obstruction_prime"] or 0), row
        assert three[row] == int(entry["first_three_column_obstruction_prime"] or 0), row
        a, b = [v for v in row if v]
        assert int(entry["genus"]) == 24*(a*a+b*b-1)-31
        checked.add(raw)
    assert checked == set(three) | {r[::-1] for r in three}
    if recompute_independent:
        import sys
        sys.path.insert(0, str(table.parent))
        from two_support_descent import classify as polynomial_classify
        _, independent_middle, independent_three = polynomial_classify(sorted(three))
        for row in three:
            assert independent_middle.get(row, 0) == middle[row], row
            assert independent_three.get(row, 0) == three[row], row
        print("Independent polynomial replay recomputed all first places.")

    counts = Counter(three.values())
    assert counts == {0:33, 2:30, 5:3, 7:20, 17:6, 23:1, 31:5,
                      73:2, 103:1, 127:1, 151:1}
    assert Counter(middle.values())[0] == 42

    def square(t):
        return t >= 0 and isqrt(t)**2 == t

    reversed_only = []
    for (l,m,r), obstruction in three.items():
        a,b = (r,m) if m else (l,r)
        direct = square(2*b*b-a*a) if m else square((a*a+b*b)//2)
        reverse = bool(m) and square(2*a*a-b*b)
        assert (not obstruction) == (unit(a,b,bool(m)) is not None and (direct or reverse))
        if not obstruction and not direct:
            reversed_only.append((l,m,r))
    assert sorted(reversed_only) == [(0,7,17),(0,23,65),(0,49,41)]
    assert residue_charts((0,31,1),7,entries,False)[1] == [1,6]
    assert residue_charts((0,31,1),7,entries,True)[1] == []
    seven_control()
    print("Shifted-form congruences on rational doubles:", rational_control())
    print("Both first places and genus agree on 103 canonical profiles, 206 orientations.")
    print("Middle only:", sorted(Counter(middle.values()).items()))
    print("Three columns:", sorted(counts.items()))
    print("Survive with reversed boundary only:", reversed_only)
    print("Survive (0,q,1):", [q for (l,q,r),p in three.items() if not p and l==0 and r==1])


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recompute-independent", action="store_true",
                        help="also run the profile authors' PARI/FLINT implementation")
    verify(parser.parse_args().recompute_independent)
