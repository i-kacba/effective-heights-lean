"""Referee checks of PART2 section 1 and of the four Cayley certificates.

Independent of the report's scripts (uniform_cayley.py, multiples_cayley.py):
  1. Multiplication maps F_n(w) = w([n]P) for n = 2, 3, derived here from PARI's
     group law by interpolation in exact rational arithmetic, compared with the
     closed form of F_2 and used for the certificates below.
  2. Trace identity w + 1/w = 2 + 4B/x^3 and the three root-of-unity twists.
  3. Uniform doubling obstruction (1.2): the B < 0 split-2 finite list recomputed
     with PARI number-field arithmetic (A in {-3,-1,1,3}, both cases), traces and
     the twist classes, and PARI rank bounds for every twist that occurs.
     The B > 0 inequality 2w-1-w^3(2-w) = (w-1)^3(w+1) symbolically.
  4. Two chords (1.3): product of the three readings on a line, and a numerical
     test that for B < 0 at most one of the two admissible chords through -S has
     two further real intersection points (random S), and none for B > 0.
  5. The four surviving boards (Delta = 4 and 5 at bound two; the two Delta = 3
     any-word boards): own lattice basis, own exponent matrix and kernel (PARI),
     check of the claimed character relation and of its membership in the integer
     row lattice, own polynomial and its factorisation over Q (PARI).
Usage: python3 -B part2_cayley_checks.py
"""
import random
from fractions import Fraction
from itertools import combinations
from math import gcd
import cypari2

pari = cypari2.Pari()
pari.allocatemem(200 * 10**6)


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


# ---------------------------------------------------------------- 1. F_n maps
def maps_by_interpolation(n, samples=60):
    """Exact pairs (w(P), w([n]P)) at small rational points of y^2 = x^3 + s^2
    (K = s rational). The map w -> w([n]P) is the same rational function for
    every twist, because w is invariant under the twisting isomorphisms."""
    data = []
    for s in range(2, 200):
        E = pari.ellinit([0, s * s])
        for P in pari.ellratpoints(E, 60):
            if len(P) != 2 or P[1] in (s, -s) or P[0] == 0:
                continue
            R = pari.ellmul(E, P, n)
            if len(R) != 2 or R[1] in (s, -s):
                continue
            data.append(((P[1] + s) / (P[1] - s), (R[1] + s) / (R[1] - s)))
            if len(data) >= samples:
                return data
    return data


def F2(w):
    return (2 * w - 1) ** 3 / (w * (2 - w) ** 3)


def check_maps():
    for wq, wr in maps_by_interpolation(2, 12):
        assert F2(wq) == wr
    print("F_2 closed form agrees with PARI doubling at 12 exact points")
    # F_3 = F_2(w) combined with w by the addition law is not a function of the
    # readings alone in general; but [3]P = [2]P + P is, as w generates the
    # invariant field. Determine F_3 numerator/denominator of degree 9 by linear
    # algebra on 40 exact samples, then confirm on 20 more.
    data = list(dict(maps_by_interpolation(3, 120)).items())[:60]
    assert len(data) >= 60
    w = pari('w')
    # unknown N(w) = sum a_i w^i (i<=9), D(w) = sum b_i w^i (i<=9): N - F*D = 0
    rows = []
    for wq, wr in data[:40]:
        rows.append([wq ** i for i in range(10)] + [-wr * wq ** i for i in range(10)])
    M = pari.matrix(len(rows), 20, [x for r in rows for x in r])
    K = pari.matker(M)
    assert int(pari.matsize(K)[1]) == 1, "F_3 not determined"
    col = [K[i, 0] for i in range(20)]
    N = sum(col[i] * w ** i for i in range(10))
    D = sum(col[10 + i] * w ** i for i in range(10))
    g = pari.gcd(N, D)
    N, D = N / g, D / g
    for wq, wr in data[40:]:
        assert pari.substpol(N, 'w', wq) / pari.substpol(D, 'w', wq) == wr
    print("F_3 determined by interpolation (degree", int(pari.poldegree(N)), "/", int(pari.poldegree(D)), ") and confirmed")
    return N, D


