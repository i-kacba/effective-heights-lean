# Referee report on `exotic/generic` (linear sections and function fields of the cube grid)

**Outcome.** No clear defect found. The arithmetic theorem of Section 1 (finiteness on a fixed rational
plane with four concurrent cell lines, at any Mordell–Weil rank) is **correct as stated**. The point
singled out for scrutiny, rationality of the image on the genus-ten curve and twists by cube classes,
holds up: no twist arises. The line lemma's finite certificate was confirmed by a second, independent
program. Sections 2 and 3 are correct; two sentences need small repairs (minimality in Bogomolov's
theorem, and a missing physicality hypothesis in one side remark). Section 4 is correct. Its
interpretation should name the hypothesis that actually fails in characteristic `p`: linear
independence over `K^p`. Separability is not that hypothesis.

Reviewed version: `exotic/generic/REPORT.md` with SHA-256 prefix `95bcbe6e` (this includes the paragraph
"Descent of the direction map", added while this review was running), `check_lines.py` (`5313746b`) and
`check_constructions.py` (`9811c96c`). The reviewer had no part in writing them.

| Claim | Verdict | Level after this review |
|---|---|---|
| 1. Fixed-plane finiteness (four concurrent cell lines) | Correct as stated | Refereed (written proof; exact certificate checked by two independent programs) |
| 1′. Side remarks: no genus ≤ 1 curve meets the chamber; finitely many over the whole plane | First correct; second needs the hypothesis "the plane meets the physical chamber" | Refereed with that repair |
| 2a. General type of physical lines, planes, hyperplanes | Correct | Refereed |
| 2b. Finitely many rational/elliptic curves on planes with ≤ triple points, `n ≥ 8` (or `n = 7`, `t3 ≥ 2`) | Correct with a one-line repair (minimal model) | Refereed with repair |
| 3. Ambient orbifold, discrepancies, coordinate-flat table | Correct | Refereed (table recomputed by a different enumeration) |
| 4. Characteristic-5 grids of unbounded degree, dense union | Correct; wording of the conclusion should be sharpened | Refereed (rebuilt and hand-checked) |

## (a) Clear defects

None found.

## (b) Fixable gaps and their repairs

1. **Bogomolov's hypothesis (Section 2, last paragraph).** Bogomolov's theorem is stated for a *minimal*
   complex projective surface of general type with `c1² > c2`. See Deschamps' exposé, Sém. Bourbaki 519
   (1977/78), and Demailly's survey on hyperbolicity of generic surfaces, Thm 2.1. The smooth Kummer
   model `Y` need not be minimal. Repair (one sentence): each contraction of a (−1)-curve raises
   `c1² − c2` by 2. So the positive value computed on `Y` passes to the minimal model. A curve of geometric
   genus ≤ 1 on `Y` is either contracted (finitely many) or the strict transform of one on the minimal model.
   Cite Bogomolov, *Dokl. Akad. Nauk SSSR* 236 (1977) 1041–1044, or Deschamps, rather than
   Roulleau–Rousseau. Their paper mentions the theorem only in prose and states no hypotheses.
2. **"Only finitely many low-genus image curves lie over the entire concurrent plane"** (Section 1).
   The argument needs the general line through `O` to carry `1 + n − m ≥ 4` zeros. That holds when
   the plane meets the physical chamber (compare the line through `O` and a physical point), but not
   in general: with `n − m ≤ 2` every fibre has genus ≤ 1. Repair: add "if the plane meets the
   physical chamber". This is automatic in the arithmetic application, since a physical rational grid
   on the plane is such a point.
3. **Interpretation of Section 4.** See (c)3 below. The theorem itself needs no change.

## (c) Weak concerns

