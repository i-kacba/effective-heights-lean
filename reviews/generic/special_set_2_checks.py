#!/usr/bin/env python3
"""Referee checks for exotic/generic/SPECIAL-SET-2.md (the eight-line degree test).

Pure standard library, exact rational arithmetic. Written from the definitions,
independently of the note: nothing is imported from the note's folder.

  python3 special_set_2_checks.py > special_set_2_checks.out

Checks
  1. the five + three meridian images in F_3^3: total, rank, distinct directions,
     independence of the two inertia vectors at every crossing of the blown-up
     arrangement (crossings read off from the intersection form, not assumed);
  2. K_Y, K_Y^2 and e(Y) by stratification, and an independent cross-check of
     e(Y) through Pardini's eigensheaf formula for chi(O_Y) plus Noether;
  3. the alpha optimisation in Sabatino, Thm 1.1(i), with D = 0;
  4. the passage from K_Y.C to the plane degree.
"""
from fractions import Fraction as Fr
from itertools import product, combinations

P = 3

# ---------------------------------------------------------------- 1. meridians
# Branch components on Bl_O P^2.  Classes as (x, y) meaning x*L + y*E,
# with L^2 = 1, E^2 = -1, L.E = 0.  Lines 0,1,2 pass through the triple point O.
comps = {}
for i in range(3):
    comps[f"T{i}"] = (1, -1)          # strict transform of a triple line: L - E
for i in range(5):
    comps[f"R{i}"] = (1, 0)           # the five other lines: L
comps["E"] = (0, 1)                   # exceptional curve


def dot(a, b):
    return a[0] * b[0] - a[1] * b[1]


basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
rest = [(-1, -1, 0), (1, 0, 1), (0, 1, 1), (1, 0, -1), (1, -1, 1)]
vec = {}
for i in range(3):
    vec[f"T{i}"] = tuple(c % P for c in basis[i])
for i in range(5):
    vec[f"R{i}"] = tuple(c % P for c in rest[i])
# The meridian of E is the sum of the meridians of the lines through O
# (valuation of l_i/l_0 along E is mult_O(l_i) - mult_O(l_0)).
vec["E"] = tuple(sum(vec[f"T{i}"][k] for i in range(3)) % P for k in range(3))


def proj(v):
    v = [c % P for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, P)
            return tuple((x * inv) % P for x in v)
    return None


