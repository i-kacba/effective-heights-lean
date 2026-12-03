# Referee report on `exotic/generic/SPECIAL-SET-2.md` (the eight-line degree test)

## Verdict

**Correct as stated. No significant issues found.** I checked every step: the meridian quotient, smoothness, the invariants of `Y`, the exact statement and hypotheses of Sabatino's theorem (read in the arXiv source), the optimisation in `α`, and the passage to the plane degree. All of them hold. The note claims nothing beyond what it proves. Its main hypothesis, "meeting the physical chart", is never used, so the proved statement is in fact slightly stronger than the one written. The bound rests on one external theorem: Sabatino, *Publ. RIMS* 58 (2022) 817–853, Thm 1.1(i). With empty boundary this is Miyaoka's orbibundle inequality (*Publ. RIMS* 44 (2008) 403–417, Thm 1.3). I checked that theorem's statement and hypotheses, not its proof.

## (a) Clear defects

None found.

## (b) Tentative concerns

None that affect the claim. The only step I had to fill in myself is a matter of exposition. See remark 1 below.

## (c) Optional remarks

1. **The nine-form root surface versus the eight-line cover.** The note works with "the geometric projective cube-root cover" of the eight distinct lines. On the plane, however, the root surface is cut out by nine cell forms with one proportional pair `l_f = κ l_e` (nine nonzero forms on eight lines force exactly one such pair). Then `c_f = κ^{1/3} ζ^j c_e`. So the root surface is a union of three components, each isomorphic to the eight-line cover. A low-genus root curve therefore lies on a copy of that cover. Its map to `Y` is nonconstant, because the value map is finite. By Riemann–Hurwitz, the normalization of its image in `Y` has genus at most that of the curve. One sentence saying this would close the only implicit step.
2. **The chart hypothesis is unused.** The argument bounds `K_Y·C` for every curve of geometric genus at most one on `Y`. Hence it applies to every such curve on the root surface over the plane, whether or not it meets the physical chart. A linear value image gives degree 1 trivially.
3. **Range of `α`.** The chosen `α = 2k/(k²/144+3k)` lies in `(0,1]` because `k²/144 + k ≥ 0`. A short clause could say so.
4. **Citation.** Add the journal reference (*Publ. RIMS* 58 (2022), no. 4, 817–853) and Miyaoka's original theorem. The README row calls the tool "a logarithmic Miyaoka–Yau-type inequality". With empty boundary it is Miyaoka's orbibundle inequality for `(Y, αC)`. "Miyaoka's orbibundle inequality, in Sabatino's form" would be more accurate.
5. **Genus zero.** Keeping the genus-zero term instead of dropping it gives `k ≤ 1274`, so the plane degree is at most 637. This is moot on these planes: by the first report no rational curve meets the chamber on a coincident plane.
6. **The choice of quotient is optimal for this method.** Take any smooth `(Z/3)^r` quotient of degree `N = 3^r` branched on all nine curves. It has `K² = 48N/9` and `e = 40N/9`, so the same argument gives `k ≤ 48N` and plane degree `≤ 24N`.
   - `r = 2` is impossible. The five lines away from `O` cross pairwise, so they need five distinct directions, but `P¹(F_3)` has only four.
   - Leaving `E` unbranched is also excluded. It gives `K² = e`, so the method yields no bound.

   Hence 648 is the best this route gives without using more structure of the curve.
7. **Cross-check against Sabatino's own corollary.** Sabatino's Prop. 5.1 with `σ = e/K² = 5/6` and `γ = 0` gives `x = k/K² ≤ (3σ−1)/(1−σ) = 9`, the same `k ≤ 1296`. The closed-form constants of his Thm 1.2(i) would give only about 1895. So deriving the bound directly from Thm 1.1(i), as the note does, is the right route.

## Statement safe to put in the README

> On a value plane whose distinct cell lines are eight lines with a single ordinary triple point and otherwise only double intersections, every geometric root curve of genus at most one meeting the physical chart has value image of plane degree at most 648. In fact the bound holds for every curve of geometric genus at most one on the root surface over such a plane. The proof uses a smooth `(Z/3)^3` Kummer cover `Y` of the blow-up of the triple point. `Y` is branched along nine rational curves of total class `8L − 2E` with 28 nodes. It has ample `K_Y = p^*((7L−E)/3)`, with `K_Y² = 144` and `e(Y) = 120`. Miyaoka's orbibundle inequality, in Sabatino's form (Publ. RIMS 58 (2022), Thm 1.1(i), empty boundary), combined with the Hodge index theorem gives `K_Y·C ≤ 1296`. Nefness of `L − E` then gives plane degree `≤ K_Y·C/2`. This bounds the degrees to which the plane test of the first report must be applied. It asserts no emptiness. Existence of a physical elliptic curve in this family is open.

**Evidence level:** written proof, independently refereed. The combinatorial and numerical inputs are checked exactly by `special_set_2_checks.py`. The proof relies on a published theorem (Sabatino 2022, generalising Miyaoka 2008), whose statement and hypotheses were checked here but whose proof was not re-refereed.

## What was checked, and how

**1. Meridian quotient.** I recomputed the following exactly over `F_3` (script, part 1).
- The eight images are `e1, e2, e3, (−1,−1,0), (1,0,1), (0,1,1), (1,0,−1), (1,−1,1)`. Their total is `(3,0,3) ≡ 0`, so they define a homomorphism on `F_3^8/⟨(1,…,1)⟩`.
- They have rank 3, so the cover is surjective onto `(Z/3)^3` and has degree 27.
- The meridian of `E` maps to `(1,1,1)`. This is the sum of the three triple meridians, because the valuation of `l_i/l_0` along `E` is `mult_O l_i − mult_O l_0`.
- All nine inertia vectors are nonzero, and their nine projective directions are pairwise distinct. So the two inertia vectors are independent at every crossing.
- The crossings are read off from the intersection form on `Bl_O P²`, not assumed:
  - the three strict transforms through `O` are pairwise disjoint;
  - each of them meets `E` once;
  - every other pair of lines meets once.

  This gives 28 nodes, 25 between lines and 3 on `E`, and `B ~ 8L − 2E`. The consistency check `B² = ΣD_i² + 2·#nodes = 60` holds.