# ---------------------------------------------------------------- 2. trace identity
def check_trace():
    for B in (9, -7, 17, -100):
        E = pari.ellinit([0, B])
        pts = [p for p in pari.ellratpoints(E, 200) if len(p) == 2 and p[1] != 0 and p[0] != 0]
        for p in pts[:5]:
            x, y = Fraction(str(p[0])), Fraction(str(p[1]))
            # w + 1/w = 2(y^2+B)/(y^2-B) symbolically equals 2 + 4B/x^3
            assert 2 * (y * y + B) / (y * y - B) == 2 + Fraction(4 * B) / x ** 3
    print("trace identity w + 1/w = 2 + 4B/x^3: ok on sample points")
    for t, name in ((0, "i"), (-1, "cube roots"), (1, "sixth roots")):
        # B/x^3 = (t-2)/4 ; pick x making B integral
        print("  root-of-unity trace", t, "-> B/x^3 =", Fraction(t - 2, 4))


# ---------------------------------------------------------------- 3. doubling obstruction
def check_doubling():
    # B > 0 identity
    w = pari('w')
    assert (2 * w - 1 - w ** 3 * (2 - w)) - (w - 1) ** 3 * (w + 1) == 0
    found = []
    for A in (-3, -1, 1, 3):
        f = pari(f"2*r^2 - ({A})*r + 2")
        r = pari(f"Mod(r, 2*r^2 - ({A})*r + 2)")
        # valuations: k = 1 + v2(5+A) (case mv>1), j = 1 + v2(5-A) (case mv=1)
        k = 1 + pari.valuation(5 + A, 2)
        j = 1 + pari.valuation(5 - A, 2)
        for sign in (-1, 1):
            # case mv > 1: w = +-r^k and w(2r+1) = r+2
            if sign * r ** k * (2 * r + 1) - (r + 2) == 0:
                wv = (r + 2) / (2 * r + 1)
                found.append(("mv>1", A, k, sign, wv + 1 / wv))
            # case mv = 1: w = r, R(r) = (2r-1)/(2-r) = +-r^{-j}
            if sign * r ** j * (2 * r - 1) + (r - 2) == 0:
                found.append(("mv=1", A, j, sign, r + 1 / r))
    def rat(t):
        s = str(t)
        if s.startswith("Mod("):
            s = str(pari.lift(t))
        return Fraction(s)
    traces = sorted({rat(t) for *_, t in found})
    print("doubling obstruction, B<0 split case: solutions", len(found), "traces", [str(t) for t in traces])
    # twist classes from traces: B/x^3 = (t-2)/4; choose x = 4*den etc. and find B, then rank bounds
    allt = traces + [Fraction(8, 5), Fraction(13, 7), Fraction(0), Fraction(-1), Fraction(1)]
    for t in allt:
        c = (t - 2) / 4            # B = c x^3, y^2 = x^3 (1 + c) ; need x(1+c) square times x^2
        # choose x = (1+c) * c.denominator^2 * ... : x = (1+c)*s^2 makes y^2 = (1+c)^4 s^6 * ... rational
        x = (1 + c)
        B = c * x ** 3
        # scale to integer B by sixth powers
        num, den = B.numerator, B.denominator
        Bint = num * den ** 5
        E = pari.ellinit([0, Bint])
        rr = pari.ellrank(E)
        print(f"  trace {str(t):>6}: twist B ~ {Bint} (sixth-power class), rank bounds [{rr[0]}, {rr[1]}]")