1. The conjectural paragraph of Section 3 ("contact orders divisible by three at primes of good
   reduction") is stated loosely. It is correct for primitive root grids: the primitive value
   representative has entries `x_e³`, so every cell valuation is ≡ 0 mod 3, and contact orders with the
   wonderful-model boundary are differences of such valuations away from a finite set of primes. It is
   conditional on truncated Vojta in any case, and the report labels it so.
2. The hyperplane statement of Section 1 ("four cell planes through a common line put all physical
   rational points on a finite union of rational planes") is correct. In its most natural instance the
   common line is the zero locus `F_R` of a grid rectangle `R`. The resulting planes then contain `F_R`,
   and on them the four rectangle forms coincide, so the plane theorem cannot be reapplied with that
   centre. This is not an error, since the statement claims only the finite union, but a reader may expect
   an iteration that does not exist.
3. **Section 4 conclusion.** Every rational curve has a birational (hence separable) parametrisation by
   its normalisation, so "separable birational images" adds nothing beyond "rational curves of unbounded
   degree". The real mechanism is the one the report names, `(T+s)^{q+1} = (T+s)^q (T+s)`. All nine cubes
   lie in the `K^p`-span of `1` and `T`, where `K = F̄_p(T)`. The characteristic-`p` analogues of the
   function-field `n`-term abc inequality (Voloch, *Bol. Soc. Bras. Mat.* 16 (1985) 29–39) assume
   linear independence over `K^p`. I recall that hypothesis from the statement but did not retrieve the
   full text. Suggested wording: "a degree bound for rational curves cannot pass to characteristic 5 under
   a separability hypothesis alone; the hypothesis that fails is independence over `K^p`". Also note that
   no characteristic-zero degree bound is proved in the report, so the comparison is with a
   conjectural statement. The phenomenon is expected from Shioda–Katsura (unirationality of Fermat
   varieties whose degree divides `p^a + 1`). The explicit construction is still a clean, correct witness.
   It does not contradict general type: the canonical computation is valid in characteristic 5 (tame
   covers), and density comes from countably many curves, not from a separable dominating family.

## (d) Optional remarks

- The Bogomolov case list omits `n = 6, t3 = 4` (complete quadrilateral), where `(c1² − c2)/N = 2/9 > 0`.
  It occurs only on the 18 "two disjoint edges" flats, which are not physical.
- On the example plane, a search over directions `(A:B)` with `|A|, B ≤ 1500` finds no direction where
  the four north-west values `A+B, A+3B, 2A+B, 2A+3B` are cubes up to one common factor. So no rational
  cube grid lies on that plane with a direction of height ≤ 1500. This is a search, not a proof that the
  plane is empty.
- Precedent for the Bogomolov route in the sister problem: Bruin, Thomas and Várilly-Alvarado,
  *Algebra Number Theory* 16 (2022) 1377–1405, prove the magic-squares-of-squares surface algebraically
  quasi-hyperbolic. Their surface needed explicit symmetric differentials.

## What was checked, and how

**Reruns.** Both author scripts reproduce the reported output. `check_lines.py` finds 12 orbits of
two-ray labelings (11 forced repeats, 1 empty cone) and 190 orbits of three-ray labelings (181 forced
repeats, 9 empty cones). `check_constructions.py` reproduces the flat census, the Gaussian chart and the
`F_25` grids for `q = 5, 125`.

**Independent line-lemma certificate** (`line_lemma_circuits.py`). It uses different unknowns (the six
vertex vectors `P_i, Q_j ∈ R²` instead of the nine `k_e`) and no symmetry reduction: all 18,660 labelings
are tested. Infeasibility is certified by Gordan's alternative: an explicit `λ ≥ 0, λ ≠ 0` with
`Σ λ_e k_e ≡ 0` on the solution space, found by enumerating supports and verified by substitution.
There are 0 survivors. Tally: 18 + 516 labelings without a forced repeat, all certified infeasible;
12 + 264 labelings have positive but forced-equal solutions, so the distinctness test is essential and
not decorative. A human proof covers the two-ray case. The zero set of a nonnegative additive array is a
combinatorial rectangle, so the two label classes are complementary rectangles, hence full rows or
columns. The array of the other label is then constant down those columns, which forces a repeat. The
reduction from complex lines via `Re(z v)` is correct because `u` is real.

**Other recomputations** (`referee_checks.py`, output in `referee_checks.out`):
- The flat census of the `K_{3,3}` arrangement, recomputed from partitions of the six vertices into
  connected blocks, agrees with the report: 9, 18 + 18, 51 + 6 and 24.
- Discrepancies `r − (2m+1)/3` over all flats: negative only at the six `(r, m) = (4, 6)` points (value
  −1/3). `c = 1/18` is admissible with residual 1/2; the leading term of the section count is 25/648 > 0.
- Section 2: `c1²/N` and `c2/N` for every `(n, t3)` with `n ≤ 9`. They agree with Hirzebruch's formula
  for `c2` and with the complete-intersection cases `n = 4, 5, 6`.
- The `c`-estimates: `c = 1/9` gives `(5n−27)/9`; `c = 2/15` is admissible exactly when `m ≤ 5` at points
  and `m ≤ 3` on lines, with residual `(8n−60)/15`. For `K_4 − e`, `B = (H − E1 − E2)/3`, where the
  joining line is a cell line with self-intersection −1.
- The example plane: entries `(7,11,69;12,16,74;33,37,95)`; four distinct pencil members at `[0:0:1]`.
- `F_25`: the grids were rebuilt by polynomial multiplication and compared with the closed form
  `T^{q+1} + u(T^q+T) + u² + θv(T^q−T) − θ²v²`, and the rectangles were rechecked. The `q = 5`
  parametrisation is injective on `P¹(F_25)`.
- The Gaussian chart was verified as an exact polynomial identity over `Z[i]` (conic and all four
  rectangles), not by evaluation, and the root map is nonconstant.

**By hand.**
- The direction curve `{Σ a_k z_k³ = Σ b_k z_k³ = 0} ⊂ P³` with four distinct branch points is a smooth
  complete intersection of two cubics. All 2×2 minors are nonzero, which gives smoothness, and it is
  connected. Adjunction gives `2g − 2 = 2·9`, so `g = 10`. Riemann–Hurwitz agrees: 27 sheets and four
  branch points with 9 preimages each.
- Line components: `g = 1 + 3^{b−2}(b−3)`. Kummer independence holds because each non-pivot form has a
  private zero. Proportional restrictions `ℓ_e = c ℓ_f` split `X_T` into `3^{9−n}` components related by
  constant phases `x_e = ζ c^{1/3} x_f`.
- The canonical formula, with strict `E_F` on the maximal model: later centres are not contained in
  earlier exceptional divisors, so pullbacks of earlier `E` are strict.
- Smoothness of the cover: a flag gives a strict chain of sets of containing hyperplanes, so the
  indicators are independent modulo `1`.
- The hyperplane count `n ≥ 8` and every case split of Section 2.
- The `F_25`, `q = 5` rectangle `M00 + M11 − M10 − M01` with `u, v ∈ {0, 1}`: the `T⁶`, `T⁵`, `T` and
  constant terms all cancel (`θ² = 2`).
- Birationality via `b + cζz = ξ(b + cz)`. Density: dominance of the squaring-then-grid map, and
  irreducibility of `X` with a finite map to `P⁴`.

**Additivity citation.** Maehara, *J. reine angew. Math.* 364 (1986) 112–129, Corollary 2, as restated
by Fujino (*Notes on the weak positivity theorems*, arXiv:1406.1834, Thm 1.9). It covers a surjective
morphism with connected fibres between smooth projective varieties whose base is of (log) general type,
and gives `κ(X) = κ(F) + dim Y`. With `D = 0` this is exactly the use made in the report, after
resolution and Stein factorisation; the Stein base is finite over a variety of general type, hence of
general type. I could not read Maehara's own text (paywalled); Fujino's restatement is explicit. For the
curve-base cases, Kawamata (*Invent. Math.* 66, 1982) also suffices.

## Claim 1 in detail: rationality and twists

The concern was that a rational grid lies only on a twist of the Kummer cover, and that there are
infinitely many twists. That does not happen here:

- `X ⊂ P⁸` is one fixed variety over `Q`, and a primitive positive cube grid is a point of `X(Q)`.
  Twists `x_e³ = c_e M_e` with prescribed cube classes `c_e` are *other* varieties. They contain no
  rational cube grids and are not needed.
- On the rational plane `T`, the four chosen cell values satisfy two rational linear relations
  `Σ a_k M_k = Σ b_k M_k = 0`. These are the relations of the actual, unrescaled forms, and the common
  projective scale of the grid does not change them. The coordinate projection `x ↦ (x_{e1}:…:x_{e4})` is
  a `Q`-morphism from `X_T` minus the fibre over `O` to the fixed `Q`-curve
  `C_T = {Σ a_k z_k³ = Σ b_k z_k³ = 0}`. A twist would appear only if the four forms were first rescaled
  independently, for example to normalise the branch points. The revised report now warns against
  exactly this. Chevalley–Weil is not needed.
- Step 2: each of the finitely many rational lines `L` through `O` gives a `Q`-curve `X_L`. Its rational
  points lie on components defined over `Q` (genus ≥ 10 when `L` meets the chamber) or in the finite
  intersections of conjugate components. Faltings applies over a number field defining the components.
- Every line through `O` that carries a physical rational grid is physical, so the line lemma gives
  `b ≥ 4` for **every** such direction, including special ones. Lines through `O` that are themselves
  cell lines carry no physical points.

## Literature and novelty

- No published result on 3×3 semi-magic squares of cubes restricted to linear sections was found. The
  problem itself is open: Boyer's enigma; an exhaustive search reported by Rubin (2006) found no solution
  with all nine numbers below `(3·10⁵)³`. The method is the standard fibration form of Faltings: rational
  points of a variety mapping to a curve of genus ≥ 2 lie on finitely many fibres. So statement 1 is a
  routine but apparently unrecorded application. Do not claim novelty of method.
- Inside the same owner's earlier attack (prior unpublished work), the identical two-step argument was
  already carried out for **one** specific seven-line plane with four concurrent north-west lines, in the
  note on linear sections. Section 1 generalises it to every rational plane with a fourfold concurrency,
  and credit should say so.
- Darmon–Granville (*Bull. LMS* 27, 1995) obtain finiteness for `z^m = F(x,y)` and for signatures with
  `1/p + 1/q + 1/r < 1` via Chevalley–Weil and Faltings. The report is right that `(3,3,3)` lies outside
  that range.
- Bogomolov-type quasi-hyperbolicity for the analogous squares surface: Bruin–Thomas–Várilly-Alvarado,
  cited above.

## Does "four concurrent cell lines" have a natural meaning for squares?

Squares and additive grids correspond by a fixed bijection of cells (prior work). Four cell lines on a
plane `T` are concurrent at `O` exactly when four cells vanish at `O`. The rational points `O` that can
serve form the locus `Σ`:
- the nine **rectangle lines** `F_R` (the four cells of a grid rectangle `R` vanish: `P_i = P_{i'} = Q_j = Q_{j'}`),
  which contain the 9 + 6 point flats with `m = 5, 6`;
- the nine **forest points** (`m = 4`, two disjoint two-edge paths).

1. **It selects planes, not squares.** Through any physical rational point `x` and any rational `O ∈ Σ`,
   the rational planes containing the line `Ox` form a `P²(Q)`, and the general one has four distinct
   traces. So **every** square lies on infinitely many admissible planes. The theorem is fibrewise
   finiteness, a strict strengthening of the per-line finiteness. It gives nothing for an infinite union
   of planes and no uniformity.
2. **The genuine sub-family is codimension one and controls one rectangle.** Take `O ∈ F_R`, and let
   `T + F_R` span the hyperplane `H_λ = {λ(M_R) = 0}`. Here `λ` is a fixed rational linear relation among
   the four cubes of `R`, independent of the rectangle relation and not of two-term type (that is the
   condition for four distinct branch points). The four roots `x_R` lie on the taxicab surface
   `x1³ + x4³ = x2³ + x3³`, and `C_λ` is its intersection with `λ(x³) = 0`, a genus-ten curve. Hence
   **squares in which the four cubes of one fixed rectangle satisfy a fixed extra rational linear relation
   have only finitely many shapes of that rectangle.** This is the first Faltings step, and it holds on the
   whole hyperplane. It does not bound the squares. Finiteness of squares needs the second linear condition
   that cuts `T` out of `H_λ`.
3. **Exponent two (squares of squares).** The Kummer cover of `P¹` with four branch points has genus 1 for
   exponent 2 (two quadrics in `P³`). The analogue would need five concurrent lines (genus 5) and a line
   lemma with five zeros, which is not available. For the magic-squares-of-squares surface, whose value
   space is `P²` itself, the nine lines have maximal concurrency 3 (computed), so the hypothesis has no
   analogue there.

## Statements safe to use (refereed here)

1. *Let `T ⊂ P⁴` be a rational plane of additive values on which four cell forms restrict to four distinct
   lines through one point. Then `T` carries only finitely many primitive grids of nine distinct positive
   rational cubes. The same holds at every Mordell–Weil rank; the proof is not effective.*
2. *No curve of geometric genus 0 or 1 on the cube cover over such a plane meets the positive distinct
   chamber. If the plane meets the chamber, only finitely many such curves lie over it.*
3. *In a rational hyperplane of values containing a line on which four cell forms vanish with distinct
   restrictions, all positive distinct rational cube grids lie on finitely many rational planes through
   that line.*
4. *Every value line through a physical point meets at least four distinct cell zeros (exact certificate,
   checked by two independent programs). Hence every geometric component of the cube cover over a
   physical value line has genus `1 + 3^{b−2}(b−3) ≥ 10`, and each rational line carries finitely many
   physical rational grids.*
5. *Over `C`, every value line, plane and hyperplane meeting the physical chamber has cube-cover
   components of general type. On a plane whose arrangement has only ordinary double and triple points
   and `n ≥ 8` distinct cell lines (or `n = 7` and `t3 ≥ 2`, or `n = 6` and `t3 = 4`), the cover contains
   only finitely many curves of geometric genus ≤ 1 (Bogomolov, applied on the minimal model).*
6. *Section 3 as stated: `K + (2/3)ΣH ~ H` on `P⁴`; the smooth Kummer model has a negative coefficient
   (−1/3) only at the six `m = 6` points; `h_B ≥ h_H/2 − O(1)` off the boundary; the coordinate-flat table
   with Kodaira dimensions as listed.*
7. *For every odd prime `p ≡ 2 mod 3` there are additive grids of nine distinct cubes in `F_{p²}[T]`
   whose root curves are rational of unbounded degree, birationally parametrised. Over `F̄_p` such curves
   have Zariski-dense union in `X`. The terms are linearly dependent over `K^p`, which is the hypothesis of
   characteristic-`p` abc-type bounds that fails.*

## Files and reproduction

- `REVIEW.md`: this report.
- `line_lemma_circuits.py` and its output `line_lemma_circuits.out`: the independent line-lemma certificate.
- `referee_checks.py` and its output `referee_checks.out`: flats, discrepancies, Chern numbers, the
  example plane and direction search, the `F_25` grids, the Gaussian chart.

```sh
nice -n 19 python3 -B reviews/generic/line_lemma_circuits.py   # about 9 s
nice -n 19 python3 -B reviews/generic/referee_checks.py        # about 3 s
```

Stock Python 3 with exact rational arithmetic; no other dependencies.
