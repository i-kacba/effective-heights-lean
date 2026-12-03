"""Referee replay for Programme B, Part IV: constants of sections 2-5, recomputed independently.

Pure Python 3 (standard library). Run from the repository root:
    nice -n 19 python3 -B reviews/programme-b/part4_check_constants.py
"""
import math
from fractions import Fraction as Fr

log = math.log
ok_all = True


def check(name, cond, detail=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


grid = [k/2000 for k in range(0, 400001)]   # u in [0, 200]
L12 = log(12)

print("== Section 2: class, mixed and depth constants")
g9 = max((u+.136)/max(.4467, (u-L12)/3) for u in grid)
check("gap class: max_u (u+.136)/max(.4467,(u-log12)/3) < 9", g9 < 9, f"{g9:.4f}")
m1 = max((2*u+.635)/max(.2965, u/9-.496) for u in grid)
check("mixed, model E+ (d = m^2): max (2u+.635)/max(.2965,u/9-.496) < 51", m1 < 51, f"{m1:.3f}")
m2 = max((2*u+.635)/max(.1489, (u-L12)/9) for u in grid)
check("mixed, model E- (d = -27m^2): max (2u+.635)/max(.1489,(u-log12)/9) < 56", m2 < 56, f"{m2:.3f}")
check("mixed depth: 2 + (2*.354+.635)/.1489 < 12", 2+(2*.354+.635)/.1489 < 12, f"{2+(2*.354+.635)/.1489:.3f}")
q11 = min(max(.4467, (u-L12)/3) - (1+u)/11 for u in grid)
check("source floor q >= (1+u)/11 for all u", q11 >= 0, f"min margin {q11:.5f}")
check("packing base: 2 sqrt(1.2*11) <= 8 and .136 <= .2 log 2", 2*math.sqrt(13.2) <= 8 and .136 <= .2*log(2))
check("cubefree classes collide with a sixth-power class only as d = m^2 or -27 m^2: (-27) = (sqrt(-3))^6",
      (-3)**3 == -27)

print("== Section 1: cell class cutoff rule and exponent of (C2)")


def jrule(eta):
    j = 0
    while Fr(129+12*j, 2**j) > Fr(9, 10)*eta:
        j += 1
    return j


for eta, jexp in ((Fr(1, 10), 12), (Fr(1, 100), 16)):
    j = jrule(eta)
    d = 2.0**-j
    ex = d*(1+32*log(1+49/math.sqrt(d)))
    check(f"eta={eta}: j = {jexp}, and the (C2) exponent {ex:.5f} <= (129+12j)/2^j <= 0.9 eta",
          j == jexp and ex <= (129+12*j)/2**j <= .9*float(eta))

print("== Section 3: boxes")
HER = {1: Fr(1), 2: Fr(4, 3), 3: Fr(2), 4: Fr(4), 5: Fr(8), 6: Fr(64, 3), 7: Fr(64), 8: Fr(256)}


def box(k, C):
    X = (HER[k] if k <= 8 else Fr(k)**k)*Fr(C)**k
    v = math.isqrt(X.numerator//X.denominator)
    while (v+1)**2*X.denominator <= X.numerator:
        v += 1
    while v**2*X.denominator > X.numerator:
        v -= 1
    return v


rows = [("target 1/10", 4096, 20), ("target 1/100", 65536, 200), ("common 1/10", 10, 10), ("common 1/100", 100, 100)]
author = {}
with open("barrier/programme-b/part4_constants.out") as f:
    lab = None
    blocks = []
    for line in f:
        w = line.split()
        if w and w[0] in ("cell", "gap", "mixed") and w[1] == "q":
            blocks.append((w[0], int(w[3]), [int(x) for x in w[5:]]))
mismatch = 0
for kind, C, bx in blocks:
    dim = {"cell": 8, "gap": 11, "mixed": 20}[kind]
    mine = [box(k, C) for k in range(1, dim+1)]
    mismatch += (mine != bx)
check(f"all {len(blocks)} box rows of part4_constants.out recomputed independently", mismatch == 0 and len(blocks) == 12)
for name, ic, ig in rows:
    Cc, Cg, Cm = 339*ic, 9*ig, 56*ig
    print(f"   {name}: C_c={Cc:,} C_g={Cg} C_mix={Cm}  one packet B1,B2 = {box(1, Cg)}, {box(2, Cg)}")
check("one-packet boxes 13/207, 42/2078, 9/103, 30/1039",
      [(box(1, 9*g), box(2, 9*g)) for _, _, g in rows] == [(13, 207), (42, 2078), (9, 103), (30, 1039)])

print("== Section 3: effective summation (5)")


def summation(alpha, sigma):
    k0 = next(k for k in range(1, 100) if alpha*(2**k-1)**2 >= 64)
    J = math.ceil(2*(6*alpha*k0+18)/(sigma-alpha))
    K0 = 8+2**(J+2)
    b = (sigma-alpha)/2
    # least h with 2b(2^h-1)^2 >= 64 K0, exact in rationals
    target = Fr(64*K0)/(2*b)
    h = max(0, (int(target).bit_length()-1)//2-2)
    while Fr((2**h-1)**2) < target:
        h += 1
    return k0, J, K0, h


for name, alpha, sigma, exp in (("target 1/10", Fr(1, 20), Fr(1, 10), (6, 792, 403)),
                                ("target 1/100", Fr(1, 200), Fr(1, 100), (7, 7284, 3650)),
                                ("common 1/10", Fr(1, 10), Fr(1, 5), (5, 420, 216)),
                                ("common 1/100", Fr(1, 100), Fr(1, 50), (7, 3684, 1850))):
    k0, J, K0, h = summation(alpha, sigma)
    check(f"{name}: k0, J, h0 = {k0}, {J}, {h}", (k0, J, h) == exp)

print("== Section 3: cell prefactors 2^716, 2^780 (INSTANCES formula) and literal rows")
for eta, j, expect in ((Fr(1, 10), 12, 716), (Fr(1, 100), 16, 780)):
    b = eta-Fr(129+12*j, 2**j)
    target = Fr(49**2*64)/(2*b)
    h = 0
    while Fr((2**h-1)**2) < target:
        h += 1
    check(f"eta={eta}: cell prefactor exponent 12+64h = {12+64*h}", 12+64*h == expect)
for delta, lval, power in ((0.1, 4.83, 0.45), (0.01, 5.97, 0.055)):
    a = 43*delta/200
    l = log(1+18/math.sqrt(a))
    resid = power-a*(1+4*lval)
    check(f"delta={delta}: log(1+18/sqrt a) = {l:.4f} < {lval}, residual exponent {resid:.5f} > 0", l < lval and resid > 0)
check("72/339 + 9.61/4000 <= 43/200", 72/339+9.61/4000 <= 43/200)
check("rank slope 1.01/log3 + 4/(256 log2) < 1", 1.01/log(3)+4/(256*log(2)) < 1, f"{1.01/log(3)+4/(256*log(2)):.4f}")
check("x >= 400 gives x/36 - .265 >= x/37", 400/36-.265 >= 400/37)
check("2 sqrt(2.001*37) <= 18 and 2 sqrt(2.001*200) <= 49", 2*math.sqrt(2.001*37) <= 18 and 2*math.sqrt(2.001*200) <= 49)
lp = 403*(8+2**794)
print(f"   size of the 1/10 prefactor: log2 = 9 + 403*(8 + 2^794) ~ 2^{math.log2(lp):.1f};"
      f" it beats the trivial Z^9 count only for log Z > ~10^{(math.log10(lp*log(2)/8.9)):.0f}")

print("== Section 4: counts")
check("82,944 = 9 * 36 * 2^6 * 4", 9*36*2**6*4 == 82944)


def NZ(logZ):
    return math.floor(math.sqrt((3*logZ+log(3))/log(4/3)))


def NZ_alt(logZ):   # Stage 0 Part IV: max{n : 4^(n^2) <= 3^(n^2+1) Z^3}
    n = 0
    while (n+1)**2*log(4) <= ((n+1)**2+1)*log(3)+3*logZ:
        n += 1
    return n


agree = all(NZ(e*log(10)) == NZ_alt(e*log(10)) for e in range(1, 300))
check("N_Z of Stage 0 Part III equals the definition in Stage 0 Part IV (Z = 10^1..10^299)", agree)
for e in (10, 30, 80, 100, 1000):
    n = NZ(e*log(10))
    print(f"   Z = 10^{e}: N_Z = {n}, bound (10) = 82,944 N_Z^10 = {82944*n**10:.3e}")
check("degree exponents: 2/12 = 1/6, 2/24 = 1/12 > 2/25, 4/(sqrt3 * 3) < 1",
      Fr(2, 12) == Fr(1, 6) and Fr(2, 24) == Fr(1, 12) and Fr(2, 25) < Fr(1, 12) and 4/(math.sqrt(3)*3) < 1)
check("rank two, N >= 2 gives q(G) <= h/2: 2/(sqrt3*N) <= 1/2 for N >= 3", 2/(math.sqrt(3)*3) <= .5)
check("H(G) < 2 sqrt Z: exp(.068 + log(6)/3) < 2", math.exp(.068+log(6)/3) < 2, f"{math.exp(.068+log(6)/3):.4f}")


def primes_upto(n):
    s = bytearray([1])*(n+1)
    s[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n)+1):
        if s[p]:
            s[p*p::p] = bytearray(len(range(p*p, n+1, p)))
    return [i for i, f in enumerate(s) if f]


PR = primes_upto(4_000_000)


def logN4(t):
    """log max_{m <= e^{3t}, m cubefree, m >= 3} N_m(t), N_m = (1+8 sqrt(t/(1+u)))^(2+2 omega)."""
    best, theta, w = 0.0, 0.0, 0
    while True:
        u = max(theta, log(3))
        best = max(best, (2+2*w)*log(1+8*math.sqrt(t/(1+u))))
        if theta+log(PR[w]) > 3*t:
            return best
        theta += log(PR[w])
        w += 1


print("   exponent of the 'Z^o(1)' factor N_m^3 max N_m' used in section 4(a), via envelope (4):")
for t in (10, 100, 1000, 1e4, 1e5, 1e6):
    print(f"     log Z = {t:>9.0f}: (max N)^4 = Z^{4*logN4(t)/t:.3f}")

print("== Section 5")
for alpha in (Fr(1, 10), Fr(1, 100)):
    Ca = 1+8*math.sqrt(2/alpha)
    print(f"   alpha={alpha}: C_alpha = {Ca:.3f}, log power in (13) = ceil(C^8)-1 ~ {Ca**8:.3e}")
check("(14): 16^4 * 9 * 6! < 2^29, 6*268 < 2^11, 34+11+29 = 74, 5*(4+1)^2 = 125",
      16**4*9*720 < 2**29 and 6*268 < 2**11 and 34+11+29 == 74 and 5*25 == 125)
check("(14): (3M)^2 M^4 on E^6 = 9 * 6! = 6480", 9*math.factorial(6) == 6480)
check("(15): 1+3(2+2w1)+3(2+2w2) = 13 + 6w1 + 6w2", all(1+3*(2+2*a)+3*(2+2*b) == 13+6*a+6*b for a in range(5) for b in range(5)))

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
