"""Referee's independent checks for the two-mark profiles (0,q,1).

Uses only the referee's own group law (plane.py) and python-flint / cypari2:
  * x([q]P) at x(P)=1/d equals (A_q(d^2)/B_q(d^2))^2 / d, with A_5, B_5 as printed;
  * square classes over Q(d) of all eight cell ratios on the graph 1+s=d R_q(1/d),
    including constants; independence; branch places; Riemann-Hurwitz genus,
    compared with 24 q^2 - 31;
  * the descent data for G over Q(sqrt 2): resultant, separability, dyadic sign,
    the three printed K-points, the 23-adic discs;
  * the middle-cell quotient degree (n^2-1)/2 and its repeated roots.

Usage: python3 -B zero51.py
"""

from pathlib import Path
import sys

from flint import fmpq_poly, fmpz_poly, fmpq
from cypari2 import Pari

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plane import RF, multiples   # the referee's own chord-and-tangent law

pari = Pari()
pari.default("nbthreads", 1)
D = fmpq_poly([0, 1])


def compose(p, q):
    """p(q) for fmpq_poly."""
    out = fmpq_poly([0])
    for coeff in reversed(p.coeffs()):
        out = out*q + coeff
    return out


def rf_at_inverse(x, n2):
    """x(1/d) for x = num/den with deg num = n2, deg den = n2-1, cleared: returns
    (N, M) polynomials in d with x(1/d) = N/(d M)."""
    num = x.num.coeffs() + [0]*(n2 + 1 - len(x.num.coeffs()))
    den = x.den.coeffs() + [0]*(n2 - len(x.den.coeffs()))
    N = fmpq_poly(list(reversed(num)))          # d^{n2} num(1/d)
    M = fmpq_poly(list(reversed(den)))          # d^{n2-1} den(1/d)
    return N, M


def to_pari(f):
    return pari.Pol([pari(str(c)) for c in reversed(f.coeffs())])


def from_pari(g):
    return fmpq_poly([fmpq(int(pari.numerator(c)), int(pari.denominator(c))) for c in reversed(list(pari.Vec(g)))])


def root_cover(q, mult):
    """Return A, B in Q[d] with d * x([q]P)(x(P)=1/d) = (A/B)^2."""
    x = mult[q][0]
    N, M = rf_at_inverse(x, q*q)                # d * x(1/d) = N/M
    g, h = to_pari(N), to_pari(M)
    gg = pari.gcd(g, h)
    g, h = g/gg, h/gg
    lead = pari.pollead(h)
    g, h = g/lead, h/lead
    return psqrt(g), psqrt(h)


