"""Referee replay for Programme B, Part II: every numerical constant of sections 1-4 and 6.

Pure Python 3 (no third-party packages). Exact integer/rational arithmetic where the
claim is exact; double precision with stated margins elsewhere.
Run from the repository root:  nice -n 19 python3 -B reviews/programme-b/part2_constants.py
"""
import math
import random
from fractions import Fraction as Fr

log = math.log
ok_all = True


def check(name, cond, detail=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


# Hermite constants gamma_r^r (exact, Korkine-Zolotarev / Blichfeldt)
GR = {1: Fr(1), 2: Fr(4, 3), 3: Fr(2), 4: Fr(4), 5: Fr(8), 6: Fr(64, 3)}

print("== Section 2: short representative lemma, c_r = (2r+1) gamma_r^(r/2)")
cr = {r: (2*r+1)*math.sqrt(GR[r]) for r in GR}
for r in GR:
    print(f"   r={r}: c_r={cr[r]:.6f}")
check("max c_r < 61 for r <= 6", max(cr.values()) < 61, f"c_6={cr[6]:.4f}")
check("8*61 = 488", 8*61 == 488)

print("== Section 2: real circle estimate 1/2 <= delta(P) e^{e_inf(P)} <= 4")


def simpson(f, a, b, n=4000):
    if b <= a:
        return 0.0
    h = (b-a)/n
    s = f(a)+f(b)+sum((4 if i % 2 else 2)*f(a+i*h) for i in range(1, n))
    return s*h/3


def delta(X, sigma):
    tail = lambda top: simpson(lambda v: 1/math.sqrt(1+sigma*v**6), 0.0, top)
    if X >= 2:
        return tail(X**-0.5)
    if sigma == 1:   # u = -1 + w^2
        body = simpson(lambda w: 1/math.sqrt((w*w-1)**2-(w*w-1)+1), math.sqrt(X+1), math.sqrt(3))
    else:            # u = 1 + w^2
        body = simpson(lambda w: 1/math.sqrt((1+w*w)**2+(1+w*w)+1), math.sqrt(X-1), 1.0)
    return body + tail(2**-0.5)


for sigma, lo in ((1, -1.0), (-1, 1.0)):
    grid = [lo+k*0.01 for k in range(0, 300)] + [10**(k/20) for k in range(7, 200)]
    ratios = [delta(X, sigma)/(1.0 if abs(X) <= 1 else abs(X)**-0.5) for X in grid if X >= lo]
    half = delta(lo, sigma)
    print(f"   sigma={sigma:+d}: half-period={half:.6f}, ratio range [{min(ratios):.4f}, {max(ratios):.4f}]")
    check(f"circle constants hold on sigma={sigma:+d}", 0.5 <= min(ratios) and max(ratios) <= 4)
    check(f"half-period <= 5/2 on sigma={sigma:+d}", half <= 2.5)

print("== Section 2: pointwise local corrections (Xi_2 >= 0, Xi_3 >= -log3/4, Xi_inf >= -B/3)")


def vp(n, p):
    if n == 0:
        return 10**9
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def F(U, W):
    return U*(U-8*W)**3, 64*W*(U+W)**3


def psi_p(U, W, p):
    """Psi_p for primitive integers (U, W), in units of log p."""
    A, B = F(U, W)
    return Fr(6*(p == 2) - min(vp(A, p), vp(B, p)), 6)


def xi_p(t, p, terms=6):
    """Truncated series; every omitted term has |Psi_p| <= log p, so the tail is <= 4^-terms/3."""
    U, W = t.numerator, t.denominator
    tot = Fr(0)
    for m in range(terms):
        g = math.gcd(U, W)
        U, W = U//g, W//g
        tot += Fr(1, 4**(m+1))*psi_p(U, W, p)
        U, W = F(U, W)
        if W == 0:
            break
    return tot


rng = random.Random(20261203)
worst = {2: 9, 3: 9}
samples = [Fr(rng.randint(-10**6, 10**6), rng.randint(1, 10**6)) for _ in range(3000)]
samples += [Fr(-1 + 3**k*rng.randint(1, 50), 1) for k in range(1, 6) for _ in range(40)]
samples += [Fr(2**k*rng.randint(1, 50) - 1, 2**j) for k in range(0, 5) for j in range(0, 4) for _ in range(20)]
for t in samples:
    if t in (0, -1):
        continue
    for p in (2, 3):
        worst[p] = min(worst[p], xi_p(t, p))
print(f"   sampled min Xi_2/log2 = {float(worst[2]):.4f} (truncated series), min Xi_3/log3 = {float(worst[3]):.4f}")
check("Xi_2 >= 0 on samples", worst[2] >= 0)
check("Xi_3 >= -1/4 log 3 on samples, up to the truncation tail", worst[3] >= Fr(-1, 4) - Fr(1, 3*4**6))
check("Xi_3 = -1/4 log 3 is attained (t = -1 + 27k)", worst[3] <= Fr(-1, 4))


def psi_inf(t):
    return (log(max(abs(t)*abs(t-8)**3, 64*abs(t+1)**3)) - log(64) - 4*log(max(1, abs(t))))/6


tgrid = [-1+k*1e-3 for k in range(0, 2001)] + [10**(k/2000) for k in range(1, 12000)]
mplus = min(psi_inf(t) for t in tgrid)
mminus = min(psi_inf(-r) for r in [1+k*1e-2 for k in range(0, 10000)] + [10**(k/200) for k in range(400, 2400)])
Bplus = log(2) + 0.5*log(11/10)
print(f"   min Psi_inf on t>=-1: {mplus:.8f} (B_+ = {Bplus:.8f});  on t<=-1: {mminus:.8f} (-log2 = {-log(2):.8f})")
check("Psi_inf >= -B_+ on t >= -1", mplus >= -Bplus)
check("Psi_inf >= -log 2 on t <= -1", mminus >= -log(2) - 1e-12)
check("f2(88) = -B_+ exactly and f1(88) > f2(88)",
      abs(0.5*log(1-8/88)-log(2)+Bplus) < 1e-15 and 0.5*log(89)-2/3*log(88) > -Bplus)
corr_pos = log(3)/4 + Bplus/3
corr_neg = log(3)/4 + log(2)/3
print(f"   total lower correction: D>0 {-corr_pos:.6f}, D<0 {-corr_neg:.6f}")
check("total correction >= -0.522 (both signs)", -corr_pos > -0.522 and -corr_neg > -0.522)

print("== Section 2: tripling formula t(3P) in the scale-free coordinate (exact)")


def add(P, Q, B):
    (x1, y1), (x2, y2) = P, Q
    lam = (3*x1*x1)/(2*y1) if (x1 == x2 and y1 == y2) else (y2-y1)/(x2-x1)
    x3 = lam*lam - x1 - x2
    return (x3, lam*(x1-x3) - y1)


bad = 0
for _ in range(200):
    x, y = Fr(rng.randint(-50, 50), rng.randint(1, 9)), Fr(rng.randint(-60, 60), rng.randint(1, 9))
    B = y*y - x**3
    if B == 0 or y == 0 or x == 0:
        continue
    P2 = add((x, y), (x, y), B)
    if P2[0] == x:
        continue
    P3 = add(P2, (x, y), B)
    t = x**3/B
    if t == -4:
        continue
    pred = (t**3-96*t**2+48*t+64)**3/(729*t**2*(t+4)**6)
    bad += (P3[0]**3/B != pred)
check("t(3P) = (t^3-96t^2+48t+64)^3/(729 t^2 (t+4)^6) on 200 random points", bad == 0)
check("N(-4) = -1728 = -12^3 (unit at p >= 5)", (-4)**3-96*16+48*(-4)+64 == -1728)

print("== Section 2: extreme real sector constants")
check("(0.9-1/3-1/2)*20 > (log2+log16+log4)/6",
      (0.9-1/3-1/2)*20 > (log(2)+log(16)+log(4))/6, f"{(0.9-1/3-1/2)*20:.4f} vs {(log(2)+log(16)+log(4))/6:.4f}")
check("0.4*20 > log(8)/6 (first application)", 0.4*20 > log(8)/6)
c104 = (log(2)+2*log(16))/6
check("(log2+2log16)/6 <= 1.04", c104 <= 1.04, f"{c104:.6f}")
check("1 - (2/3)(10/9) = 7/27", Fr(1)-Fr(2, 3)*Fr(10, 9) == Fr(7, 27))


def f2000(q):
    return Fr(30, 7)*(1+(log(488)+.522+1.04+3*log(q))/.074)+.635/.074


v = float(f2000(2000))
check("RHS(2000) < 1783", v < 1783, f"{v:.3f}")
check("RHS derivative (30/7)*3/(0.074 q) < 1 for q >= 2000", 30/7*3/(0.074*2000) < 1)
check("log H < 20: (20+0.635)/0.074 < 279", (20.635)/.074 < 279, f"{20.635/.074:.3f}")
q617 = 130+(35.34+.635)/.074
check("complementary range: 10*(13 mu + 3.534) and q < 617", abs(10*(6+1+6)-130) < 1e-12 and abs(10*(1.59+.354+1.59)-35.34) < 1e-9 and q617 < 617, f"{q617:.3f}")
for A in (0, 0.5, 1, 3):
    lhs = 70+60*A+(19.44+15.9*A+.635)/.074
    direct = 10*(7+6*A)+(10*(1.944+1.59*A)+.635)/.074
    check(f"(5) matches the direct derivation at A={A}", abs(lhs-direct) < 1e-9)
check("5/6 threshold: 1 > (log2+log16+log4)/6", 1 > (log(2)+log(16)+log(4))/6)
check("5/6 threshold: 1 - 1.5 log 2 >= -0.04", 1-1.5*log(2) >= -0.04, f"{1-1.5*log(2):.5f}")
check("6*0.04 + 0.635 = 0.875", abs(6*.04+.635-.875) < 1e-12)
r3000 = 6+(6*(log(488)+.522)+.875+18*log(3000))/.074
check("5/6 threshold: RHS(3000) < 3000, slope 243/q < 1", r3000 < 3000 and 18/(.074*3000) < 1, f"{r3000:.2f}")
r4000 = 8+(8*log(488)+8*.522+.635+24*log(4000))/.074
check("shape test: RHS(4000) < 4000, slope < 1", r4000 < 4000 and 24/(.074*4000) < 1, f"{r4000:.2f}")

print("== Section 2 / Part I lemma: saturated-basis bounds at q < 2000")
expected = {4: 8000000, 5: 505964425, 6: 36950417228}
for r, B in expected.items():
    # floor(sqrt(gamma_r^r * 2000^r)) in exact integer arithmetic
    X = GR[r]*2000**r
    val = math.isqrt(X.numerator*X.denominator)//X.denominator
    # correct the floor for the rational denominator
    while (val+1)**2*X.denominator <= X.numerator:
        val += 1
    while val**2*X.denominator > X.numerator:
        val -= 1
    check(f"B_{r}(2000) = {B:,}", val == B, f"computed {val:,}")
check("rank 4 bound is attained only at q = 2000 exactly (strict q < 2000 gives Delta <= 7,999,999)",
      GR[4]*2000**4 == 8000000**2)

print("== Section 6: necessity and sufficiency constants")
c210 = 3*.522+.5*log(2)+log(3)/6
check("S <= 3h + 2.10", c210 <= 2.10, f"{c210:.5f}")
for a, b in ((1, 0), (5, 2), (30, 10)):
    direct = 10*(7+a)+(10*(1.944+b)+.635)/.074
    printed = 70+10*a+(20.075+10*b)/.074
    check(f"sufficiency formula at a={a}, b={b}", abs(direct-printed) < 1e-9)

print("== Section 3: (8) assembly, M term")
check("18 log(2058 q^3) = 18 log 2058 + 54 log q; 10*18 = 180, 10*54 = 540", 14*147 == 2058 and 6*7*7*7 == 2058)
check("6 gamma_2 < 7", 6*math.sqrt(4/3) < 7, f"{6*math.sqrt(4/3):.4f}")
check("binom(54,r) from 6*3*3 = 54", 6*3*3 == 54)

print("== Section 4: rarity exponents")


def beta(d):
    return d*(1+216*log(1+2*math.sqrt(600/d)))


for d, bound in ((Fr(1, 4000), .435), (Fr(1, 1650), .996)):
    b = beta(float(d))
    check(f"beta({d}) < {bound}", b < bound, f"{b:.5f}")
check("72*1650 = 118800, 1+12*1650 = 19801", 72*1650 == 118800 and 1+12*1650 == 19801)
check("72*4000 = 288000, 1+12*4000 = 48001", 72*4000 == 288000 and 1+12*4000 == 48001)
check("36 h/q + 9.54 with h <= 2 log z + .635 gives L <= (72/q) log z + O(1)", 36*2 == 72 and abs(36*.265-9.54) < 1e-12)

print("== Section 1: orthogonal example and elementary bounds")
M = [(-53, -2, 34), (26, -43, 38), (22, 46, 37)]
rows_ok = all(sum(a*b for a, b in zip(M[i], M[j])) == (3969 if i == j else 0) for i in range(3) for j in range(3))
cols = list(zip(*M))
cols_ok = all(sum(a*b for a, b in zip(cols[i], cols[j])) == (3969 if i == j else 0) for i in range(3) for j in range(3))
vals = [a*a for row in M for a in row]
check("rows and columns orthogonal of length 63", rows_ok and cols_ok)
check("nine distinct squared entries, line sums 63^2", len(set(vals)) == 9 and all(sum(a*a for a in row) == 3969 for row in M + cols))
heron = True
for i, j in ((0, 1), (0, 2), (1, 2)):
    G = [abs(M[i][k]*M[j][k]) for k in range(3)]
    G1, G2, G3 = G
    heron &= (G1+G2+G3)*(-G1+G2+G3)*(G1-G2+G3)*(G1+G2-G3) == 0
check("Heron product of the three geometric means vanishes for every row pair", heron)
check("(15/16)^2 - 1/4 = 161/256 > 1/2", Fr(15, 16)**2 - Fr(1, 4) == Fr(161, 256))


def D(a, b, c):
    return (a**3-b**3-c**3)**2 - 4*(b*c)**3


viol = 0
for H in range(1, 120):
    for b in range(1, H+1):
        for c in range(1, b+1):
            if math.gcd(H, b, c) != 1:
                continue
            DD = D(H, b, c)
            if DD == 0:
                continue
            if c**3*16 <= H and abs(DD) < H**3:
                viol += 1
            if b == H and abs(DD) < 3*H**3:
                viol += 1
            Ga, Gb, Gc = math.gcd((b**3-c**3)**2, H**3), math.gcd((H**3-c**3)**2, b**3), math.gcd((H**3-b**3)**2, c**3)
            if DD % (Ga*Gb*Gc):
                viol += 1
            if math.isqrt(b*c)**2 == b*c:
                n = 2*math.isqrt(b*c)**3
                if abs(DD) < 2*n-1:
                    viol += 1
check("elementary bounds and G_aG_bG_c | D on all primitive positive triples with H < 120", viol == 0)

print("== Pasten consequence: rho <= log H - (1/3) log log H + (4/3) log log log H + O(1)")
check("(1/6)*2 = 1/3 and (1/6)*8 = 4/3", Fr(2, 6) == Fr(1, 3) and Fr(8, 6) == Fr(4, 3))

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
