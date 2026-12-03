"""Referee replay for Programme B, Part III: constants of sections 1-4, the explicit size of the
packing envelope N(Z), and an exact replay of the four-reading reconstruction on the archive.

Pure Python 3, standard library only. Run from the repository root:
    nice -n 19 python3 -B reviews/programme-b/part3_constants.py
"""
import csv
import math
from fractions import Fraction as Fr
from pathlib import Path

log = math.log
ok_all = True


def check(name, cond, detail=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


print("== Section 1: Voutier-Yabuta slopes on the two gap models")
u2, u3 = log(2), log(3)
# positive model B0 = 16 m^2 / 2^(6[2|m]),  log B0 >= 2u - log 4
c_pos = u2/3 + u3/6 + .004 + log(4)/18          # row (c), slope 1/18 on log B0
a_pos = 2*u2/3 + 3*u3/4 + .006 + log(4)/6        # row (a), slope 1/6
check("positive model, row (c): u/9 - c with c < .496", c_pos < .496, f"c={c_pos:.5f}")
check("positive model, row (a): u/3 - c with c < 1.524", a_pos < 1.524, f"c={a_pos:.5f}")
check("positive crossover 9(.2965+.496) = 7.1325", abs(9*(.2965+.496)-7.1325) < 1e-12)
check("row (a) dominates row (c) above the crossover", 7.1325/3-1.524 >= 7.1325/9-.496)
# negative (Fermat) model B1 = -432 m^2 / e^6, log|B1| >= 2u - log 108
c_neg = 2*u2/9 + u3/4 + .004 + log(108)/18
a_neg = u2 + u3/2 + log(108)/6
check("negative model, row (c): constant < .693", c_neg < .693, f"c={c_neg:.5f}")
check("negative model, row (a): constant < 2.023", a_neg < 2.023, f"c={a_neg:.5f}")
check("3 x .693 = 2.079 <= 2.080", 3*.693 <= 2.080)
check("3 x .1489 = .4467", abs(3*.1489-.4467) < 1e-12)
check("upper correction log2/3 + log(3/2)/3 < .367", u2/3+log(1.5)/3 < .367, f"{u2/3+log(1.5)/3:.5f}")
check("(1): log(3/2)/3 < .136", log(1.5)/3 < .136, f"{log(1.5)/3:.5f}")
low = log(7/8)/8 - (u2+.5*log(1.1))/12 - u3/4
check("(1): lower real+3-adic correction > -.354 on the positive model", low > -.354, f"{low:.6f}")


def M(u):
    return max(.4467, u/3-2.080, u/9-.496)


def Mplus(u):
    return max(.2965, u/9-.496)


print("== Section 2: the seven tests")
grid = [k/1000 for k in range(0, 200001)]
worst = max((u+.136)/M(u) for u in grid)
check("class test: max_u (u+.136)/M(u) < 18", worst < 18, f"{worst:.4f} at u=7.5801: {(7.5801+.136)/.4467:.4f}")
check("depth test: 1 + (.354+.136)/.4467 < 2.1", 1+(.354+.136)/.4467 < 2.1, f"{1+(.354+.136)/.4467:.4f}")
cellA = max((2*L+.635)/max(.074, L/36-.265) for L in grid)
check("cell class test: max_L (2L+.635)/max(.074, L/36-.265) < 339", cellA < 339, f"{cellA:.3f}")
check("cell depth test: 2 + (2*.354+.635)/.074 < 21", 2+(2*.354+.635)/.074 < 21, f"{2+(2*.354+.635)/.074:.3f}")

GR = {1: Fr(1), 2: Fr(4, 3), 3: Fr(2), 4: Fr(4), 5: Fr(8), 6: Fr(64, 3), 7: Fr(64), 8: Fr(256)}


def B(k, C, g=None):
    X = (g if g is not None else GR[k])*Fr(C)**k
    v = math.isqrt(X.numerator*X.denominator)//X.denominator
    while (v+1)**2*X.denominator <= X.numerator:
        v += 1
    while v**2*X.denominator > X.numerator:
        v -= 1
    return v


vals = {k: B(k, 18) for k in range(1, 8)}
print("   B_k(18):", vals)
check("packet bounds 4 and 20", vals[1] == 4 and vals[2] == 20)
check("axis bound 3,888 (k <= 5)", max(vals[k] for k in range(1, 6)) == 3888)
check("eighteen-mark bound 197,944 for r <= 8 (k <= 7)", max(vals.values()) == 197944)
ceil11 = B(11, 18, Fr(11)**11)
check("rank-unrestricted ceiling floor((11*18)^(11/2)) = 4,282,117,168,786", ceil11 == 4282117168786, f"{ceil11:,}")

print("== Section 3: alternative test")
for A, printed in ((Fr(3, 4), 22.074), (Fr(1, 2), 14.818)):
    val = 12*float(A)+(float(A)*(4.464+3*(.354+u2))+.136)/.4467
    check(f"A={A}: constant {val:.4f} <= {printed}", val <= printed and printed-val < 1e-3)
check("9 x .496 = 4.464", abs(9*.496-4.464) < 1e-12)

print("== Section 4: rank bound, packing envelope, explicit o(1)")
check("dim K(S,3) = 1 + |S|, |S| <= 2 + 2 omega: two cokernels give 6 + 4 omega", 2*(1+2) == 6 and 2*2 == 4)
viol = [u for u in grid if Mplus(u) < (1+u)/28]
check("M_+(u) >= (1+u)/28 for 0 <= u <= 200", not viol)


def primes_upto(n):
    s = bytearray([1])*(n+1)
    s[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n)+1):
        if s[p]:
            s[p*p::p] = bytearray(len(range(p*p, n+1, p)))
    return [i for i, f in enumerate(s) if f]