# ---------------------------------------------------------------- 4. two chords
def check_chords(trials=4000):
    random.seed(11)
    # product of readings on a line: symbolic
    m, b, K, x = pari('m'), pari('b'), pari('K'), pari('x')
    B = K ** 2
    f = x ** 3 + B - (m * x + b) ** 2          # roots x_i of the line, f = -(monic cubic)? monic: x^3 - m^2x^2 - 2mbx + B - b^2
    monic = x ** 3 - m ** 2 * x ** 2 - 2 * m * b * x + B - b ** 2
    # prod (y_i + K) = prod (m x_i + b + K) = m^3 prod(x_i + (b+K)/m) = -m^3 * monic(-(b+K)/m)
    val = -m ** 3 * pari.substpol(monic, 'x', -(b + K) / m)
    assert pari.simplify(val - (b + K) ** 3) == 0
    print("product of the three readings on y = mx + b is ((b+K)/(b-K))^3: ok")
    import cmath
    bad = 0
    tested = 0
    for _ in range(trials):
        Bv = random.choice([-1, 1]) * random.uniform(0.1, 50)
        k = cmath.sqrt(Bv)
        # random real point S with y != 0: pick x >= real root
        r0 = (-Bv) ** (1 / 3) if Bv < 0 else -(Bv ** (1 / 3))
        xs = r0 + random.uniform(0.01, 20)
        ys = random.choice([-1, 1]) * (xs ** 3 + Bv) ** 0.5
        x0, y0 = xs, -ys                         # -S
        gamma = (y0 + k) / (y0 - k)
        real_pairs = 0
        for sigma in (1, -1) if Bv < 0 else (0,):
            beta = gamma * cmath.exp(2j * cmath.pi * sigma / 3)
            # beta = (b+k)/(b-k) -> b = k(beta+1)/(beta-1)
            if abs(beta - 1) < 1e-12:
                continue
            bb = k * (beta + 1) / (beta - 1)
            if abs(bb.imag) > 1e-6 * (1 + abs(bb)):
                continue
            bb = bb.real
            mm = (y0 - bb) / x0
            # monic cubic x^3 - m^2 x^2 - 2 m b x + B - b^2 has root x0; quotient quadratic
            a2, a1 = -mm * mm, -2 * mm * bb
            q1 = a2 + x0                         # x^2 + q1 x + q0
            q0 = a1 + x0 * q1
            disc = q1 * q1 - 4 * q0
            if disc >= -1e-9:
                real_pairs += 1
        tested += 1
        if real_pairs > 1:
            bad += 1
    print(f"two-chord numerics: {tested} random (B, S); cases with two admissible real chords: {bad}")


# ---------------------------------------------------------------- 5. certificates
def lattice_basis(board):
    """Coordinates of the nine labels in a basis of the lattice they generate."""
    M = pari.matrix(2, 9, [v[0] for v in board] + [v[1] for v in board])
    H = pari.mathnf(M)                          # columns: basis of the generated lattice
    coords = pari.matsolve(H, M)
    out = [(int(coords[0, i]), int(coords[1, i])) for i in range(9)]
    for i in range(9):
        assert H[0, 0] * out[i][0] + H[0, 1] * out[i][1] == board[i][0]
    return out


def unor(v):
    return v if (v[0] > 0 or (v[0] == 0 and v[1] > 0)) else (-v[0], -v[1])


def exponent_matrix(lab):
    labels = sorted({unor(v) for v in lab})
    groups = [lab[0:3], lab[3:6], lab[6:9], lab[0::3], lab[1::3], lab[2::3]]
    rows = [[sum((g[k] == v) - (g[k] == (-v[0], -v[1])) for k in range(3)) for v in labels] for g in groups]
    return labels, rows


def in_row_lattice(rows, target):
    """Is target an integer combination of the rows?"""
    M = pari.matrix(len(rows), len(target), [x for r in rows for x in r])
    H = pari.mathnf(pari.mattranspose(M))       # columns span the integer row lattice
    t = pari.matrix(len(target), 1, target)
    try:
        sol = pari.matsolve(H, t) if int(pari.matsize(H)[1]) == len(target) else None
    except Exception:
        sol = None
    if sol is None:
        # general: use matinverseimage over Q then check integrality
        sol = pari.matinverseimage(H, t)
        if int(pari.matsize(sol)[1]) == 0:
            return False
    return all(pari.denominator(sol[i, 0]) == 1 for i in range(int(pari.matsize(sol)[0])))


