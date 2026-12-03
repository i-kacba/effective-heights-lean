"""Referee replay for Programme B, Part V: direct search for opposite cell marks, planar label
counts behind the small-ratio exclusions, and the constants of sections 2 and 4.

Pure Python 3 (standard library). Run from the repository root:
    nice -n 19 python3 -B reviews/programme-b/part5_check.py
"""
import math
from fractions import Fraction as Fr

log = math.log
ok_all = True


def check(name, cond, detail=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


print("== Claim 1: direct search for opposite axial marks on cube rows")
# Two cells A, B in one additive row, other rows shifted by r, s.  By the ordinate identity
# (re-derived from the definitions in part5_check.gp, section A) the marks are opposite iff r*s = A*B.
# Search all signed integer roots |alpha|,|beta|,|gamma|,|delta| <= N with A = alpha^3, B = beta^3,
# A + r = gamma^3, B + s = delta^3 (four entries of the grid), r, s != 0, for r*s == A*B.
N = 150
cubes = [k for k in range(-N, N+1) if k != 0]
left = {}
for al in cubes:
    for ga in cubes:
        r = ga**3 - al**3
        if r:
            left.setdefault(Fr(r, al**3), []).append((al, ga))
hits = []
for be in cubes:
    for de in cubes:
        s = de**3 - be**3
        if s:
            key = Fr(be**3, s)          # r*s = A*B  <=>  r/A = B/s
            if key in left:
                hits += [(al, be, ga, de) for al, ga in left[key]]
check(f"no signed integer cube configuration with r*s = A*B (all roots up to {N} in absolute value)", not hits,
      f"{len(left)} distinct ratios r/A tested against {len(cubes)**2} pairs (beta, delta)")
# the same with B + s replaced by any rational cube: (B+s)/(A+r) = B/r must be a cube iff r is a cube
viol = 0
for al in range(1, 60):
    for ga in range(1, 60):
        r = ga**3 - al**3
        if r == 0:
            continue
        rr = abs(r)
        c = round(rr ** (1/3))
        if any((c+e)**3 == rr for e in (-1, 0, 1)):
            viol += 1
check("gamma^3 - alpha^3 is never a nonzero cube for 1 <= alpha, gamma < 60 (Fermat, n = 3)", viol == 0)

print("== Small-ratio sectors: unoriented planar lattice vectors below squared length 4, 3, 2")
# basis (1,0),(a,b), 0 <= a <= 1/2, b^2 >= 1 - a^2, minimum one; count vectors up to sign
worst = {4: 0, 3: 0, 2: 0}
steps = 400
for ia in range(0, steps+1):
    a = 0.5*ia/steps
    bmin = math.sqrt(1-a*a)
    for ib in range(0, 201):
        b = bmin + ib*0.01
        for lim in (4, 3, 2):
            cnt = 0
            for n in range(0, 4):
                for m in range(-4, 5):
                    if n == 0 and m <= 0:
                        continue
                    q = (m+n*a)**2 + (n*b)**2
                    if q < lim - 1e-12:
                        cnt += 1
            worst[lim] = max(worst[lim], cnt)
check("at most 6, 4, 3 unoriented vectors of squared length < 4, < 3, < 2 (grid over reduced bases)",
      worst == {4: 6, 3: 4, 2: 3}, str(worst))

print("== Section 2: constants")
g2 = 2/math.sqrt(3)
c2 = 5*g2
check("c_2 = 5 gamma_2 < 6, 8 c_2 < 48", c2 < 6 and 8*c2 < 48, f"{c2:.4f}")
check("K_2 + K_3 <= 13 mu + .708 (4 + 9 = 13, 2*.354 = .708)", 4+9 == 13 and abs(2*.354-.708) < 1e-12)
q800 = 330+(10*(1.944+1.416)+.635)/.074
check("nonextreme: 330 + [10(1.944+1.416)+.635]/.074 < 800", q800 < 800, f"{q800:.2f}")
ext = (30/7)*(1+(log(48)+.522+1.04+log(800))/.074)+.635/.074
check("extreme real case at r = 2: RHS(800) < 800, slope (30/7)/(.074 Q) < 1", ext < 800 and (30/7)/(.074*800) < 1, f"{ext:.1f}")
check("log H < 20 branch: 20.635/.074 < 800", 20.635/.074 < 800)
check("basis floor(2*800/sqrt3) = 923", math.floor(2*800/math.sqrt(3)) == 923)
q18 = 70+(20.075+120*log(g2*18000))/.074
check("test (3): 70 + (20.075 + 120 log(gamma_2 Q))/.074 < 18000 at Q = 18000", q18 < 18000 and 120/(.074*18000) < 1, f"{q18:.0f}")
q18b = 790+(27.155+120*log(g2*18000))/.074
check("reduction test: 790 + (27.155 + 120 log(gamma_2 Q))/.074 < 18000", q18b < 18000, f"{q18b:.0f}")
check("B <= 6 log(gamma_2 Q) gives S <= 12 log(...); 10*12 = 120; 10*(7+72) = 790; 10*(1.944+.708)+.635 = 27.155",
      abs(10*(1.944+.708)+.635-27.155) < 1e-9 and 10*(7+72) == 790)
check("basis floor(2*18000/sqrt3) = 20784", math.floor(2*18000/math.sqrt(3)) == 20784)
check("#E(F_5) = 6 for every y^2 = x^3 + c, c != 0 mod 5",
      all(1+sum(1 for x in range(5) for y in range(5) if (y*y-x**3-c) % 5 == 0) == 6 for c in range(1, 5)))

print("== Section 3: (6) and section 4: (7)")
check("(sqrt 87 + 2/3)^2 < 100", (math.sqrt(87)+2/3)**2 < 100, f"{(math.sqrt(87)+2/3)**2:.2f}")
q62 = 8+(8*.354+2*log(2)/3+.635)/.074
check("sum q_R <= 4 mu gives Q < 62", q62 < 62, f"{q62:.2f}")
viol = 0
for H in range(1, 40):
    for a in range(1, H+1):
        for b in range(1, H+1):
            for c in range(1, H+1):
                if max(a, b, c) == H and abs((a**3-b**3-c**3)**2-4*(b*c)**3) > 3*H**6:
                    viol += 1
check("|D| <= 3 H^6 on all positive triples with H < 40 (used for S <= 2 log z + log(3)/6 - L/6 - F)", viol == 0)

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
