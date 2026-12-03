"""Exact two-place test for the common integral plane of nine Mordell marks."""
from csv import reader
from itertools import combinations, permutations
from math import gcd, isqrt, prod
from pathlib import Path

ELL = 509
PRIMES = (9161, 15269)
PAIRS = list(combinations(range(9), 2))
GRID = (72, 165, 618, 115, 178, 619, 675, 678, -543202659)
# Positive entries encode roots; a negative entry encodes minus the cube value.


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def add(a, b, p):
    if a is None:
        return b
    if b is None:
        return a
    x, y = a
    u, v = b
    if x == u:
        if (y + v) % p == 0:
            return None
        slope = 3*x*x * pow(2*y, -1, p) % p
    else:
        slope = (v-y) * pow(u-x, -1, p) % p
    s = (slope*slope-x-u) % p
    return s, (slope*(x-s)-y) % p


def multiple(a, n, p):
    result = None
    while n:
        if n % 2:
            result = add(result, a, p)
        a = add(a, a, p)
        n //= 2
    return result


def elementary(x):
    return sum(x), sum(a*b for a, b in combinations(x, 2)), prod(x)


def projected_row(values, p, ell):
    assert prime(p) and prime(ell) and p % 3 == 2
    assert (p+1) % ell == 0 and ((p+1)//ell) % ell
    m = [n**3 if n > 0 else -n for n in values]
    P = [m[3*i]-m[0] for i in range(3)]
    Q = [-m[j] for j in range(3)]
    assert all(m[3*i+j] == P[i]-Q[j] for i in range(3) for j in range(3))
    s1, s2, s3 = [a-b for a, b in zip(elementary(P), elementary(Q))]
    disc = s2*s2-4*s1*s3
    if disc % p == 0 or any(n % p == 0 for n in m):
        return None
    roots = [pow(n, pow(3, -1, p-1), p) for n in m]
    points = []
    for c in range(9):
        i, j = divmod(c, 3)
        row = [3*i+k for k in range(3) if k != j]
        col = [3*k+j for k in range(3) if k != i]
        x = 4*prod(roots[k] for k in row+col) % p
        y = 4*(prod(m[k] for k in row)+prod(m[k] for k in col)-s1*m[c]) % p
        assert (y*y-x**3-16*disc) % p == 0
        points.append(multiple((x, y), (p+1)//ell, p))
    base = next((pt for pt in points if pt is not None), None)
    if base is None:
        return (0,)*9
    step = isqrt(ell)+1
    assert multiple(base, ell, p) is None
    logs = {}
    pt = None
    for i in range(step):
        logs[pt] = i
        pt = add(pt, base, p)
    giant = pt[0], -pt[1] % p
    row = []
    for target in points:
        cur = target
        for j in range(step):
            if cur in logs:
                exponent = (step*j+logs[cur]) % ell
                assert multiple(base, exponent, p) == target
                row.append(exponent)
                break
            cur = add(cur, giant, p)
        else:
            raise AssertionError("projected discrete logarithm missing")
    return tuple(row)


def centered(n, ell):
    r = n % ell
    return r if r <= ell//2 else r-ell


def minors(a, b):
    return [a[i]*b[j]-a[j]*b[i] for i, j in PAIRS]


def line_relations(a, b):
    """Primitive centred integral lifts for the six *separate* packet tests."""
    result = []
    for perm in permutations(range(3)):
        i, j, k = (3*r+perm[r] for r in range(3))
        ds = (a[j]*b[k]-a[k]*b[j], a[k]*b[i]-a[i]*b[k], a[i]*b[j]-a[j]*b[i])
        candidates = set()
        for u in range(1, ELL):
            w = tuple(centered(u*d, ELL) for d in ds)
            if gcd(*w) == 1 and max(map(abs, w)) <= 112:
                assert sum(n*x for n, x in zip(w, (a[i],a[j],a[k]))) % ELL == 0
                assert sum(n*x for n, x in zip(w, (b[i],b[j],b[k]))) % ELL == 0
                candidates.add(w)
        result.append(min(candidates, key=lambda w:(sum(n*n for n in w), w))
                      if candidates else None)
    return result


def distances(ds):
    return [max(abs(centered(u*d, ELL)) for d in ds) for u in range(1, ELL)]


def plucker(w):
    m = dict(zip(PAIRS, w))
    return all(m[i,j]*m[k,l]-m[i,k]*m[j,l]+m[i,l]*m[j,k] == 0
               for i,j,k,l in combinations(range(9),4))


def check_grid():
    a, b = [projected_row(GRID, p, ELL) for p in PRIMES]
    ds = minors(a, b)
    spread = min(distances(ds))
    lifts = [u for u in range(1, ELL)
             if plucker([centered(u*d, ELL) for d in ds])]
    assert spread == 222 and not lifts and all(line_relations(a,b))
    print("two projected rows", a, b)
    print("minimum max minor", spread, "centred Pluecker lifts", lifts)
    print("shortest separate packet relations", line_relations(a,b))
    return a,b


def archive_counts():
    path = Path(__file__).resolve().parents[2]/"barrier/programme-a/archive.csv"
    boards = [tuple(map(int, row[1:])) for row in reader(path.open())]
    assert len(boards) == 227
    spreads = []
    for grid in boards:
        a, b = [projected_row(grid, p, ELL) for p in PRIMES]
        if a is not None and b is not None:
            spreads.append(min(distances(minors(a,b))))
    assert len(spreads) == 227 and min(spreads) == 178 and max(spreads) == 229
    print("archive", len(boards), "eligible", len(spreads),
          "excluded at 112", sum(s > 112 for s in spreads),
          "range of minimum max minors", min(spreads), max(spreads))
    return spreads


if __name__ == "__main__":
    check_grid()
    archive_counts()

