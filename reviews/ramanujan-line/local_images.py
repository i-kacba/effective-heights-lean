#!/usr/bin/env python3
"""Referee: the 3-isogeny Selmer bound of PART5 section 2, recomputed without
Tate's algorithm, Tamagawa numbers or minimal models.

E : y^2 = x^3 + (A x + B)^2 over K = Q(g), g^3 = 37;  psi : E' -> E the dual of
the isogeny with kernel <T>, T = (0,B);  psi-descent map  P -> f(P) = y - A x - B
in K^*/K^{*3}.  For a class c the 3-covering is the plane cubic

      C_c :  s^3 - c^2 t^3 - 2 A c t s z - 2 B c z^3 = 0
      (f = c t^3, f' = y + A x + B = s^3/c, x = s t, f' - f = 2(A x + B)),

and c lies in the local image at v  iff  C_c(K_v) is non-empty.  This script
decides that for every class at every bad place of K by exhaustive search:
Hensel's lemma for 'soluble', exhaustion of all residue discs for 'insoluble'.
(At the place above 13, residue field F_2197, the count of points of the reduced
cubic is done with numpy; at the place above 7 the image is the whole group and
is exhibited by explicit local points.)

Then: local dimensions -> Cassels' product formula;  constraint matrix on the
five S-units -> upper bound for dim Sel_psi.

Input: selmer_data.out (certified class group and S-units from PARI/GP).
Run:   python3 local_images.py
"""
from fractions import Fraction
from itertools import product
import re
import sys

A, B = 111, 9812992
OK = True


def check(name, cond, extra=""):
    global OK
    OK = OK and bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" : " + str(extra) if extra != "" else ""))


def vp(a, p, cap):
    if a == 0:
        return cap
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