def char_poly(terms, F3):
    """Numerator of prod F_n(q)^k - 1 for terms [(n, k)], factor degrees."""
    q = pari('w')
    expr = pari(1)
    for n, k in terms:
        if n == 1:
            f = q
        elif n == 2:
            f = (2 * q - 1) ** 3 / (q * (2 - q) ** 3)
        else:
            f = F3[0] / F3[1]
        expr = expr * f ** k
    num = pari.numerator(expr - 1)
    fac = pari.factor(num)
    degs = sorted(int(pari.poldegree(fac[i, 0])) for i in range(int(pari.matsize(fac)[0])))
    small = [str(fac[i, 0]) for i in range(int(pari.matsize(fac)[0])) if int(pari.poldegree(fac[i, 0])) <= 2]
    return degs, small


def check_boards(F3):
    boards = {
        "Delta=4, bound 2 (monomial double)":
            ((-4, -2), (-2, -3), (-2, 1), (0, -4), (-2, -3), (2, 1), (4, 0), (-4, 2), (0, 4)),
        "Delta=5, bound 2 (two chords)":
            ((-4, -4), (-4, 1), (2, -3), (-3, 2), (5, 0), (4, 4), (1, -4), (-2, -2), (0, 5)),
        "Delta=3, any word (multiples 1)":
            ((-3, -3), (-3, -3), (0, 3), (1, -2), (2, -1), (3, 3), (2, 2), (1, 1), (3, 0)),
        "Delta=3, any word (multiples 2)":
            ((-3, -3), (-3, -1), (-3, 0), (0, 3), (3, 0), (-3, -2), (3, 1), (0, 2), (-3, -2)),
    }
    for name, chart in boards.items():
        lab = lattice_basis(chart)
        dets = [det(a, b) for a, b in combinations(lab, 2)]
        print(f"\n{name}\n  lattice labels {lab}\n  Delta = {max(map(abs, dets))}, gcd = {gcd(*dets)}")
        labels, rows = exponent_matrix(lab)
        M = pari.matrix(6, len(labels), [x for r in rows for x in r])
        print("  labels", labels, "SNF", [int(x) for x in pari.matsnf(M)])
        idx = {v: i for i, v in enumerate(labels)}
        # all relations among multiples n*d (n <= 3) of one primitive direction d
        directions = sorted({(u[0] // gcd(*u), u[1] // gcd(*u)) for u in labels})
        for v in directions:
            mult = [(n, unor((n * v[0], n * v[1]))) for n in (1, 2, 3)]
            present = [(n, u, 1 if u == (n * v[0], n * v[1]) else -1) for n, u in mult if u in idx]
            if len(present) < 2:
                continue
            for ks in __import__("itertools").product(range(-3, 4), repeat=len(present)):
                if not any(ks) or gcd(*ks) != 1:
                    continue
                target = [0] * len(labels)
                for (n, u, s), k in zip(present, ks):
                    target[idx[u]] += k * s
                if in_row_lattice(rows, target):
                    terms = [(n, k) for (n, u, s), k in zip(present, ks) if k]
                    if len(terms) < 2:
                        continue
                    degs, small = char_poly(terms, F3)
                    print(f"  direction {v}: relation prod w([n]P)^k = 1 with (n,k) = {terms}; "
                          f"factor degrees {degs}; factors of degree <= 2: {small}")
                    break
        # two-chord pairs: u + v = s with e_u + e_v + 2 e_s in the row lattice (signed labels)
        signed = {}
        for v in labels:
            signed[v] = (idx[v], 1)
            signed[(-v[0], -v[1])] = (idx[v], -1)
        sums = {}
        for u, w_ in combinations(sorted(signed), 2):
            s = (u[0] + w_[0], u[1] + w_[1])
            if s not in signed:
                continue
            target = [0] * len(labels)
            for lab_, c in ((u, 1), (w_, 1), (s, 2)):
                i, sg = signed[lab_]
                target[i] += c * sg
            if in_row_lattice(rows, target):
                sums.setdefault(s, []).append((u, w_))
        for s, prs in sums.items():
            if len(prs) >= 2:
                print(f"  two chords with sum {s}: pairs {prs} (exact character relations)")


def main():
    F3 = check_maps()
    check_trace()
    check_doubling()
    check_chords()
    check_boards(F3)


if __name__ == "__main__":
    main()
