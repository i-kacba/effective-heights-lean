"""Independent referee check of the anomalous indices in stage0/gap-index/REPORT.md.

Method (different from the report's wedge script):
  * find a point of the full joint Kummer cover over a finite field F_p, p = 1 mod 3,
    i.e. labels with P0 = 1, Q0 = 0 such that all fourteen non-pivot differences are
    cubes and D is a sixth power; pick explicit roots;
  * build every mark as an explicit point (Fermat cubic or Y^2 = X^3 + 16), check that it
    lies on its curve, and differentiate the actual coordinates with dual numbers;
  * read off each Kummer character by applying deck transformations to the chosen roots;
  * test (a) every coordinate projection, through all flats of rank <= 3 of the row matroid,
    (b) random dense and sparse Eisenstein quotient matrices of every rank,
    (c) the frozen-label curves (lower bound),
    (d) the combinatorial certificate by a downward-closure (apriori) enumeration of
        quartet-free sets, a different algorithm from the report's recursion.
A rank over F_p at an F_p-point is a lower bound for the generic rank in characteristic 0
(the point lifts by Hensel, the cover being etale there), so every passed rank test is a proof
for that quotient; the random tests are evidence for the remaining quotients only.

Run: sage -python check_jacobian.py   (any Python with passagemath)
"""

from collections import Counter, defaultdict
from itertools import combinations
import random
import sys

from sage.all__sagemath_singular import GF, PolynomialRing, matrix

random.seed(20261203)
p = 1000003
assert p % 3 == 1
F = GF(p)
w3 = F(1).nth_root(3, all=True)
w3 = [z for z in w3 if z != 1][0]          # image of omega under one embedding Z[omega] -> F_p
z6 = [z for z in F(1).nth_root(6, all=True) if z**3 == -1 and z**2 != 1][0]
assert z6**2 == w3 or z6**2 == w3**2

LABELS = range(6)                           # P0 P1 P2 Q0 Q1 Q2
EDGES = list(combinations(LABELS, 2))
PIVOT = (0, 3)
CELLS = [(i, j) for i in range(3) for j in range(3, 6)]
FREE = (1, 2, 4, 5)                         # chart coordinates P1 P2 Q1 Q2

R6 = PolynomialRing(F, 'x0,x1,x2,x3,x4,x5')
X = R6.gens()
Spoly = X[0] + X[1] + X[2] - X[3] - X[4] - X[5]
E2poly = (X[0] * X[1] + X[0] * X[2] + X[1] * X[2]) - (X[3] * X[4] + X[3] * X[5] + X[4] * X[5])
E3poly = X[0] * X[1] * X[2] - X[3] * X[4] * X[5]
Dpoly = E2poly**2 - 4 * Spoly * E3poly