class LF:
    """Z_p[T]/(m(T)) to p-adic precision PR; either unramified (pi = p) or
    Eisenstein (pi = T).  Elements: tuples of n integers mod p^PR."""

    def __init__(self, name, p, m, ram, PR=40):
        self.name, self.p, self.m, self.n, self.ram = name, p, list(m), len(m), ram
        self.e = self.n if ram else 1
        self.f = 1 if ram else self.n
        self.q = p ** self.f
        self.PR, self.M = PR, p ** PR
        self.zero = tuple([0] * self.n)
        self.one = self.el(1)
        self.T = tuple([0, 1] + [0] * (self.n - 2)) if self.n > 1 else self.el(-m[0])
        self.pi = self.T if ram else self.el(p)
        self._reps = None
        self._setup_classes()

    # ring operations ------------------------------------------------------
    def el(self, a):
        return tuple([a % self.M] + [0] * (self.n - 1))

    def add(self, x, y):
        return tuple((a + b) % self.M for a, b in zip(x, y))

    def sub(self, x, y):
        return tuple((a - b) % self.M for a, b in zip(x, y))

    def scal(self, k, x):
        return tuple(k * a % self.M for a in x)

    def mul(self, x, y):
        n = self.n
        if n == 1:
            return (x[0] * y[0] % self.M,)
        r = [0] * (2 * n - 1)
        for i, a in enumerate(x):
            if a:
                for j, b in enumerate(y):
                    r[i + j] += a * b
        for k in range(2 * n - 2, n - 1, -1):           # T^n = -sum m_i T^i
            ck = r[k]
            if ck:
                for i in range(n):
                    r[k - n + i] -= ck * self.m[i]
        return tuple(c % self.M for c in r[:n])

    def powr(self, x, k):
        r = self.one
        while k:
            if k & 1:
                r = self.mul(r, x)
            x = self.mul(x, x)
            k >>= 1
        return r

    def val(self, x):
        cap = self.PR
        if self.ram:
            return min(self.e * vp(a, self.p, cap) + i for i, a in enumerate(x))
        return min(vp(a, self.p, cap) for a in x)

    def divpi(self, x, k):
        for _ in range(k):
            if not self.ram:
                assert all(a % self.p == 0 for a in x)
                x = tuple(a // self.p for a in x)
            else:                                        # 1/T = -(T^(n-1)+m_{n-1}T^(n-2)+...+m_1)/m_0
                n, m = self.n, self.m
                a0 = x[0]
                assert a0 % self.p == 0 and m[0] % self.p == 0
                k0 = (a0 // self.p) * pow(m[0] // self.p, -1, self.M) % self.M
                hi = m[1:] + [1]                         # coefficients of T^0..T^(n-1) of the bracket
                x = tuple(((x[i + 1] if i + 1 < n else 0) - k0 * hi[i]) % self.M for i in range(n))
        return x

    def res(self, x):
        return x[0] % self.p if self.ram else tuple(a % self.p for a in x)

    def reps(self):
        if self._reps is None:
            if self.ram:
                self._reps = [self.el(a) for a in range(self.p)]
            else:
                self._reps = [tuple(t) for t in product(range(self.p), repeat=self.n)]
        return self._reps

    def inv(self, x):
        assert self.val(x) == 0
        y = self.powr(x, self.q - 2)                     # inverse modulo pi
        two = self.el(2)
        for _ in range(self.PR.bit_length() + 2):
            y = self.mul(y, self.sub(two, self.mul(x, y)))
        assert self.mul(x, y) == self.one
        return y

    def sqrt(self, x):
        """A square root of x if it exists (p odd), else None."""
        assert self.p != 2
        v = self.val(x)
        if v % 2:
            return None
        u = self.divpi(x, v)
        s = next((r for r in self.reps() if self.res(self.mul(r, r)) == self.res(u)), None)
        if s is None:
            return None
        half = self.el(pow(2, -1, self.M))
        for _ in range(self.PR.bit_length() + 2):
            s = self.mul(half, self.add(s, self.mul(u, self.inv(s))))
        assert self.val(self.sub(self.mul(s, s), u)) >= self.PR - 2
        return self.mul(s, self.powr(self.pi, v // 2))

    # classes modulo cubes -------------------------------------------------
    def _setup_classes(self):
        p, q = self.p, self.q
        self.kind = None
        if p != 3:
            if (q - 1) % 3 == 0:
                self.expo = (q - 1) // 3
                for r in self.reps():
                    if self.val(r) == 0:
                        chi = self.res(self.powr(r, self.expo))
                        if chi != self.res(self.one):
                            self.omega = chi
                            self.omega2 = self.res(self.powr(r, 2 * self.expo))
                            break
                self.kind, self.dim = "tame1", 2
            else:
                self.kind, self.dim = "tame0", 1
        elif self.n == 1:
            self.kind, self.dim = "Q3", 2
        else:
            assert self.m == [3, 0] and self.ram        # Z_3[sqrt(-3)]
            self.kind, self.dim = "F", 4
            e1, e2, e3 = self.add(self.one, self.T), self.add(self.one, self.mul(self.T, self.T)), \
                self.add(self.one, self.powr(self.T, 3))
            key = lambda z: (z[0] % 9, z[1] % 9)         # modulo pi^4 = 9
            self.table = {}
            for a, b, c in product(range(3), repeat=3):
                z = self.mul(self.mul(self.powr(e1, a), self.powr(e2, b)), self.powr(e3, c))
                self.table[key(z)] = (a, b, c)
            assert len(self.table) == 27
            assert all(key(self.powr(t, 3)) == (1, 0) for t in (e1, e2, e3))
            self.key = key
        # representatives of the unit classes
        self.unitrep = {}
        want = 3 ** (self.dim - 1)
        cands = [self.one] + [r for r in self.reps() if self.val(r) == 0]
        if self.kind == "Q3":
            cands = [self.el(k) for k in (1, 2, 4)]
        if self.kind == "F":
            cands = [self.add(self.el(a), self.scal(b, self.T)) for a in (1, 2, 4, 5, 7, 8) for b in range(9)]
        for u in cands:
            self.unitrep.setdefault(self.cls(u)[1:], u)
            if len(self.unitrep) == want:
                break
        assert len(self.unitrep) == want, (self.name, len(self.unitrep))

    def cls(self, x):
        """Class of x in K_v^*/K_v^{*3} as a vector over F_3 (first entry: valuation)."""
        v = self.val(x)
        assert v < self.PR // 2
        u = self.divpi(x, v)
        if self.kind == "tame0":
            return (v % 3,)
        if self.kind == "tame1":
            chi = self.res(self.powr(u, self.expo))
            return (v % 3, {self.res(self.one): 0, self.omega: 1, self.omega2: 2}[chi])
        if self.kind == "Q3":
            return (v % 3, {1: 0, 4: 1, 7: 2}[u[0] * u[0] % 9])
        return (v % 3,) + self.table[self.key(self.mul(u, u))]

    def rep(self, vec):
        return self.mul(self.powr(self.pi, vec[0]), self.unitrep[tuple(vec[1:])])

    def classes(self):
        return list(product(range(3), repeat=self.dim))


# ----------------------------------------------------------------------------
BINOM = {(i, k): __import__("math").comb(i, k) for i in range(4) for k in range(4)}


def poly_shift(L, g, var, r):
    """g(a,b) -> g with the variable number var replaced by (r + pi*var)."""
    out = {}
    rp = [L.one, r, L.mul(r, r), L.mul(L.mul(r, r), r)]
    pp = [L.one, L.pi, L.mul(L.pi, L.pi), L.powr(L.pi, 3)]
    for (i, j), cf in g.items():
        d = i if var == 0 else j
        for k in range(d + 1):                           # binom(d,k) r^(d-k) pi^k var^k
            term = L.scal(BINOM[(d, k)], L.mul(cf, L.mul(rp[d - k], pp[k])))
            key = (k, j) if var == 0 else (i, k)
            out[key] = L.add(out.get(key, L.zero), term)
    return out


def poly_eval(L, g, a, b):
    ap = [L.one, a, L.mul(a, a), L.mul(L.mul(a, a), a)]
    bp = [L.one, b, L.mul(b, b), L.mul(L.mul(b, b), b)]
    val, da, db = L.zero, L.zero, L.zero
    for (i, j), cf in g.items():
        val = L.add(val, L.mul(cf, L.mul(ap[i], bp[j])))
        if i:
            da = L.add(da, L.scal(i, L.mul(cf, L.mul(ap[i - 1], bp[j]))))
        if j:
            db = L.add(db, L.scal(j, L.mul(cf, L.mul(ap[i], bp[j - 1]))))
    return val, da, db


def poly_soluble(L, g, depth, counter):
    """Has g(a,b) = 0 a solution with a, b in the ring of integers of L?  (rigorous)

    Divide g by its content and look at the reduction modulo pi.  A zero of the
    reduction at which a partial derivative is a unit lifts (Hensel).  At a
    singular zero recentre and recurse.  If the reduction involves only one of
    the variables, only that variable is refined, so non-reduced reductions
    such as a^3 = 0 do not multiply the number of discs.
    """
    counter[0] += 1
    if depth > 60:
        raise RuntimeError("depth exceeded (singular curve?)")
    cont = min(L.val(cf) for cf in g.values())
    if cont >= L.PR // 2:
        raise RuntimeError("polynomial vanishes to working precision")
    g = {k: L.divpi(cf, cont) for k, cf in g.items()}
    live = [k for k, cf in g.items() if L.val(cf) == 0]
    uses_a, uses_b = any(i for i, j in live), any(j for i, j in live)
    reps = L.reps()
    if not uses_a and not uses_b:
        return False                                     # reduction is a non-zero constant
    if uses_a != uses_b:
        var = 0 if uses_a else 1
        for r in reps:
            val, da, db = poly_eval(L, g, r, L.zero) if var == 0 else poly_eval(L, g, L.zero, r)
            if L.val(val) > 0:
                if L.val(da if var == 0 else db) == 0:
                    return True
                if poly_soluble(L, poly_shift(L, g, var, r), depth + 1, counter):
                    return True
        return False
    for ra in reps:
        for rb in reps:
            val, da, db = poly_eval(L, g, ra, rb)
            if L.val(val) > 0:
                if L.val(da) == 0 or L.val(db) == 0:
                    return True
                if poly_soluble(L, poly_shift(L, poly_shift(L, g, 0, ra), 1, rb), depth + 1, counter):
                    return True
    return False


def soluble(L, c, stats=None, skip_chart1=False):
    """Is C_c : s^3 - c^2 t^3 - 2 A c t s z - 2 B c z^3 = 0 soluble over L?  (rigorous)

    skip_chart1: the caller has already shown that there is no point with z a unit."""
    c2, k1, k2 = L.mul(c, c), L.scal(2 * A, c), L.scal(2 * B, c)
    neg = lambda x: L.scal(-1, x)
    pi2, pi3 = L.mul(L.pi, L.pi), L.powr(L.pi, 3)
    charts = [
        {(3, 0): L.one, (0, 3): neg(c2), (1, 1): neg(k1), (0, 0): neg(k2)},                      # (a, b, 1)
        {(3, 0): L.one, (0, 0): neg(c2), (1, 1): neg(L.mul(k1, L.pi)), (0, 3): neg(L.mul(k2, pi3))},   # (a, 1, pi b)
        {(0, 0): L.one, (3, 0): neg(L.mul(c2, pi3)), (1, 1): neg(L.mul(k1, pi2)), (0, 3): neg(L.mul(k2, pi3))},  # (1, pi a, pi b)
    ]
    counter = [0]
    ans = any(poly_soluble(L, g, 0, counter) for g in (charts[1:] if skip_chart1 else charts))
    if stats is not None:
        stats.append(counter[0])
    return ans


def span3(vectors, dim):
    """F_3-span as a set of tuples."""
    S = {tuple([0] * dim)}
    for v in vectors:
        if tuple(v) not in S:
            S = {tuple((s[i] + k * v[i]) % 3 for i in range(dim)) for s in S for k in range(3)}
    return S


def rank3(rows):
    rows = [list(r) for r in rows if any(x % 3 for x in r)]
    rk, col, ncol = 0, 0, len(rows[0]) if rows else 0
    while rk < len(rows) and col < ncol:
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] % 3), None)
        if piv is None:
            col += 1
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = pow(rows[rk][col], -1, 3)
        rows[rk] = [x * iv % 3 for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] % 3:
                k = rows[i][col]
                rows[i] = [(x - k * y) % 3 for x, y in zip(rows[i], rows[rk])]
        rk += 1
        col += 1
    return rk


def kernel3(rows, ncol):
    """Vectors x in F_3^ncol with rows.x = 0 (brute force, ncol small)."""
    return [x for x in product(range(3), repeat=ncol)
            if all(sum(a * b for a, b in zip(r, x)) % 3 == 0 for r in rows)]


def hensel_root_cubic37(p, PR, r0):
    """Root of T^3 - 37 in Z_p congruent to r0, by Newton (r0 good enough)."""
    M = p ** (PR + 6)
    r = r0
    for _ in range(PR.bit_length() + 6):
        h, d = r ** 3 - 37, 3 * r * r
        k = vp(d, p, 99)
        r = (r - (h // p ** k) * pow(d // p ** k, -1, M)) % M
    assert (r ** 3 - 37) % p ** PR == 0
    return r % p ** PR


def load_data(fn="selmer_data.out"):
    units, fpts = [], {}
    for line in open(fn):
        m = re.match(r"SUNIT \[(.*)\]", line)
        if m:
            units.append([Fraction(t.strip()) for t in m.group(1).split(",")])
        m = re.match(r"FPOINT (\w) \[(.*)\]", line)
        if m:
            fpts[m.group(1)] = [Fraction(t.strip()) for t in m.group(2).split(",")]
    return units, fpts


def main():
    units, fpts = load_data()
    check("S-unit generators read from the certified PARI data", len(units) == 5, units)
    PR = 40
    g2 = hensel_root_cubic37(2, PR, 1)
    g3 = hensel_root_cubic37(3, PR, 4)                   # 4^3 = 64 = 37 + 27
    g5 = hensel_root_cubic37(5, PR, 3)
    places = []                                           # (label [p,e,f], field, image of g)
    L = LF("Q_2", 2, [0], False, PR)
    places.append(([2, 1, 1], L, L.el(g2)))
    L = LF("Q_4", 2, [1, 1], False, PR)                  # zeta = T, T^2+T+1 = 0
    places.append(([2, 1, 2], L, L.scal(g2, L.T)))
    L = LF("Q_3(sqrt-3)", 3, [3, 0], True, PR)           # T^2 = -3, zeta = (-1+T)/2
    zeta = L.scal(pow(2, -1, L.M), L.add(L.el(-1), L.T))
    assert L.add(L.add(L.mul(zeta, zeta), zeta), L.one) == L.zero
    places.append(([3, 2, 1], L, L.scal(g3, zeta)))
    L = LF("Q_3", 3, [0], False, PR)
    places.append(([3, 1, 1], L, L.el(g3)))
    L = LF("Q_5", 5, [0], False, PR)
    places.append(([5, 1, 1], L, L.el(g5)))
    L = LF("Q_25", 5, [1, 1], False, PR)
    places.append(([5, 1, 2], L, L.scal(g5, L.T)))
    L = LF("Q_343", 7, [-37, 0, 0], False, 24)
    places.append(([7, 1, 3], L, L.T))
    L = LF("Q_2197", 13, [-37, 0, 0], False, 16)
    places.append(([13, 1, 3], L, L.T))
    L = LF("Q_37(g)", 37, [-37, 0, 0], True, 24)
    places.append(([37, 3, 1], L, L.T))
    for lab, L, gv in places:
        assert L.sub(L.powr(gv, 3), L.el(37)) == L.zero or L.val(L.sub(L.powr(gv, 3), L.el(37))) >= L.PR - 1

    def local_value(L, gv, coeffs):
        den = 1
        for cf in coeffs:
            den = den * cf.denominator // __import__("math").gcd(den, cf.denominator)
        num = L.zero
        gp = L.one
        for cf in coeffs:
            num = L.add(num, L.scal(int(cf * den), gp))
            gp = L.mul(gp, gv)
        return num, L.el(den)

    def cls_global(L, gv, coeffs):
        num, den = local_value(L, gv, coeffs)
        cn, cd = L.cls(num), L.cls(den)
        return tuple((a - b) % 3 for a, b in zip(cn, cd))

    print("== local images of the psi-descent map, by exhaustive local solubility ==")
    images, total_log = {}, 0
    for lab, L, gv in places:
        mu = 1 if (L.kind in ("tame1", "F")) else 0
        fullgroup = 3 ** L.dim
        if lab == [7, 1, 3]:
            # exhibit the full group by explicit local points: T (class of 1/(2B)) and x-samples
            got = [L.cls(L.el(2 * B))]
            for r in L.reps()[1:400]:
                rhs = L.add(L.powr(r, 3), L.powr(L.add(L.scal(A, r), L.el(B)), 2))
                y = L.sqrt(rhs)
                if y is not None:
                    fval = L.sub(L.sub(y, L.scal(A, r)), L.el(B))
                    if L.val(fval) < 6:
                        got.append(L.cls(fval))
            im = span3(got, L.dim)
            method = "explicit local points (lower bound = whole group)"
        elif lab == [13, 1, 3]:
            im = image_13(L)
            method = "all 9 classes decided: numpy count over F_2197^2 for the unit classes, generic search otherwise"
        else:
            st = []
            sol = [c for c in L.classes() if soluble(L, L.rep(c), stats=st)]
            im = set(sol)
            check(f"   {L.name}: soluble classes form a subgroup", span3(sol, L.dim) == im, len(im))
            method = "all %d classes decided, %d discs examined" % (3 ** L.dim, sum(st))
        sys.stdout.flush()
        images[tuple(lab)] = im
        d = {1: 0, 3: 1, 9: 2, 27: 3, 81: 4}[len(im)]
        total_log += d - mu
        print(f"place {lab} {L.name}: dim K_v^*/cubes = {L.dim}, mu_3 in K_v: {mu}, "
              f"dim image = {d}, log_3 c_v(psi) = {d - mu}   [{method}]")
        if 0 < d < L.dim:
            gens = sorted(c for c in im if any(c))
            print("      image =", gens)
    author = {(2, 1, 1): (1, 1), (2, 1, 2): (1, 2), (3, 2, 1): (0, 1), (3, 1, 1): (0, 0), (5, 1, 1): (0, 0),
              (5, 1, 2): (-1, 0), (7, 1, 3): (1, 2), (13, 1, 3): (-1, 0), (37, 3, 1): (0, 1)}
    mine = {}
    for lab, L, gv in places:
        mu = 1 if (L.kind in ("tame1", "F")) else 0
        d = {1: 0, 3: 1, 9: 2, 27: 3, 81: 4}[len(images[tuple(lab)])]
        mine[tuple(lab)] = (d - mu, d)
    check("local data (log_3 c_v, dim image) agree with the author's certificate at all nine places",
          mine == author, mine)
    check("sum of log_3 c_v(psi) over finite places = 1, so with the complex place (-1) and the real place (0) the total is 0",
          total_log == 1, total_log)

    print("== global points must map into every local image ==")
    for nm in ("P", "R", "T"):
        ok = all(cls_global(L, gv, fpts[nm]) in images[tuple(lab)] for lab, L, gv in places)
        check(f"f({nm}) lies in the local image at all nine places", ok,
              [cls_global(L, gv, fpts[nm]) for lab, L, gv in places])

    print("== the author's local generator at the ramified place above 3 ==")
    lab, L, gv = places[2]
    assert lab == [3, 2, 1]
    Yl, _ = local_value(L, gv, [Fraction(-6), Fraction(-3), Fraction(0)])       # Y = -6 - 3g
    f2 = 2 ** 3 + (2 * A + B) ** 2
    J = L.sub(Yl, L.el(2 * A + B))
    check("v(Y) = 3, v(Y^2 - f(2)) = 9, v(J) = 0", [L.val(Yl), L.val(L.sub(L.mul(Yl, Yl), L.el(f2))), L.val(J)] == [3, 9, 0])
    check("the class of J is non-trivial and lies in (hence spans) the image found by exhaustive search",
          any(L.cls(J)) and L.cls(J) in images[(3, 2, 1)], L.cls(J))
    ytrue = L.sqrt(L.el(f2))
    cl = {L.cls(L.sub(s, L.el(2 * A + B))) for s in (ytrue, L.scal(-1, ytrue))}
    check("the two genuine local points with x = 2 have f-classes J^(+-1)",
          cl == {L.cls(J), tuple((-t) % 3 for t in L.cls(J))}, sorted(cl))

    print("== Selmer bound ==")

    def constraint_rows(use):
        rows = []
        for lab, L, gv in places:
            if tuple(lab) not in use:
                continue
            im = images[tuple(lab)]
            # functionals on F_3^dim vanishing on the image
            ann = [w for w in product(range(3), repeat=L.dim)
                   if all(sum(a * b for a, b in zip(w, c)) % 3 == 0 for c in im)]
            sig = [cls_global(L, gv, u) for u in units]  # 5 columns
            for w in ann:
                rows.append([sum(a * b for a, b in zip(w, s)) % 3 for s in sig])
        return rows
    authors_places = {(3, 1, 1), (5, 1, 1), (5, 1, 2), (13, 1, 3), (3, 2, 1)}
    r1 = rank3(constraint_rows(authors_places))
    r2 = rank3(constraint_rows({tuple(l) for l, _, _ in places}))
    check("constraints at the five places used by the author have rank 4 on the 5 S-units: dim Sel_psi <= 1", r1 == 4, r1)
    check("constraints at all nine bad places: same rank 4", r2 == 4, r2)
    ker = kernel3(constraint_rows({tuple(l) for l, _, _ in places}), 5)
    print("     Selmer candidates (exponents on the S-units, mod 3):", [k for k in ker if any(k)])
    # f(T) = -1/(2B) = unit * 2^-11 7^-1 g^-6 : exponents (0,-11,-1,-6,0) -> (0,1,2,0,0) mod 3
    names = [tuple(u) for u in units]
    idx = {names.index((2, 0, 0)): -11, names.index((7, 0, 0)): -1, names.index((0, 1, 0)): -6}
    vT = tuple(idx.get(i, 0) % 3 for i in range(5))
    check("the class of f(T) = -1/(2B) is in the kernel (it must be: T is a global point)", vT in ker, vT)
    # auxiliary split primes: express f(P), f(R) through the S-units modulo cubes
    aux = []
    for l in range(7, 4000):
        if l % 3 != 1 or any(l % d == 0 for d in range(2, int(l ** 0.5) + 1)) or l in (7, 13, 37):
            continue
        for r in range(l):
            if (r ** 3 - 37) % l == 0:
                aux.append((l, r))
        if len(aux) > 90:
            break

    def chi(l, r, coeffs):
        den = 1
        for cf in coeffs:
            den = den * cf.denominator // __import__("math").gcd(den, cf.denominator)
        val = sum(int(cf * den) * pow(r, k, l) for k, cf in enumerate(coeffs)) % l
        if val == 0 or den % l == 0:
            return None
        t = pow(val * pow(den, -1, l) % l, (l - 1) // 3, l)
        w = pow(next(x for x in range(2, l) if pow(x, (l - 1) // 3, l) != 1), (l - 1) // 3, l)
        return {1: 0, w: 1, w * w % l: 2}[t]
    for nm in ("P", "R"):
        sols = None
        rows = []
        for (l, r) in aux:
            cu = [chi(l, r, u) for u in units]
            cf = chi(l, r, fpts[nm])
            if None in cu or cf is None:
                continue
            rows.append((cu, cf))
        sols = [x for x in product(range(3), repeat=5)
                if all(sum(a * b for a, b in zip(cu, x)) % 3 == cf for cu, cf in rows)]
        check(f"f({nm}) is, modulo cubes, a unique product of the S-units (cube characters at {len(rows)} split primes) "
              f"and that product lies in the Selmer kernel", len(sols) == 1 and sols[0] in ker, sols)
    check("the S-units are independent modulo cubes (characters at split primes have rank 5)",
          rank3([[chi(l, r, u) for u in units] for (l, r) in aux
                 if None not in [chi(l, r, u) for u in units]]) == 5)
    print("     => s_psi <= 1;  Cassels: s_psi - s_phi = log_3(#E'[psi](K)/#E[phi](K)) + total = -1 + 0;"
          "  rank E(K) <= s_psi + s_phi - 1 <= 2")
    print("ALL PASS" if OK else "SOME CHECK FAILED")
    sys.exit(0 if OK else 1)


def image_13(L):
    """Image at the place above 13 (K_v = Q_13[T]/(T^3-37), residue field F_2197).

    All nine classes are decided.  For the six classes of non-zero valuation the
    generic search is cheap (the reductions involve one variable only).  For
    each of the two non-cube unit classes c the points with z a unit are
    excluded by counting, with numpy, the zeros of the reduction of C_c(a,b,1)
    over F_2197^2 (none); the points with z in the maximal ideal are then
    handled by the generic search.
    """
    import numpy as np
    p, q = 13, 13 ** 3
    t37 = 37 % p

    def fmul(x, y):
        a0, a1, a2 = x
        b0, b1, b2 = y
        return ((a0 * b0 + t37 * (a1 * b2 + a2 * b1)) % p,
                (a0 * b1 + a1 * b0 + t37 * a2 * b2) % p,
                (a0 * b2 + a1 * b1 + a2 * b0) % p)
    idxs = np.arange(q)
    el = (idxs % p, (idxs // p) % p, idxs // (p * p))    # all field elements
    cube = fmul(fmul(el, el), el)
    a = tuple(x[:, None] for x in el)
    b = tuple(x[None, :] for x in el)
    ab = fmul(a, b)

    def zeros_chart1(c):
        cr = tuple(int(t) % p for t in c)
        a3 = tuple(x[:, None] for x in cube)
        b3 = tuple(x[None, :] for x in fmul(fmul(cr, cr), cube))
        lin = fmul(tuple((2 * A * x) % p for x in cr), ab)
        const = tuple((2 * B * x) % p for x in cr)
        G = tuple((a3[i] - b3[i] - lin[i] - const[i]) % p for i in range(3))
        return int(np.count_nonzero((G[0] == 0) & (G[1] == 0) & (G[2] == 0)))
    im = {(0, 0)}
    for cl in L.classes():
        if cl == (0, 0):
            continue
        c = L.rep(cl)
        assert L.cls(c) == cl
        if cl[0] == 0:
            z = zeros_chart1(c)
            print(f"      place above 13, unit class {cl}: zeros of the reduction of C_c(a,b,1) over F_2197^2: {z}")
            sol = soluble(L, c, skip_chart1=True) if z == 0 else soluble(L, c)
        else:
            sol = soluble(L, c)
        if sol:
            im.add(cl)
    return span3(sorted(im), 2)


if __name__ == "__main__":
    main()