def rank_mod3(rows):
    rows = [list(r) for r in rows]
    r = 0
    ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % P), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], -1, P)
        rows[r] = [(x * inv) % P for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % P:
                f = rows[i][c]
                rows[i] = [(a - f * b) % P for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


lines = [k for k in comps if k != "E"]
total = tuple(sum(vec[k][j] for k in lines) % P for j in range(3))
print("1. Meridian quotient")
print("   images of the 8 line meridians:", [vec[k] for k in lines])
print("   total of the 8 line images mod 3:", total, "(must be (0,0,0))")
print("   rank of the 8 images over F_3:", rank_mod3([vec[k] for k in lines]),
      "-> cover degree", P ** rank_mod3([vec[k] for k in lines]))
print("   meridian image of E:", vec["E"])
dirs = {k: proj(vec[k]) for k in comps}
print("   all 9 inertia vectors nonzero:", all(d is not None for d in dirs.values()))
print("   number of distinct projective directions among the 9:",
      len(set(dirs.values())))

crossings = []
for a, b in combinations(comps, 2):
    m = dot(comps[a], comps[b])
    assert m in (0, 1), (a, b, m)
    if m == 1:
        crossings.append((a, b))
ok = all(rank_mod3([vec[a], vec[b]]) == 2 for a, b in crossings)
n_E = sum(1 for a, b in crossings if "E" in (a, b))
print(f"   crossings: {len(crossings)} ({len(crossings) - n_E} line pairs, "
      f"{n_E} on E); inertia independent at every crossing: {ok}")
B = (sum(c[0] for c in comps.values()), sum(c[1] for c in comps.values()))
print("   class of B = %dL %+dE" % B, "; B.B =", dot(B, B),
      "; components:", len(comps))

# Sanity: total crossings = sum_{i<j} D_i.D_j, and B^2 = sum D_i^2 + 2 #nodes.
assert dot(B, B) == sum(dot(c, c) for c in comps.values()) + 2 * len(crossings)

# ------------------------------------------------------- 2. invariants of Y
N = P ** 3
K_bl = (-3, 1)
KY_down = (Fr(K_bl[0]) + Fr(2, 3) * B[0], Fr(K_bl[1]) + Fr(2, 3) * B[1])
KY2 = N * dot(KY_down, KY_down)
print("\n2. Invariants of Y (degree %d)" % N)
print("   K_Y = p^*(%sL %+sE)" % (KY_down[0], KY_down[1]), " K_Y^2 =", KY2)
# ampleness of aL - bE on Bl_O P^2: a > b > 0
a, b = KY_down[0], -KY_down[1]
print("   (7L-E)/3 ample (a > b > 0):", a > b > 0)

e_bl = 4
e_D = {k: 2 for k in comps}                      # all components rational, smooth
n_on = {k: sum(1 for c in crossings if k in c) for k in comps}
e_open = e_bl - (sum(e_D.values()) - len(crossings))
e_smoothB = sum(e_D[k] - n_on[k] for k in comps)
eY = N * e_open + (N // 3) * e_smoothB + (N // 9) * len(crossings)
print("   e(Bl - B) =", e_open, " e(B - nodes) =", e_smoothB, " nodes =",
      len(crossings))
print("   e(Y) by stratification =", eY,
      "; note's formula 27(4 - 9*4/3 + 28*4/9) =", 27 * (4 - Fr(9 * 4, 3) + Fr(28 * 4, 9)))

# Pardini: p_* O_Y = sum over characters chi of L_chi^{-1}, with
# L_chi = sum_i (a_{chi,i}/3) D_i, a_{chi,i} = chi(inertia generator of D_i) in {0,1,2}.
chiO = Fr(0)
for chi in product(range(P), repeat=3):
    Lx = Fr(0)
    Ly = Fr(0)
    for k, cls in comps.items():
        ai = sum(c * v for c, v in zip(chi, vec[k])) % P
        Lx += Fr(ai, 3) * cls[0]
        Ly += Fr(ai, 3) * cls[1]
    assert Lx.denominator == 1 and Ly.denominator == 1, "L_chi not integral"
    Lc = (Lx, Ly)
    # chi(O(-L)) = chi(O) + ((-L).(-L - K))/2 = 1 + (L^2 + L.K)/2 on a rational surface
    chiO += 1 + (dot(Lc, Lc) + dot(Lc, K_bl)) / 2
print("   Pardini chi(O_Y) =", chiO, "; Noether 12 chi - K^2 =", 12 * chiO - KY2,
      "(must equal e(Y))")
print("   3e - K^2 =", 3 * eY - KY2, "; K^2 - e =", KY2 - eY,
      "; signature (K^2 - 2e)/3 =", Fr(KY2 - 2 * eY, 3))

# ------------------------------------------------------- 3. Sabatino step
# Thm 1.1(i), D = 0, e_C = e(normalisation) = 2 - 2g, k = K.C:
# a^2/2 (C^2 + 3k + 3 e_C) - 2a (k + 3/2 e_C) + 3e - K^2 >= 0 for all a in [0,1].
c0 = 3 * eY - KY2


def worst(k, eC):
    """Minimum over a in [0,1] of the left side, with C^2 at its Hodge-index maximum."""
    C2 = Fr(k * k, KY2)
    A = C2 + 3 * k + 3 * eC
    Bc = 2 * (k + Fr(3, 2) * eC)
    # quadratic A/2 a^2 - Bc a + c0, A > 0 here
    a_star = Bc / A
    a_star = min(max(a_star, Fr(0)), Fr(1))
    return A / 2 * a_star ** 2 - Bc * a_star + c0, a_star


print("\n3. Sabatino Thm 1.1(i) with D = 0, Hodge index C^2 <= k^2/K^2")
for g, eC in ((1, 0), (0, 2)):
    kmax = max(k for k in range(1, 5000) if worst(k, eC)[0] >= 0)
    assert all(worst(k, eC)[0] >= 0 for k in range(1, kmax + 1))
    print(f"   g={g}: largest k = K.C with nonnegative minimum: {kmax}"
          f"  (value at kmax: {worst(kmax, eC)[0]}, at kmax+1: {float(worst(kmax + 1, eC)[0]):.4f})")
# The note's alpha for g = 1 and its range
alpha_ok = all(0 < Fr(2 * k) / (Fr(k * k, KY2) + 3 * k) <= 1 for k in range(1, 5000))
print("   note's alpha = 2k/(k^2/144 + 3k) lies in (0,1] for k = 1..4999:", alpha_ok)
print("   genus-0 extra term 3e_C(a^2/2 - a) <= 0 on [0,1]:",
      all(6 * (Fr(t, 100) ** 2 / 2 - Fr(t, 100)) <= 0 for t in range(101)))
sigma = Fr(eY, KY2)
print("   Sabatino Prop. 5.1 root for gamma = 0: x <= (3s-1)/(1-s) =",
      (3 * sigma - 1) / (1 - sigma), "-> k <=", (3 * sigma - 1) / (1 - sigma) * KY2)

# ------------------------------------------------------- 4. plane degree
# 3 K_Y = p^*(7L - E) = p^*(6L) + p^*(L - E); L - E is a base-point-free pencil.
print("\n4. Plane degree")
print("   3*(7/3, -1/3) = 6*(1,0) + (1,-1):",
      (3 * KY_down[0], 3 * KY_down[1]) == (6 + 1, 0 - 1))
print("   (L-E)^2 =", dot((1, -1), (1, -1)), " (L-E).L =", dot((1, -1), (1, 0)),
      " (L-E).E =", dot((1, -1), (0, 1)))
print("   plane degree <= p^*L.C <= k/2 <= 1296/2 =", 1296 // 2,
      "(genus 0: <=", 1274 // 2, ")")