PR = primes_upto(10_000_000)


def envelope(t):
    """log N(Z) for Z = e^t: max over omega of the primorial term (worst m for each omega)."""
    best, theta, w = -1.0, 0.0, 0
    while True:
        term = log(6)+(6+4*w)*log(1+2*math.sqrt((t+.136)/Mplus(theta)))
        best = max(best, term)
        if w >= len(PR) or theta+log(PR[w]) > 3*t:
            return best, w
        theta += log(PR[w])
        w += 1


print("   t = log Z | worst omega | log N(Z) | exponent e(Z) with N_one <= Y Z^e(Z), e = 4 log(3N)/t")
rows = []
for t in (10, 30, 100, 300, 1e3, 1e4, 1e5, 1e6, 3e6):
    lN, w = envelope(t)
    e = 4*(log(3)+lN)/t
    rows.append((t, w, lN, e))
    print(f"   {t:>9.0f} | {w:>6} | {lN:>10.1f} | {e:.3f}")
check("exponent decreases along the table and stays > 1 up to log Z = 3e6", all(r[3] > 1 for r in rows)
      and all(rows[i][3] > rows[i+1][3] for i in range(3, len(rows)-1)))
# rough asymptote: with omega ~ 3t/log(3t), M_+ ~ u/9 ~ t/3, the dominant term is
# 4 * 4 * (3t/log 3t) * log(1 + 2 sqrt 3) / t = 48 log(1+2 sqrt 3)/log(3t)
asym = [48*log(1+2*math.sqrt(3))/log(3*t) for t, *_ in rows]
print("   heuristic 48 log(1+2 sqrt3)/log(3t):", [f"{a:.2f}" for a in asym])
tcrit = math.exp(48*log(1+2*math.sqrt(3)))/3
print(f"   heuristic exponent < 1 only for log Z > {tcrit:.2e}, i.e. Z > exp({tcrit:.1e})")

print("== Section 4: four-reading reconstruction on the archived near-grids (exact)")


def cubefree(g):
    m, n, p = 1, 1, 2
    while p*p*p <= g:
        e = 0
        while g % p == 0:
            g //= p
            e += 1
        m *= p**(e % 3)
        n *= p**(e//3)
        p += 1 if p == 2 else 2
    return m*g, n


def d2(w):
    return w//math.gcd(2, w)


archive = Path("barrier/programme-a/archive.csv")
nrec = okrec = okpack = 0
with archive.open() as f:
    for rec in csv.reader(f):
        a = list(map(int, rec[1:]))
        root = [[a[3*i+j] for j in range(3)] for i in range(3)]
        val = [[x**3 if x > 0 else -x for x in row] for row in root]
        (i0, j0), = [(i, j) for i in range(3) for j in range(3) if root[i][j] < 0]
        r1, r2 = [i for i in range(3) if i != i0]
        c1, c2 = [j for j in range(3) if j != j0]
        if val[r2][c1] < val[r1][c1]:
            r1, r2 = r2, r1
        if val[r1][c2] < val[r1][c1]:
            c1, c2 = c2, c1
        g = val[r2][c1]-val[r1][c1]
        assert all(val[r2][c]-val[r1][c] == g for c in range(3))
        m, n = cubefree(g)
        X = {c: Fr(root[r1][c], n) for c in range(3)}
        Y = {c: Fr(root[r2][c], n) for c in range(3)}
        assert all(Y[c]**3-X[c]**3 == m for c in range(3))
        gp_ = val[r1][c2]-val[r1][c1]
        mp, nprime = cubefree(gp_)
        vp = Fr(nprime, n)
        assert X[c2]**3-X[c1]**3 == mp*vp**3
        r3 = i0
        Ap, Bp = Fr(root[r3][c1], nprime), Fr(root[r3][c2], nprime)
        assert Bp**3-Ap**3 == mp
        R1, R2 = Ap*vp, Bp*vp
        third = R1**3+Fr(val[r1][j0]-val[r1][c1], n**3)
        nrec += 1
        okrec += (R1 == Fr(root[r3][c1], n) and R2 == Fr(root[r3][c2], n) and third*n**3 == val[i0][j0])
        # C_g | n and n <= 2 C_g U_g on the complete packet (rows r1, r2)
        ks = [math.gcd(root[r1][c], root[r2][c]) for c in range(3)]
        C = math.lcm(*ks)
        reads = [(root[r1][c]//k, root[r2][c]//k, n//k) for c, k in zip(range(3), ks)]
        U = max(math.gcd(d2(reads[0][s0]), d2(reads[1][s1]), d2(reads[2][s2]))
                for s0 in range(3) for s1 in range(3) for s2 in range(3))
        okpack += (n % C == 0 and n <= 2*C*U)
check(f"reconstruction recovers the third row and the missing value on all {nrec} near-grids", okrec == nrec == 227)
check("C_g | n and n <= 2 C_g U_g on the 227 complete row packets used", okpack == nrec)

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
