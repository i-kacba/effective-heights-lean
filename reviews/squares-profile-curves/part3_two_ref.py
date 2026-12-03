"""Referee's recomputation of PART3 section 6 (two-support profiles) modulo 65537.

Own chord-and-tangent law on y^2 = x^3 - x over GF(p)(x) (rational functions as pairs of
nmod_poly), no PARI division polynomials.  For each profile (l, m, r):
  adjacent (l = 0):  Z = 2 R_r - R_m;   endpoints:  Z = (R_r + R_l)/2,
written Z = F/G with G = w B D over the two multiplication denominators.  Checks: each private
block (F + jG)/(x + j), j = 0, +-1, has degree N = a^2 + b^2 - 2, is squarefree, the blocks are
coprime and do not vanish at 0, +-1 (so H: Y^2 = block_0 in T = 1/x^2 has N/2 simple roots and
genus N/4 - 1); and the two automorphism invariants c = -n - 4 [x^2]P/P(0), rho = P(1)/P(0)
of P = product of the blocks, n = 3N, with c != 0 and rho != 2^n.
Usage: python3 -B part3_two_ref.py
"""

from flint import nmod_poly

P = 65537
X = nmod_poly([0, 1], P)
ONE = nmod_poly([1], P)
FX = X**3 - X


class RF:
    def __init__(self, num, den=ONE):
        g = num.gcd(den)
        num, den = num // g, den // g
        c = pow(int(den.coeffs()[-1]), -1, P)
        self.num, self.den = num*c, den*c

    def __add__(self, o): return RF(self.num*o.den + o.num*self.den, self.den*o.den)
    def __sub__(self, o): return RF(self.num*o.den - o.num*self.den, self.den*o.den)
    def __mul__(self, o): return RF(self.num*o.num, self.den*o.den)
    def __truediv__(self, o): return RF(self.num*o.den, self.den*o.num)
    def __eq__(self, o): return self.num == o.num and self.den == o.den


def c(k):
    return RF(nmod_poly([k % P], P))


def add(Pt, Qt):
    (x1, w1), (x2, w2) = Pt, Qt
    fx = RF(FX)
    if x1 == x2:
        mu = (c(3)*x1*x1 - c(1))/(c(2)*fx*w1)
        x3 = fx*mu*mu - c(2)*x1
    else:
        mu = (w2 - w1)/(x2 - x1)
        x3 = fx*mu*mu - x1 - x2
    return x3, mu*(x1 - x3) - w1


def multiples(nmax):
    base = (RF(X), c(1))
    out = {1: base[0]}
    cur = base
    for n in range(2, nmax + 1):
        cur = add(base, base) if n == 2 else add(cur, base)
        out[n] = cur[0]
    return out


TABLE = {(0, 5, 7): (541, 4096), (1, 0, 7): (12637, 256), (0, 13, 7): (33758, 16),
         (0, 7, 17): (51575, 65281), (0, 13, 17): (20254, 4096), (0, 17, 7): (48123, 65281),
         (7, 0, 17): (65009, 65281)}
GENUS = {(0, 5, 7): 17, (1, 0, 7): 11, (0, 13, 7): 53, (0, 7, 17): 83}


def main():
    R = multiples(17)
    for n, Rn in R.items():
        assert Rn.num.degree() == n*n and Rn.den.degree() == n*n - 1
    for q, (c_tab, rho_tab) in TABLE.items():
        l, m, r = q
        if l == 0:
            a, b, w1, w2, w = r, m, 2, -1, 1
        else:
            a, b, w1, w2, w = r, l, 1, 1, 2
        A, B = R[a].num, R[a].den
        C, D = R[b].num, R[b].den
        F = A*D*w1 + C*B*w2
        G = B*D*w
        N = a*a + b*b - 2
        Ptot = ONE
        blocks = []
        for j in (-1, 0, 1):
            blk, rem = divmod(F + G*j, X + j)
            assert rem == 0 and blk.degree() == N
            assert blk.gcd(blk.derivative()).degree() == 0
            assert all(int(blk(e)) != 0 for e in (0, 1, P - 1))
            blocks.append(blk)
            Ptot = Ptot*blk
        assert all(blocks[i].gcd(blocks[k]).degree() == 0 for i in range(3) for k in range(i))
        # block_0 is even in x (Z is odd): H : Y^2 = block_0(x) as a polynomial in T = 1/x^2
        b0 = blocks[1]
        assert all(int(b0.coeffs()[k]) == 0 for k in range(1, N + 1, 2))
        n = 3*N
        cc = (-n - 4*int(Ptot.coeffs()[2])*pow(int(Ptot.coeffs()[0]), -1, P)) % P
        rho = int(Ptot(1))*pow(int(Ptot(0)), -1, P) % P
        assert cc != 0 and rho != pow(2, n, P)
        g = N//4 - 1
        print(f"{q}: N={N}, H genus N/4-1={g}"
              + (f" (claimed {GENUS[q]})" if q in GENUS else "")
              + f"; c={cc} (table {c_tab}), P(1)/P(0)={rho} (table {rho_tab}), 2^n={pow(2, n, P)}", flush=True)
        assert (cc, rho) == (c_tab, rho_tab)
        if q in GENUS:
            assert g == GENUS[q]


if __name__ == "__main__":
    main()
