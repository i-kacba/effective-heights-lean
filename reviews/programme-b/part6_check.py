"""Referee replay for Programme B, Part VI: an independent enumeration of the congruence cuts on six
labels (all six transversals, both axes) and the constants of sections 2, 3, 5 and 6.

Pure Python 3 (standard library). Run from the repository root:
    nice -n 19 python3 -B reviews/programme-b/part6_check.py
"""
import math
from fractions import Fraction as Fr
from itertools import permutations, product, combinations

log = math.log
ok_all = True


def check(name, cond, detail=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


print("== Section 2: cuts on six labels (rows R0,R1,R2 = labels 0..2, columns C0,C1,C2 = labels 3..5)")
# Third independent method: every map of the six labels to six colours, canonicalised as a set of blocks.
parts = set()
for colouring in product(range(6), repeat=6):
    blocks = {}
    for lab, col in enumerate(colouring):
        blocks.setdefault(col, set()).add(lab)
    parts.add(frozenset(frozenset(b) for b in blocks.values()))
check("number of set partitions of six labels is the Bell number 203", len(parts) == 203)


def together(part, a, b):
    return any(a in blk and b in blk for blk in part)


def weights(part, tau, axis):
    """K (as 2K), individual hits D and complete packets m on the prescribed axis."""
    u = [[1 if together(part, i, 3 + j) else 0 for j in range(3)] for i in range(3)]
    arms = [[sum(u[i][l] for l in range(3) if l != j) + sum(u[l][j] for l in range(3) if l != i)
             for j in range(3)] for i in range(3)]
    g = []
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        g.append(u[j][tau[k]] + u[k][tau[j]])
    twiceK = max(max(r) for r in arms) - 2 * min(g)
    # readings of a gap between two labels of one colour, read at each label of the other colour
    same = [0, 1, 2] if axis == "row" else [3, 4, 5]
    other = [3, 4, 5] if axis == "row" else [0, 1, 2]
    hits, full = 0, 0
    for a, b in combinations(same, 2):
        h = [sum((together(part, a, b), together(part, b, z), together(part, a, z))) == 1 for z in other]
        hits += sum(h)
        full += all(h)
    return twiceK, hits, full


ratioD, ratioM, kmax, kmin = Fr(0), Fr(0), 0, 10
blind = {"row": set(), "col": set()}
for part in parts:
    for tau in permutations(range(3)):
        for axis in ("row", "col"):
            tk, D, m = weights(part, tau, axis)
            kmax, kmin = max(kmax, tk), min(kmin, tk)
            if tk > 0:
                ratioD = max(ratioD, Fr(tk, 2 * D)) if D else Fr(10**9)
                if m:
                    ratioM = max(ratioM, Fr(tk, 2 * m))
                else:
                    shape = sorted((sum(1 for x in blk if x < 3), sum(1 for x in blk if x >= 3)) for blk in part)
                    if axis == "col":
                        shape = sorted((c, r) for r, c in shape)    # transpose back to the row convention
                    blind[axis].add(".".join(f"{r}{c}" for r, c in shape))
expected = set("""01.01.10.10.11 01.01.10.21 01.01.31 01.10.10.12 01.10.11.11 01.10.22
                  01.11.21 01.32 02.10.10.11 02.10.21 02.31 11.11.11""".split())
check("0 <= K <= 2 on every cut and transversal", kmin >= 0 and kmax <= 4, f"2K in [{kmin}, {kmax}]")
check("max K / D = 1/4 (K <= D/4), with D the individual hits on the prescribed axis", ratioD == Fr(1, 4), str(ratioD))
check("max K / m = 3/2 when m > 0", ratioM == Fr(3, 2), str(ratioM))
check("cuts with K > 0 and no complete packet hit: exactly the twelve listed shapes (row axis, all six transversals)",
      blind["row"] == expected, f"{len(blind['row'])} shapes")
check("the transposed list for column gaps is the same twelve shapes after transposition", blind["col"] == expected)

print("== Section 2: (8) constants")
check("three dyadic losses (3/2 each) plus the one in (5): 1 + 3*(3/2) = 11/2", 1 + 3 * Fr(3, 2) == Fr(11, 2))
check("S - J <= (3/2) * 3 max log W and J <= S/2 give max log W >= S/9", Fr(1, 2) / (Fr(3, 2) * 3) == Fr(1, 9))
check("27 global flex choices: log U >= log W / 27, so S/243", 9 * 27 == 243)

print("== Section 3: (9)")
g2 = 2 / math.sqrt(3)
Q = 500_000
L1 = log(4 * (g2 * Q) ** 2)
rhs9 = 5830 + (34.235 + 1080 * L1) / .074
check("K_12 <= 144 mu + .354 and 4 K_12 = 576 mu + 1.416", 12 ** 2 == 144 and abs(4 * .354 - 1.416) < 1e-12)
check("10*(6+1+576) = 5830; 10*(1.59+.354+1.416)+.635 = 34.235",
      10 * (6 + 1 + 576) == 5830 and abs(10 * (1.59 + .354 + 1.416) + .635 - 34.235) < 1e-9)
check("log(4 (gamma_2 Q)^2) < 29 at Q = 500,000 and RHS(500,000) < 500,000, slope < 1",
      L1 < 29 and rhs9 < Q and 2160 / (.074 * Q) < 1, f"log = {L1:.3f}, RHS = {rhs9:.0f}")
check("basis floor(gamma_2 * 500,000) = 577,350", math.floor(g2 * Q) == 577350)
check("54 = 6 transversals x 3 centres x 3 phases", 6 * 3 * 3 == 54)
check("#E(F_11) = 12 for every y^2 = x^3 + c, c != 0 mod 11",
      all(1 + sum(1 for x in range(11) for y in range(11) if (y * y - x ** 3 - c) % 11 == 0) == 12 for c in range(1, 11)))

print("== Section 5: (12d)")
check("coefficient bound: 6 * gamma_2 * 16 < 112 and 6 sqrt(16 Q) <= 112 Q for Q >= 1",
      6 * g2 * 16 < 112 and all(6 * math.sqrt(16 * q) <= 112 * q for q in (1, 2, 10, 1000)), f"{6 * g2 * 16:.2f}")

print("== Section 6: covering of the complement of (13)")
L2, L3 = log(g2 * Q), log(112 * Q)
rhs13 = 6090 + (48.395 + 1080 * 29 + 120 * 14 + 180 * 18) / .074
check("logs at Q = 500,000: log(4(g2 Q)^2) < 29, log(g2 Q) < 14, log(112 Q) < 18", L1 < 29 and L2 < 14 and L3 < 18,
      f"{L1:.2f}, {L2:.2f}, {L3:.2f}")
check("602 = 576 + 26; 6090 = 10*(7+602); 48.395 = 10*(1.944+2.832)+.635",
      576 + 26 == 602 and 10 * (7 + 602) == 6090 and abs(10 * (1.944 + 2.832) + .635 - 48.395) < 1e-9)
check("18 equal pairs x (1/2) log(112 Q) = 9 log(112 Q), doubled to 18 in S <= 2 C_fin", 18 * Fr(1, 2) == 9)
check("(13) covering at Q = 500,000: RHS < 500,000 and slope < 1", rhs13 < Q and (2160 + 120 + 180) / (.074 * Q) < 1, f"{rhs13:.0f}")
p2 = 70 + 60 * 1800 + (20.075 + 15.9 * 1800) / .074
check("S <= 1800 T: Part II (5) with A = 1800 gives Q < 500,000", p2 < Q, f"{p2:.0f}")
check("C_delta = max(500,000, 339 * 4096) = 1,388,544 at delta = 1/4096", max(Q, 339 * 4096) == 1388544)

print("== Section 6: lower bound on the direct catalogue")
worst = max((j + 1) * math.comb(j + 1, 2) + j for j in range(2, 9))
check("at most (j+1)C(j+1,2) + j excluded choices with j <= 8 existing vectors: below 400", worst < 400, str(worst))
check("(499^2 - 400)^7 > 10^37 and 2*499^2 < 500,000", (499 ** 2 - 400) ** 7 > 10 ** 37 and 2 * 499 ** 2 < Q,
      f"{(499 ** 2 - 400) ** 7:.3e}")

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