def is_cube(x):
    return x != 0 and x**((p - 1) // 3) == 1


def find_point():
    while True:
        lab = [F(1), None, None, F(0), None, None]
        for _ in range(10**6):
            q1 = F.random_element()
            if is_cube(-q1) and is_cube(1 - q1):
                break
        for _ in range(10**6):
            q2 = F.random_element()
            if all(map(is_cube, (-q2, 1 - q2, q1 - q2))):
                break
        for _ in range(10**6):
            p1 = F.random_element()
            if all(map(is_cube, (p1, 1 - p1, p1 - q1, p1 - q2))):
                break
        for _ in range(10**6):
            p2 = F.random_element()
            if all(map(is_cube, (p2, 1 - p2, p1 - p2, p2 - q1, p2 - q2))):
                break
        lab = [F(1), p1, p2, F(0), q1, q2]
        d = Dpoly(*lab)
        if d != 0 and d**((p - 1) // 6) == 1:
            return lab


class Dual:
    """value + first-order part in the four chart directions."""
    __slots__ = ('v', 'g')

    def __init__(self, v, g):
        self.v, self.g = v, g

    def __add__(self, o):
        return Dual(self.v + o.v, [a + b for a, b in zip(self.g, o.g)])

    def __sub__(self, o):
        return Dual(self.v - o.v, [a - b for a, b in zip(self.g, o.g)])

    def __mul__(self, o):
        if not isinstance(o, Dual):
            return Dual(self.v * o, [a * o for a in self.g])
        return Dual(self.v * o.v, [self.v * b + o.v * a for a, b in zip(self.g, o.g)])

    def inv(self):
        iv = 1 / self.v
        return Dual(iv, [-a * iv * iv for a in self.g])

    def __truediv__(self, o):
        return self * o.inv()


def build(lab, roots, t, tangent=None):
    """All marks at the cover point (lab, roots, t). Returns dict name -> (row of 4, kind)."""
    def lin(k):
        g = [F(0)] * 4
        if k in FREE:
            g[FREE.index(k)] = F(1)
        return Dual(lab[k], g)
    L = [lin(k) for k in LABELS]
    T = {e: L[e[0]] - L[e[1]] for e in EDGES}
    # radicals r_e with r_e^3 = T_e / T_pivot; T_pivot = 1 identically in the chart
    r = {}
    for e in EDGES:
        rv = roots[e]
        assert rv**3 == T[e].v
        r[e] = Dual(rv, [rv * a / (3 * T[e].v) for a in T[e].g])
    grad = [R6(Dpoly).derivative(X[k])(*lab) for k in FREE]
    Dd = Dual(Dpoly(*lab), grad)
    assert t**6 == Dd.v
    td = Dual(t, [t * a / (6 * Dd.v) for a in Dd.g])
    S = L[0] + L[1] + L[2] - L[3] - L[4] - L[5]
    M = {(i, j): T[i, j] for i, j in CELLS}
    out = {}

    def fermat(name, x, y):
        assert x.v**3 + y.v**3 == 1, name
        out[name] = [a / (y.v * y.v) for a in x.g]          # dx / y^2

    def weier(name, Xc, Yc):
        assert Yc.v**2 == Xc.v**3 + 16, name
        out[name] = [a / (2 * Yc.v) for a in Xc.g]          # dX / (2Y)

    for a, b, c in combinations(LABELS, 3):
        fermat(('T', (a, b, c)), r[a, b] / r[a, c], r[b, c] / r[a, c])
    for a, b, c, d in combinations(LABELS, 4):
        den = r[a, c] * r[b, d]
        fermat(('C', (a, b, c, d)), (r[a, b] * r[c, d]) / den, (r[a, d] * r[b, c]) / den)
    for i, j in CELLS:
        row = [(i, k) for k in range(3, 6) if k != j]
        col = [(k, j) for k in range(3) if k != i]
        bb = M[row[0]] * M[row[1]]
        ee = M[col[0]] * M[col[1]]
        Lij = bb + ee - S * M[i, j]
        u = r[row[0]] * r[row[1]] * r[col[0]] * r[col[1]]
        weier(('H', (i, j)), u * 4 / (td * td), Lij * 4 / (td * td * td))
    for a, b in EDGES:
        if (a < 3) != (b < 3):
            continue
        inc = [e for e in CELLS if a in e or b in e]
        assert len(inc) == 6
        ha = prod_d([M[e] for e in inc if a in e])
        hb = prod_d([M[e] for e in inc if b in e])
        G = T[a, b]
        Lm = ha + hb - S * G * G
        u = prod_d([r[e] for e in inc])
        s = td * r[a, b]
        weier(('M', (a, b)), u * 4 / (s * s), Lm * 4 / (s * s * s))
    return out


def prod_d(xs):
    out = xs[0]
    for x in xs[1:]:
        out = out * x
    return out


def systems(names):
    def cross(n):
        return (n[0] == 'T' and len({k < 3 for k in n[1]}) == 2)

    def supported(allowed_gaps):
        def ok(n):
            if n[0] not in 'TC':
                return False
            return all((e[0] < 3) != (e[1] < 3) or e in allowed_gaps for e in combinations(n[1], 2))
        return [n for n in names if ok(n)]
    gaps18 = [n for n in names if cross(n)]
    tri20 = [n for n in names if n[0] == 'T']
    pen35 = [n for n in names if n[0] in 'TC']
    her9 = [n for n in names if n[0] == 'H']
    mix6 = [n for n in names if n[0] == 'M']
    return {
        'two_gaps6': (supported({(0, 1), (1, 2)}), 5),
        'axis13': (supported({(0, 1), (1, 2), (0, 2)}), 10),
        'gaps18': (gaps18, 10),
        'triangles20': (tri20, 11),
        'joint27': (gaps18 + her9, 10),
        'joint33': (gaps18 + her9 + mix6, 10),
        'pencils35': (pen35, 16),
        'joint44': (pen35 + her9, 16),
        'joint50': (pen35 + her9 + mix6, 16),
        'heron9': (her9, 6),
    }


def need(q, s0):
    """least admissible generic rank of the image in a quotient of dimension q."""
    return 4 - max(0, s0 - q)


def main():
    lab = find_point()
    roots = {e: (lab[e[0]] - lab[e[1]]).nth_root(3) for e in EDGES}
    roots[PIVOT] = F(1)
    t = Dpoly(*lab).nth_root(6)
    print('p =', p, ' labels (P0,P1,P2,Q0,Q1,Q2) =', [int(x) for x in lab])
    base = build(lab, roots, t)
    names = list(base)
    print('marks built and checked on their curves:', len(names))

    # Kummer characters by deck transformations
    chars = {}
    for n in names:
        chars[n] = []
    for e in EDGES:
        if e == PIVOT:
            continue
        r2 = dict(roots)
        r2[e] = roots[e] * w3
        moved = build(lab, r2, t)
        for n in names:
            lam = moved[n][next(i for i in range(4) if base[n][i] != 0)] / base[n][next(i for i in range(4) if base[n][i] != 0)]
            assert [lam * a for a in base[n]] == moved[n]
            chars[n].append({F(1): 0, w3: 1, w3**2: 2}[lam])
    moved = build(lab, roots, t * z6)
    for n in names:
        i0 = next(i for i in range(4) if base[n][i] != 0)
        lam = moved[n][i0] / base[n][i0]
        assert [lam * a for a in base[n]] == moved[n]
        chars[n].append(next(k for k in range(6) if z6**k == lam))
    assert all(any(v) for v in base.values())
    nonpivot = [e for e in EDGES if e != PIVOT]
    # compare with the report's supports: exponent 1 on the support edges, sextic exponent 0 or 1
    for n in names:
        if n[0] in 'TC':
            supp, sext = set(combinations(n[1], 2)), 0
        elif n[0] == 'H':
            i, j = n[1]
            supp = {e for e in CELLS if (i in e) != (j in e)}
            sext = 1
        else:
            a, b = n[1]
            supp = {e for e in CELLS if a in e or b in e} | {(a, b)}
            sext = 1
        expect = [1 if e in supp else 0 for e in nonpivot] + [sext]
        got = chars[n]
        # the convention (exponent 1 versus 2) is a global sign; record it
        assert got == expect or got == [(-x) % 3 for x in expect[:-1]] + [(-expect[-1]) % 6], (n, got, expect)
    sign = 'same' if chars[names[0]][:14] == [1 if e in set(combinations(names[0][1], 2)) else 0 for e in nonpivot] else 'inverse'
    print('Kummer characters agree with the report (global convention: %s); all distinct:' % sign,
          len({tuple(v) for v in chars.values()}) == len(names))

    report = {}
    for sname, (marks, s0) in systems(names).items():
        n = len(marks)
        Om = matrix(F, [base[m] for m in marks])
        res = {'n': n, 's0': s0}
        assert Om.rank() == 4
        # (a) coordinate projections through flats of rank <= 3
        worst = {}
        for rk in (1, 2, 3):
            seen = set()
            for trip in combinations(range(n), rk):
                sub = Om.matrix_from_rows(list(trip))
                if sub.rank() < rk:
                    continue
                # flat = rows lying in the row space of sub
                rs = sub.row_space()
                flat = tuple(i for i in range(n) if Om.row(i) in rs)
                seen.add(flat)
            worst[rk] = max(len(f) for f in seen)
            # coordinate projection to a flat of rank rk and size q has fibre 4-rk
            assert all(rk >= need(len(f), s0) for f in seen), (sname, rk)
        res['largest flats (rank1,2,3)'] = (worst[1], worst[2], worst[3])
        # (b) random Eisenstein quotients
        for q in range(1, n + 1):
            for trial in range(12):
                sparse = trial % 2 == 1
                rows = []
                for _ in range(q):
                    row = []
                    for _ in range(n):
                        if sparse and random.random() > 3.0 / n:
                            row.append(F(0))
                        else:
                            a_, b_ = random.randint(-3, 3), random.randint(-3, 3)
                            row.append(F(a_) + F(b_) * w3)
                    rows.append(row)
                Mq = matrix(F, rows)
                qq = Mq.rank()
                rk = (Mq * Om).rank()
                assert rk >= need(qq, s0), (sname, q, qq, rk)
        res['random quotients passed'] = True
        # (c) frozen-label curves: tangent vectors and fixed coordinates
        tangents = {}
        for k in LABELS:
            v = [F(0)] * 4
            if k in FREE:
                v[FREE.index(k)] = F(1)
            elif k == 0:      # move P0, renormalise by scaling
                v = [-lab[j] for j in FREE]
            else:             # move Q0, renormalise by T -> (T - e)/(1 - e)
                v = [lab[j] - 1 for j in FREE]
            tangents['label %d' % k] = (v, lambda m, k=k: m[0] in 'TC' and k not in m[1])
        tangents['infinity'] = ([lab[j] * (1 - lab[j]) for j in FREE], lambda m: m[0] == 'C')
        frozen = {}
        for key, (v, fixed) in tangents.items():
            fx = [m for m in marks if fixed(m)]
            for m in fx:
                assert sum(a * b for a, b in zip(base[m], v)) == 0, (sname, key, m)
            moving = [m for m in marks if not fixed(m)]
            assert any(sum(a * b for a, b in zip(base[m], v)) != 0 for m in moving)
            frozen[key] = len(fx)
        res['frozen coordinates'] = frozen
        lower = max(frozen.values()) + 1
        res['lower bound from frozen curves'] = lower
        # (d) downward-closure enumeration of quartet-free sets
        quartets = list(combinations(range(n), 4))
        tot = []
        for J in quartets:
            v = [0] * 15
            for i in J:
                c = chars[marks[i]]
                for k in range(14):
                    v[k] = (v[k] + c[k]) % 3
                v[14] = (v[14] + c[14]) % 6
            tot.append(tuple(v))
        cnt = Counter(tot)
        good = {J for J, c in zip(quartets, tot)
                if cnt[c] == 1 and Om.matrix_from_rows(list(J)).det() != 0}
        layer = [J for J in quartets if J not in good]
        layer_set = set(layer)
        size = 4
        sizes = {4: len(layer)}
        maximal = sorted(layer) if s0 - 1 == 4 else None
        while layer:
            groups = defaultdict(list)
            for S_ in layer:
                groups[S_[:-1]].append(S_[-1])
            nxt = []
            for pre, lasts in groups.items():
                lasts.sort()
                for x, y in combinations(lasts, 2):
                    cand = pre + (x, y)
                    if all(cand[:i] + cand[i + 1:] in layer_set for i in range(len(cand) - 2)):
                        nxt.append(cand)
            size += 1
            layer, layer_set = nxt, set(nxt)
            sizes[size] = len(nxt)
            if size == s0 - 1:
                maximal = sorted(nxt)
        largest = max(k for k, v in sizes.items() if v)
        res['good quartets'] = len(good)
        res['largest quartet-free set'] = largest
        res['maximal sets are frozen sets'] = sorted(
            [tuple(sorted(marks[i] for i in S_)) for S_ in maximal]) == sorted(
            [tuple(sorted(m for m in marks if fixed(m))) for key, (v, fixed) in tangents.items()
             if frozen[key] == s0 - 1]) if largest == s0 - 1 else None
        res['layer sizes'] = [sizes[k] for k in sorted(sizes)]
        assert largest == s0 - 1, (sname, largest)
        assert lower == s0 or sname == 'heron9', (sname, lower)
        report[sname] = res
        print(sname, res, flush=True)
    print('all systems: sharp index confirmed by an independent method')


def symmetric_locus():
    """Transpose-symmetric grids Q_j = c - P_j: a surface in the base on which the nine
    Q-side gap marks are images of the nine P-side ones under automorphisms of the Fermat
    cubic.  It lies in a coset of codimension 9 of E^18, hence is anomalous at s = 10."""
    while True:
        p1, p2 = F.random_element(), F.random_element()
        lab = [F(1), p1, p2, F(0), 1 - p1, 1 - p2]
        diffs = [lab[a] - lab[b] for a, b in EDGES if (a, b) != PIVOT]
        d = Dpoly(*lab)
        if all(map(is_cube, diffs)) and d != 0 and d**((p - 1) // 6) == 1:
            break
    roots = {e: (lab[e[0]] - lab[e[1]]).nth_root(3) for e in EDGES}
    roots[PIVOT] = F(1)
    base = build(lab, roots, Dpoly(*lab).nth_root(6))
    tang = [[F(1), F(0), F(-1), F(0)], [F(0), F(1), F(0), F(-1)]]  # dQ_j = -dP_j
    ratios = []
    for i in range(3):
        for j, j2 in combinations(range(3), 2):
            pside = ('T', (j, j2, 3 + i))
            qside = ('T', (i, 3 + j, 3 + j2))
            a = [sum(x * y for x, y in zip(base[pside], v)) for v in tang]
            b = [sum(x * y for x, y in zip(base[qside], v)) for v in tang]
            k = 0 if a[0] != 0 else 1
            lam = b[k] / a[k]
            assert b == [lam * x for x in a] and lam**6 == 1
            ratios.append(lam)
    gap_marks = [n for n in base if n[0] == 'T' and len({k < 3 for k in n[1]}) == 2]
    restricted = matrix(F, [[sum(x * y for x, y in zip(base[n], v)) for v in tang] for n in gap_marks])
    print('symmetric locus: the 9 Q-side differentials are unit multiples (6th roots of unity) '
          'of the paired P-side ones on its tangent plane:', len(ratios) == 9,
          '; image dimension of the surface in E^18:', restricted.rank())


if __name__ == '__main__':
    if 'symmetric' in sys.argv[1:]:
        symmetric_locus()
    else:
        main()
        symmetric_locus()