Independent inertia at a normal crossing makes the abelian cover étale-locally `{u³ = x, v³ = y}`, which is smooth. Over a smooth point of `B` the model is `{u³ = x}`. So `Y` is smooth and irreducible, being the normalization in a field.

**2. Invariants.** The ramification formula with index 3 along all nine components gives

`K_Y = p^*(K + (2/3)B) = p^*(−3L + E + (2/3)(8L − 2E)) = p^*((7L − E)/3)`

and `K_Y² = 27·48/9 = 144`. The divisor `7L − E` is ample because `7 > 1 > 0`, and the pullback of an ample divisor under a finite map is ample. The Euler number follows from a stratification by number of preimages:
- `e(Bl − B) = 14`, with 27 preimages per point;
- `e(B − nodes) = −38`, with 9 preimages per point;
- 28 nodes, with 3 preimages each.

Hence `e(Y) = 27·14 − 9·38 + 3·28 = 120`, in agreement with the note's formula.

As an independent cross-check I used Pardini's eigensheaf decomposition, `χ(O_Y) = Σ_χ χ(O(−L_χ))` with `L_χ = Σ (a_{χ,i}/3) D_i`. All 27 classes `L_χ` are integral, and the sum is `χ(O_Y) = 22`. Noether's formula then gives `e = 12·22 − 144 = 120`. Also `3e − K² = 216`, `K² − e = 24`, and the signature is `−32`.

**3. Sabatino's theorem.** I read the statement in the arXiv source of 1901.02541. Its numbering puts theorems per section, and `theorem:main` is Thm 1.1. The hypotheses are:
- `X` is a smooth projective surface;
- `D` is a simple normal crossing divisor (empty is allowed);
- `C` is an irreducible curve not contained in `D`, with no condition on its singularities (the paper stresses this);
- `K_X + D` is `Q`-effective;
- `α` is a real number in `[0,1]`.

The conclusion is

`(α²/2)[C² + 3(K+D)·C + 3e_{C∖D}] − 2α[(K+D)·C + (3/2)e_{C∖D}] + 3e_{X∖D} − (K+D)² ≥ 0`.

With `D = 0`, `e_{C∖D}` is the Euler number `2 − 2g` of the normalization. The genus term is `3e_C(α²/2 − α)`, exactly as in the note. It is `≤ 0` on `[0,1]` for `g = 0` and vanishes for `g = 1`, so dropping it is legitimate. The inequality has the direction the note uses. All hypotheses hold for `Y` and any curve on it, since `K_Y` is ample.

The left side increases with `C²` (the coefficient `α²/2` is nonnegative). So the Hodge bound `C² ≤ k²/K_Y² = k²/144` may be substituted. Minimising the resulting quadratic in `α` gives `216 − 2k²/(k²/144 + 3k) ≥ 0`, which is equivalent to `k ≤ 1296`. The script confirms this exactly: the minimum over `α ∈ [0,1]` is 0 at `k = 1296` and negative at `k = 1297`. For `g = 0` the largest admissible value is `k = 1274`. The paper is published in *Publ. RIMS* 58 (2022). A search turned up no erratum.

**4. Plane degree.** Write `3K_Y = p^*(6L) + p^*(L − E)`. The class `L − E` is the base-point-free pencil of lines through `O`, so it is nef, and so is its pullback. Hence `k ≥ 2·p^*L·C`. Next, `p^*L·C = deg(C → p(C)) · L·p(C)`. Here `p(C) ≠ E`, because the value image is a curve. So `L·p(C)` is the degree of the plane image of `p(C)`, which is the value image of the root curve, since the value map factors through `Y → Bl_O P² → P²`. Thus the degree is at most `1296/2 = 648`.

On genus: the normalization of the root curve maps nonconstantly onto the normalization of its image in `Y`, through the rational map from the root surface to `Y`, which extends on a smooth curve. By Riemann–Hurwitz the target has genus at most one.

**5. Scope and the context it uses.** `SPECIAL-SET.md` (§2, "One triple center or two") shows that the residual coincident case has exactly eight distinct lines, one opposite coincidence and one ordinary triple. These are precisely the note's hypotheses. The same report lists the effective degree bound for this family as open. The note supplies that bound and nothing more: no emptiness, no point count, no result off the plane.

The refereed statement 5 of `REVIEW.md`, finiteness for `n ≥ 8` with at most triple points via Bogomolov, is consistent with this. The present cover satisfies `K² − e = 24 > 0` with ample `K`, so no minimal-model repair is needed. The README row's evidence label can move from "unrefereed" to "independently refereed".

## Files and reproduction

- `special_set_2_checks.py`: exact checks for items 1–4. Standard library only, rational arithmetic, written from the definitions without importing anything from the note's folder.
- `special_set_2_checks.out`: its output.

```sh
cd reviews/generic
python3 special_set_2_checks.py > special_set_2_checks.out
```

The statement of Sabatino's Theorem 1.1, Proposition 5.1 and the bibliography entry for Miyaoka (2008) were read from the arXiv e-print of 1901.02541 (latest version, 2021, "to appear in Publ. RIMS"). Download it with `scratch="$(mktemp -d)"` and `curl -sL -o "$scratch/src.gz" https://arxiv.org/e-print/1901.02541`.
