"""Generate fresh integral crosses and certify the rounded error constants."""
from collections import defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import gcd
from random import Random


def certify_constants():
    # log(x) = 2 atanh(z), where z = (x - 1)/(x + 1).
    def log_interval(x):
        z = (x - 1) / (x + 1)
        n = 48
        low = 2 * sum(z**(2*k + 1) / (2*k + 1) for k in range(n))
        tail = 2 * z**(2*n + 1) / ((2*n + 1) * (1 - z*z))
        return low, low + tail

    for j in (0, 1):
        l2, l3, u, lc, lp_add = [
            log_interval(x)[j]
            for x in map(Q, ("2", "3", "3/2", "10/3", "11/10"))
        ]
        u /= 3
        lc /= 3
        lp = (l2 + lp_add / 2) / 3
        down = 2*l2/9 + l3/6 + 2*(lc + u)/3
        up = 2*l2/9 + l3/6 + 2*(lp + u)/3
        assert Q(".6947876243322") < down < Q(".6947876243323")
        assert Q(".5918608390291") < up < Q(".5918608390292")
        assert l3/4 + lp < Q(".5216")
        assert l2/3 + u < Q(".36621")
        assert lc / 4**104 < Q("1e-63")
        assert l3 + lp + 2*u + 25*l2/6 < Q("4.504")
        assert 2*l2/3 + u + 2*lp + 15*l2/6 < Q("2.825")
    assert Q(".522") + 2*Q("4.51") + 2*Q(".695") == Q("10.932")


def certify_shapes():
    cells = frozenset(range(9))
    transversals = [
        frozenset(3*i+j for i, j in enumerate(perm))
        for perm in permutations(range(3))
    ]
    axes = [frozenset(3*i+j for j in range(3)) for i in range(3)]
    axes += [frozenset(3*i+j for i in range(3)) for j in range(3)]
    corner = [
        frozenset({3*i+j} | {3*k+l for k in range(3) for l in range(3) if k != i and l != j})
        for i in range(3) for j in range(3)
    ]
    good = []
    for mask in range(512):
        sub = frozenset(c for c in cells if mask & (1 << c))
        if all(len(sub & trans) != 1 for trans in transversals):
            good.append(sub)
    support = {cells - sub for sub in good if sub}
    expected = {frozenset(), *transversals, *corner}
    for axis in axes:
        for size in (1, 2, 3):
            expected.update(map(frozenset, combinations(axis, size)))
    assert support == expected and len(good) == 50
    chains = {}
    for sub in sorted(filter(bool, good), key=len):
        chains[sub] = 1 + sum(n for low, n in chains.items() if low < sub)
    assert chains[cells] == 400


def discriminant(a, b, t, r, s):
    return (r*s-a*b+t*(b-a))**2 - 4*b*t*(a+r)*(a+s)


def cross(rows, root, scale=1, mode=0):
    a, b = rows[0]
    r = rows[1][0]**3 - a**3
    s = rows[2][0]**3 - a**3
    assert rows[1][1]**3 - b**3 == r
    assert rows[2][1]**3 - b**3 == s
    roots = [[x * scale for x in row] for row in rows]
    print(f"cross({roots},{root},{mode});")


def main():
    certify_constants()
    certify_shapes()
    rng = Random(5410289)
    volume = range(-70, 71)
    roots = {n**3: n for n in volume}
    gaps = defaultdict(list)
    for a, b in combinations(volume, 2):
        if a and b:
            gaps[b**3 - a**3].append([a, b])

    signed = [rows for rows in gaps.values() if len(rows) >= 3]
    positive = [[row for row in rows if row[0] > 0] for rows in signed]
    positive = [rows for rows in positive if len(rows) >= 3]
    assert positive
    for positive_only in (False, True):
        for trial in range(120):
            rows = rng.sample(rng.choice(positive if positive_only else signed), 3)
            a, b = [v**3 for v in rows[0]]
            r, s = [row[0]**3-a for row in rows[1:]]
            t = rng.randrange(1, 81) if positive_only else rng.choice([n for n in volume if n])
            if discriminant(a, b, t**3, r, s):
                cross(rows, t)
                if trial % 19 == 0:
                    cross(rows, t, mode=1)  # transpose and recompute the pair

    # Seven specified rational cubes, with D close to zero on either side.
    # Large denominators are used solely for the real-place test.
    for rows in (rng.sample(group, 3) for group in positive[:6]):
        a, b = [v**3 for v in rows[0]]
        r, s = [row[0]**3-a for row in rows[1:]]
        f = r*s-a*b
        gap = b-a
        j = b*(a+r)*(a+s) + a*(b+r)*(b+s)
        with localcontext() as ctx:
            ctx.prec = 70
            delta = Decimal(j*j-gap*gap*f*f).sqrt()
            for sign in (-1, 1):
                t = (j+sign*delta) / (gap*gap)
                if t + min(0, r, s) <= 0:
                    continue
                q = 10**12
                n = int(q * t**(Decimal(1)/3))
                assert max(1, n) == n
                for shift in (0, 1):
                    cross(rows, n+shift, scale=q, mode=2)

    # Integral rational pairs on y^2 = x^3 + 16D. These target branches of the
    # intrinsic lemma, independently of any grid search.
    for p, phase_roots in [(5, [1]), (7, [1, 2]), (13, [1, 3])]:
        for phase in phase_roots:
            for n in range(1, p + 1):
                u, v = phase + n*p, 1
                assert (u**3 - v**3) % p == 0
                print(f"intrinsic({u},{v},{p});")
                if gcd((u**3 - v**3)//p, p) == 1:
                    print(f"intrinsic({p*u},{p*v},{p**3});")
        print(f"intrinsic({p},1,1);")
        k = next(k for k in range(1, p) if (3*k - 2) % p == 0)
        print(f"intrinsic({p*p},{1+k*p**3},1);")

    # Real mixed-depth branch and the exact tangent, respectively.
    print("intrinsic(100,1,1000,2);")
    print("intrinsic(1024,1024,65535,2);")

    # Discover an eight-cube grid from the gap table. Signed representations
    # often give a fresh column with a single remaining cube root to adjoin.
    candidates = []
    for group in signed:
        for rows in combinations(group, 3):
            a, b = rows[0]
            r = rows[1][0]**3-a**3
            s = rows[2][0]**3-a**3
            for t, z in gaps[abs(r)]:
                if r < 0:
                    t, z = z, t
                rad = t**3+s
                entries = [x**3 for row in rows for x in row] + [t**3, z**3, rad]
                if len(set(entries)) < 9 or not all(entries) or rad in roots:
                    continue
                d = discriminant(a**3, b**3, t**3, r, s)
                if d:
                    candidates.append((max(map(abs, entries)), rows, t, z, rad))
    _, rows, t, z, rad = min(candidates)
    print(f"fullgrid({[rows[0]+[t], rows[1]+[z], rows[2]+[0]]},{rad});")


if __name__ == "__main__":
    main()