def psqrt(g):
    """Exact square root of a polynomial over Q via its factorization."""
    fa = pari.factor(g)
    root, const = pari(1), pari.pollead(g)
    for f, e in zip(fa[0], fa[1]):
        assert int(e) % 2 == 0, "not a square in Q(d)"
        root *= f**(int(e)//2)
        const = const/pari.pollead(f)**int(e)
    n, m = int(pari.numerator(const)), int(pari.denominator(const))
    rn, rm = int(pari.sqrtint(n)), int(pari.sqrtint(m))
    assert rn*rn == n and rm*rm == m, "constant is not a square"
    return root*pari(rn)/rm


def main():
    mult = multiples(9)
    t = pari("t"); dd = pari("x")
    A5 = (5*t**2 - 2*t + 1)*(t**4 - 12*t**3 - 26*t**2 + 52*t + 1)
    B5 = (t**2 - 2*t + 5)*(t**4 + 52*t**3 - 26*t**2 - 12*t + 1)
    for q in (3, 5, 7, 9):
        A, B = root_cover(q, mult)                      # polynomials in x = d
        # check evenness and the printed A_5, B_5
        degA, degB = int(pari.poldegree(A)), int(pari.poldegree(B))
        assert degA == degB == (q*q - 1)//2
        assert all(pari.polcoef(A, k) == 0 and pari.polcoef(B, k) == 0 for k in range(1, q*q, 2))
        if q == 5:
            At = pari.substpol(A, dd**2, t); Bt = pari.substpol(B, dd**2, t)
            assert At == A5 and Bt == B5 or (At == -A5 and Bt == -B5) or (At == A5 and Bt == -B5) or (At == -A5 and Bt == B5), (At, Bt)
            print("q=5: d R_5(1/d) = (A(d^2)/B(d^2))^2 with the printed A, B")
        # five generators: 1-d, 1+d and C_j = ((2+jd)B^2 - A^2)/(1+jd)
        Cs = []
        for j in (-1, 0, 1):
            num = (2 + j*dd)*B**2 - A**2
            if j:
                quo, rem = pari.divrem(num, 1 + j*dd)
                assert rem == 0
            else:
                quo = num
            Cs.append(quo)
            assert int(pari.poldegree(quo)) == q*q - 1
            assert int(pari.poldegree(pari.gcd(quo, pari.deriv(quo)))) == 0      # squarefree
        gens = [1 - dd, 1 + dd] + Cs
        assert all(int(pari.poldegree(pari.gcd(gens[a], gens[b]))) == 0 for a in range(5) for b in range(a))
        # Every cell ratio (1 + i s + j d) on the graph 1+s=(A/B)^2 is, exactly over Q
        # (constants included), a square times a product of a subset of the generators.
        subsets = [tuple(k for k in range(5) if m >> k & 1) for m in range(32)]
        cell_class = {}
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                if (i, j) == (0, 0):
                    continue
                cell = (1 - i + j*dd)*B**2 + i*A**2       # (1 + i s + j d) * B^2
                hits = []
                for sub in subsets:
                    prod = cell
                    for k in sub:
                        prod *= gens[k]
                    try:
                        psqrt(prod)
                        hits.append(sub)
                    except AssertionError:
                        pass
                assert len(hits) == 1, (q, i, j, hits)
                cell_class[(i, j)] = frozenset(hits[0])
        span = {frozenset()}
        for v in cell_class.values():
            span |= {a ^ v for a in span}
        size = len(span)
        # branch places: the 3(q^2-1)+2 finite roots, plus infinity (odd degree of 1+-d)
        places = sum(int(pari.poldegree(g)) for g in gens) + 1
        genus = 1 - size + size*places//4          # Riemann-Hurwitz, all inertia of order 2
        print(f"q={q}: cells generate {size} classes over Q (constants squares), branch places {places}"
              f" (= 3q^2: {places == 3*q*q}), Riemann-Hurwitz genus {genus}, 24q^2-31 = {24*q*q-31}", flush=True)
        assert size == 32 and genus == 24*q*q - 31
        # middle-cell quotient in T: 2B^2 - A^2 as a polynomial in T = d^2
        H = pari.substpol(2*B**2 - A**2, dd**2, t)
        degH = int(pari.poldegree(H))
        rep = pari.factor(H)
        mults = [int(e) for e in rep[1]]
        repeated = sum(int(pari.poldegree(f))*(int(e) - 1) for f, e in zip(rep[0], rep[1]))
        print(f"    middle-cell quotient: deg_T(2B^2-A^2) = {degH} (= (q^2-1)/2: {degH == (q*q-1)//2}),"
              f" repeated-root excess {repeated}, multiplicities {sorted(set(mults))}", flush=True)
        if q == 5:
            descent(A5, B5, t)


def descent(A, B, t):
    res = pari.polresultant(A, B, t)
    assert res == -2**75
    H = 2*B**2 - A**2
    assert pari.poldisc(H) != 0
    # K = Q(sqrt 2), w = sqrt 2
    K = pari.nfinit(pari("y^2-2"))
    w = pari.Mod(pari("y"), pari("y^2-2"))
    eps = 1 + w
    sext = (A + w*B)/eps                      # polynomial in t with coefficients in K
    # separable: its norm is -H up to sign? (A+wB)(A-wB) = A^2-2B^2 = -H; eps*conj(eps) = -1
    pts = [(0, 1 - 2*w), (1, 8), (4, 235 - 198*w)]
    for T, V in pts:
        assert pari.subst(pari.lift(sext), t, T) == pari.lift(V**2) or \
            pari.Mod(pari.subst(pari.lift(sext), t, T), pari("y^2-2")) == V**2
    print("descent: Res(A,B) = -2^75; 2B^2-A^2 separable; (T,V) = (0,1-2w), (1,8), (4,235-198w) on G")
    # dyadic sign: (1+5w)/eps = (1-2w)^2
    assert (1 + 5*w)/eps == (1 - 2*w)**2
    # 23-adic discs: d = +-11 mod 23
    p = 23
    T0 = 121 % p
    a = int(pari.subst(A, t, T0)) % p; b = int(pari.subst(B, t, T0)) % p
    assert (a + b) % p == 0 and (a, b) == (12, 11)
    sq = {x*x % p for x in range(1, p)}
    cells = {(1 + i*0 + j*11) % p for i in (-1, 0, 1) for j in (-1, 0, 1)}  # s = 0 mod 23
    assert ((a*pow(b, -1, p))**2 - 1) % p == 0 and cells <= sq
    for r in (5, 18):                       # the two square roots of 2 mod 23
        val = (a + r*b)*pow(1 + r, -1, p) % p
        assert val not in sq and val != 0
        assert val == 11*(r - 1)**2 % p
    print("23-adic: d=+-11 gives s=0 mod 23, nine nonzero square cells, but (A+wB)/eps is a nonsquare under both embeddings")


if __name__ == "__main__":
    main()
