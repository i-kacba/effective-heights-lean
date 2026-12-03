# Referee report on the gap marks, part 2 (index ten: intersection form and physical anomalies)

Report under review: [`stage0/gap-index/PART2.md`](../../stage0/gap-index/PART2.md) with
`verify_intersections.py`, `verify_coordinate.py` and `verify_wedges.py`. Part 1
([`REPORT.md`](../../stage0/gap-index/REPORT.md)) was refereed in [`REVIEW.md`](REVIEW.md) and is not
redone here. This referee is a different agent from the author and from the Part 1 referee.

## Verdict

**The mathematics of PART2 is correct as far as checked. Two proof steps need a sentence each, and
three wording repairs are needed. The over-claims are in the summaries built on PART2, not in PART2
itself.**

- **Intersection form and Siu ratio (§5): correct, recomputed independently.** I recomputed the
  following in a different chart, with my own character bookkeeping and my own enumeration:
  - the 2,151 independent four-sets; 2,133 of them have a unique character, and the other 18 form
    nine disjoint pairs whose top forms are exact negatives;
  - `M⁴ = 37,633,896`;
  - the minimum `35/531` of the Siu ratio over orthonormal ten-row frames, attained at 18
    coordinate frames;
  - the rounding constant `> 213.17`.
- **Physical anomalies (§1–§2): correct written proofs**, with one exhaustive finite certificate.
  They cover coordinate cosets, abelian translates, and a degree lower bound for curves. They do
  **not** decide whether any physical point lies in Habegger's open set at index 10.
- **Exceptional-set prescription (§3): not checked line by line.** It is a written deduction from
  Rémond, in the same form as the nine-cell version refereed earlier. It is effective in principle
  only: the coefficient bound is about `10^(7·10^17)`.
- **Bounded height.** The bounded-height statement for gap rank ≤ 8 is Habegger's theorem at index
  10, already established in Part 1. PART2 adds nothing to it except a partial description of the
  exceptional set. It has no hypothesis on the cell rank. Its link to "cell ranks 4–6" is only
  that, and no square of any cell rank is known to satisfy its hypotheses.

## Per-claim table

| # | Claim (section of PART2) | Verdict | Level of evidence |
|---|---|---|---|
| 1 | §5: `(L_Φ+tM)⁴[W₁₈] = 24·729(Σ_B det(G_BB+tI₄) − 2 Re Σ_{9 pairs} det G_JK)`. There are 2,151 independent four-sets: 2,133 with a unique character, and 9 disjoint pairs with opposite top forms. `M⁴ = 37,633,896`; plane-cubic Segre degree `3,048,345,576` | **Correct** | Written proof: Kummer orthogonality, and projection degree `3¹⁴/9⁴ = 729`. Exact symbolic certificate; recomputed in another chart |
| 2 | §5: `L_U⁴/(4L_U³M) ≥ Σp_I u_I / Σp_I v_I ≥ 35/531` for every orthonormal ten-row frame, with equality at coordinate frames | **Correct**, and the minimum is attained | Written proof (Cauchy–Binet; principal minors of a projector), plus an exhaustive exact enumeration of the 43,758 ten-sets |
| 3 | §5 rounding: `a ≥ 92`, `b ≤ 108`, ratio `43,854,151,757,360/205,720,279,659 > 213.17`; Siu for `L_Φ − 120M`; separation `60 ĥ_M` | **Correct** | Elementary; the fraction was checked exactly |
| 4 | §1, 18 marks: there is no index-10 anomaly in a coordinate coset through a chart point with nine distinct non-zero cells | **Correct** | Written proof. Rationality is not used |
| 5 | §1, 27 marks: the same statement through rational grids | **Correct** | Written proof plus an exhaustive partition certificate (21,147 partitions). Uses Fermat at exponent 3, and the constant rank of Heron projections from the refereed nine-cell geometry |
| 6 | §1: the one-moving-label curve has abelian span 9 in the 18-mark system and, at rational grids, 18 in the 27-mark system, so it is not anomalous | **Correct** | Written proof; the identities were checked symbolically |
| 7 | §2: neither image contains a positive-dimensional abelian translate through such a point, so `h > e` for every anomaly | **Correct with repair** (G1, G2) | Written proof; the flex cosets were checked by explicit chords |
| 8 | §2: every anomalous curve through such a point has genus ≥ 2, at least 5 moving packets and plane-cubic Segre degree ≥ 60. Its genus is ≥ 10 if one read of a moving packet is constant | **Correct** | Written proof (degree count, Riemann–Hurwitz). This is a lower bound valid for every curve of this kind, not a search |
| 9 | §3: `Z_{n,10}` (`n = 18, 27`) is exactly the anomalous locus on the physical chart, with degree bound `B_n = A_n^{(n²2ⁿ+1)²}` and relation coefficients `≤ h!B_n^h` | **Not checked** line by line; plausible | Written deduction from Rémond (Prop. 3.2, Lemmas 2.5–2.6), the same reading as the refereed nine-cell version. `log₁₀ B₁₈ ≈ 7.0·10¹⁶`; never computed |
| 10 | §3: off `Z_{18,10}`, rational squares with gap rank ≤ 8 have bounded height (resp. rank ≤ 17 off `Z_{27,10}`) | **Correct**, as a restatement | Habegger plus refereed Part 1. Equivalent to "on the index-10 open" only through claim 9 |
| 11 | §4: joint rank ≤ gap rank + cell rank; on the chart the joint index-10 open lies inside the gap index-10 open | **Correct** | Elementary. The anomaly inequality is the same after lifting by the locally finite projection |
| 12 | §4: profiles `(2,2,1,1,1,1)` and `(3,1,1,1,1,1)` give gap rank 8 | **Correct** if the six gap classes are distinct | Elementary; whether such profiles are realised is unknown |
| 13 | §4: Tate-series formula for the gap Gram matrix; resultant `2²⁴3⁶` | **Correct** (standard) | Resultant recomputed. No local constants are evaluated |

## Findings

### (a) Clear defects

None in the mathematics of PART2. Two summaries derived from it over-claim, and both should be
corrected (they are outside the author's folder):

1. **README status row "Gap marks, continued".** It reads: "Hence rational squares off an explicitly
   prescribed set whose 18 gap marks have joint rank ≤ 8 have bounded height on the open set at index
   10; this covers, conditionally, squares of cell rank 4–6".
   - "Hence" is wrong. The bounded height is Habegger's theorem at index 10 (Part 1); it is not a
     consequence of the exclusions in PART2.
   - "Explicitly prescribed" should read "effectively prescribed, never computed". The prescription
     enumerates matrices with entries up to about `10^(7·10^17)`.
   - "Covers, conditionally, squares of cell rank 4–6" should read "has no hypothesis on the cell
     rank". Nothing relates the cell rank to the gap rank (item 4 below), and no square of any cell
     rank is known to satisfy the hypotheses.
2. **Attack log entry: "the first statement that reaches cell ranks 4–6 through the gap curves,
   without a constant".**
   - The statement is Part 1's: Habegger at the sharp index 10, refereed in `REVIEW.md`. The same
     owner's earlier attack had already stated it ("Bounded height on the eighteen marked points").
   - It does not reach any cell rank, except in the sense that it has no cell-rank hypothesis.
   - PART2's own contribution is the intersection form, the Siu ratio and the partial description of
     the exceptional set.

### (b) Fixable gaps in PART2

1. **G1, §2, the cancellation step.** The text says: "each other kernel coset intersects it in at most
   |K|/3 … There are at most two other terms, so they cannot cancel there". As written this does not
   follow. Two other terms have four cosets between them, which could cover `4|K|/3 ≥ |K|` points.
   The missing sentence:
   - On a `K`-coset where the largest-kernel terms have constant value `v ≠ 0`, only the coset of
     each remaining term that carries the sign `−v` can help.
   - A point covered by both such cosets would get `−2v`.
   - So the points of the coset must be covered disjointly by at most two pieces of size `≤ |K|/3`.

   With that sentence the conclusion "terms cancel separately for each kernel" holds; I checked all
   cases (`|S| = 1, 2, 3` terms of the largest kernel).
2. **G2, §2, the parametrisation by `F`.** "On an elliptic translate parameterized by `F`, the moving
   coordinates have the form `[α]z+β`" needs one line. An elliptic curve in `F^n` is isogenous to `F`
   but need not be isomorphic to it. Composing with an isogeny `F → E'` gives a surjective
   parametrisation with `α ∈ End F = Z[ω]`. Pulling back preserves the relation `r₁r₂ = r₃`, and the
   divisor argument only uses that pull-back.
3. **G3, §5, last two sentences.** The text says the "effective numerical height cap on the full open
   remain[s] to be evaluated". The arithmetic-Siu route that the margin feeds, as carried out for the
   nine cells in `classical/explicit-habegger/`, bounds heights only **off an uncomputed closed set**:
   the supports of small sections of the finitely many rounded `L_Φ − 120M`. That set is not known to
   lie in the anomalous locus. It does not bound heights on the full Habegger open. The wording
   should say so, so that nobody expects an effective constant on the open from this route.
4. **G4, introduction.** "A finite fibre prescription gives the exact physical exceptional set in both
   systems" should add: through Rémond's degree bound; not computed; the coefficient range is about
   `10^(7·10^17)` for 18 marks and `10^(2.3·10^24)` for 27 marks (`part2_sizes.py`).

### (c) Weak concerns

1. **§3 is sketched.** The first-cut construction is sketched rather than written out:
   - normality of the complete intersections of 10 cubics in `P¹⁴`, and of the weighted one;
   - the canonical classes `15H` and `25H`;
   - reflexive extension of the top form;
   - the effective-difference comparison of the Segre class with `18H` and `72H`.

   Each step is plausible, and the nine-cell version of the argument was refereed. These steps,
   and the transfer of Rémond's exponent to `n = 18, 27`, were not checked here.
2. **Heron slot bounds.** The bound on fixed Heron slots (curve 5, surface 3, threefold 1) on the
   whole physical chart uses the constant-rank property of the Cayley torus from
   `classical/geometry/`, which is refereed. I re-derived the numbers from the cycle space of
   `K₃,₃`. The input itself is imported, not reproved.
3. **"Sharp".** In "sharp Siu margin" the word means the minimum of `L⁴/(4L³M)` over orthonormal
   frames. That minimum is exact and attained. The true bigness threshold `sup{c : L_U − cM big}`
   can be larger; it was not computed.

### (d) Optional remarks

1. **Weaker hypothesis for 18 marks.** For the 18 marks, §1–§2 use only that the cells are non-zero
   and pairwise distinct within each row and column. They then hold at every complex point of the
   chart. Rationality enters only in the 27-mark single-label step, which shows `D(Q_j) ≠ 0` by
   Fermat. The transpose-symmetric surface of the Part 1 review satisfies this weaker hypothesis and
   is anomalous: it is a non-coordinate anomaly and not a translate. This shows that §1–§2 alone
   cannot decide whether a physical point lies in the open.
2. **The 18 minimising frames.** Each is the set of nine triangles avoiding one label, plus one of the
   three triangles through that label whose gap lies on the other axis. These frames sit next to the
   index-9 frozen-label anomalies.
3. **The rank sector of the bounded-height statement is thin for positive grids.** Every positive
   gap read has infinite order (Part 1, §5). If the six gap classes are distinct, the joint gap rank
   is the sum of the six packet ranks, each ≥ 1. Gap rank ≤ 8 therefore forces at least four gap
   packets of rank exactly one: three representations of one gap as a difference of two cubes,
   spanning rank one. For cell packets the analogous rank-one question was settled (only `(1,−2,−3)`
   among scalene lines). For gap packets no classification exists. That classification is the
   natural next step: it could empty this sector or populate it.

## Verification

### Intersection form and Siu ratio (`part2_intersection.py`)

What differs from the author's scripts:

- **Chart.** Homogeneous coordinates `x₀…x₅`, not the author's chart `P₀ = 1, Q₀ = 0`. The wedges
  are read on the minor with columns `(P₀,P₁,Q₀,Q₁)`, not `(P₁,P₂,Q₁,Q₂)`. Every row kills `(1,…,1)`
  and the Euler vector, so any such minor is a faithful coordinate on the one-dimensional space of
  top forms on the base.
- **Characters.** Full vectors in `(Z/3)¹⁵`, pivot edge included, compared as vectors.
- **Enumeration.** `v_I = Σ_B C(|B∩I|,3)` computed directly, not through triple weights.

Results:

- There are 2,151 non-zero four-wedges. Their characters have multiplicity 1 (2,133 times) and 2
  (9 times).
- In each of the nine pairs the four-sets are disjoint and carry the same twelve edges once each,
  and `det_K/det_J = −1` as polynomials. The radical prefactors `∏ r_ab r_bc r_ac / (3T_ab T_bc T_ac)`
  are therefore equal, and the two top forms are exact negatives. The author's alternative
  trace-of-forms argument for constancy of the ratio is also valid.
- **Degree 729.** For every independent four-set, the deck group `(Z/3)¹⁵/diag` maps onto the
  `(Z/3)⁸` of the four Fermat points. Together with the birationality of the four cube readings,
  this gives degree `3¹⁴/9⁴ = 729`. Birationality holds because the four linear equations
  `T_ab − λT_ac = 0` have exactly the differential rows as their matrix.
- `M⁴ = 24·729·2151 = 37,633,896`, and `81M⁴ = 3,048,345,576`. Part 1 showed the 18-mark map is
  birational onto its image, so these are the degrees of `W₁₈`.
- **Lower bound.** Write `G = U*U`, where `U` is an orthonormal ten-row frame and `p_I = |det U_I|²`.
  Then `det G_BB = Σ_{I⊇B} p_I`. Each pair contributes `Σ_R |det U_{R,J} − det U_{R,K}|² ≥ 0` to
  `L⁴`. The derivative in `t` gives `4L³M = 24·729 Σ_I p_I v_I`. The bound follows.
- **Exhaustive minimum.** Over all 43,758 ten-sets the minimum of `u_I/v_I` is `35/531`, attained by
  18 sets, all with `(u, v, total, paired inside) = (70, 1062, 70, 0)`. So the actual Siu ratio of
  those coordinate frames is `35/531`, and the infimum over orthonormal frames equals `35/531`.
- **Numerical check of the full formula, paired terms included.** At 300 random frames and after
  greedy descent from four random starts, the smallest ratio found was `0.10277`, above
  `35/531 ≈ 0.06591`.
- **Rounding.**
  - The covering radius of `Z[ω]` is `1/√3`, so the squared Frobenius error is at most
    `180/3 = 60`.
  - By Weyl's inequality the singular values lie in `[100 − √60, 100 + √60] ⊂ [92, 108]`.
  - Monotonicity of top intersections of nef classes gives the factor `a⁸/b⁶`.
  - `(35/531)·92⁸/108⁶` equals the stated fraction, `213.1737…`.
  - The height of `ΦP` for a rank-eight tuple is at most `‖E‖_F² ĥ_M ≤ 60 ĥ_M` by Cauchy–Schwarz,
    so `L_Φ − 120M` leaves a separation of `60 ĥ_M`.

### Coordinate cosets and translates (`part2_coordinate.py`, and by hand)

- **§1, 18 marks.** I re-derived every case:
  - A fixed row with both other rows moving allows at most `3 + 1` fixed marks.
  - Two fixed rows give the one-label curve with exactly 9 fixed marks.
  - Without a fixed line there are at most 6 fixed marks, and five or more give three independent
    proportionality equations, hence a value line.
  - Thresholds at index 10 are `q ≥ 10, 9, 8` for dimensions 1, 2, 3.
- **Partition certificate, independent re-enumeration.** All 21,147 set partitions; 1,752 with five
  or six fixed gaps and no fixed line; 204 with enough equal arm signatures; 0 survivors.
  - The rectangle condition alone leaves 108 partitions. On those, gaps plus equal-signature Heron
    slots total at most **8**, two short of the 10 needed.
  - I re-derived the rectangle rule (two colours must sit on the diagonals) and the arm-signature
    rule (`be ∝ D` for a fixed Heron abscissa, by unique factorisation of binary forms).
- **Heron slot bounds.** From the cycle space of `K₃,₃`, the rank of the projection onto `S` is
  `4 − cyclerank(K₃,₃∖S)`. This gives at most 5, 3, 1 fixed Heron slots in dimensions 1, 2, 3.
- **Single-label step, checked symbolically.**
  - `D(T)` has degree 2 in `T` with leading coefficient `(A−B)²`.
  - After translating `Q_j` to 0, `D(0) = (xy − AB)²`.
  - The two ordinates of a column pair have slopes `B−A` and `A−B` and sum `2(xy − AB)`.
  - `L² − 4be = D` on the line.
  - The Fermat step: `AB = xy` makes `x` a rational cube, and then `A = x + (A−x)` contradicts
    Fermat at exponent 3.
- **§2 translates.**
  - With origin `[1:0:1]`, the set `V = 0` is the subgroup `F[1−ω]`, and `U = 0`, `W = 0` are its two
    other cosets (explicit chord construction over `Q(ω)`).
  - The three-cycle product `u·(1−u)⁻¹·(u−1)/u = −1`.
  - The two-term case forces a constant cube reading equal to 1, by the branch locus `{0,1,∞}`.
  - Apart from G1 and G2 the argument is complete.
- **§2 genus 10.** The slice is a `(Z/3)²` cover of the `r₁`-line, branched at six points with
  ramification index 3. `2g − 2 = −18 + 6·6`, so `g = 10`. Connectedness holds because `1 − r³` and
  `r³ − k³` are independent modulo cubes.

### Replays

All three author scripts were run with plain `python3`, niced, one at a time.

- `verify_wedges.py` (20 s): every final layer is empty, with good-quartet counts 2,133; 14,940;
  3,330; 37,905; 112,554; 29,979; 172,689; 12; 352. These are the referee's counts from Part 1, now
  asserted in the script.
- `verify_intersections.py` (13 s): nine pairs, all with sign `−`; `M⁴ = 37,633,896`; the ratio
  `35/531` is attained by `(70, 1062, 70)` eighteen times.
- `verify_coordinate.py` (0.3 s): 21,147 partitions, 1,752, 204, no survivors.

The outputs are in `part2_replay.out`.

### Repairs requested in the Part 1 review

| Request | Status |
|---|---|
| (b)1 Keep the open-set condition wherever bounded height is claimed | Done. REPORT.md keeps it, the README row for Part 1 says membership is undecided, and PART2 §3 names the transpose surface. The classification at `s₀` is only partly done, by PART2 §1–§2 |
| (c)1 Larger prime for the wedge certificate | Done. Prime 1,000,003 at the Part 1 referee's point; the counts 29,979, 112,554 and 172,689 are asserted and replayed |
| (c)2 Qualifier on "best threshold" | Done (REPORT §4: optimal among maps on the full joint cover; different tuples are not ordered) |
| (d)1 Drop Habegger's Corollary 2 | Done (REPORT §2 cites pp. 406–407 only) |
| (d)2 `D ≠ 0` for signed grids | Done (REPORT §1; the square-class argument re-checked) |
| (d)3 Classes in `K^×/K^{×6}` | Done (REPORT §5) |

## Item 3: what is proved about cell ranks 4–6

**Statement, at the level of Habegger's theorem plus the refereed Part 1.** Let `W₁₈ ⊂ F¹⁸` be the
image of the eighteen gap marks. There is a constant `C`, not computed, with the following property.
Let a rational additive cube grid have non-zero cells. Suppose its normalised gap tuple `x` lies in
the Habegger open `W₁₈^{oa,[10]}`, and its eighteen gap marks span joint Eisenstein rank ≤ 8 modulo
torsion, with the merged-class rule of REPORT §5. Then `ĥ_M(x) ≤ C`, and therefore the primitive grid
height is bounded (REPORT §4). The same holds for the 27 marks, with joint rank ≤ 17 on
`W₂₇^{oa,[10]}`.

- **Which marks, which ranks.** The hypothesis concerns the gap marks only. Nothing is assumed or
  concluded about the rank of the nine cell marks, so the statement applies whatever the cell rank,
  in particular at cell ranks 4–6, where the nine-cell method stops at rank 3.
- **The open set.** PART2 shows the following. On the physical chart, the complement of the open
  contains no coordinate-coset anomaly and no abelian translate. Its curves have genus ≥ 2 and
  Segre degree ≥ 60. It is cut out by an uncomputed prescription (claim 9). Its non-coordinate
  members of genus ≥ 2 are not classified.
- **Physical squares.** No physical square is known to lie in the open. No rational grid of nine
  distinct non-zero cubes is known at all: the positive case is the open problem, and the signed
  search in `barrier/programme-a/` up to root 1000 is empty. For positive grids with six distinct gap
  classes, the rank hypothesis needs at least four rank-one gap packets (remark (d)3).

## Item 4: gap rank and cell rank

PART2 asserts only the following.

- The 27-mark rank is at most the gap rank plus the cell rank. This is correct and trivial.
- On the chart the joint open lies inside the gap open. This is correct.
- The two rank conditions define different strata. This is correct.

It asserts no implication between the cell rank and the gap rank, and none is known. The two kinds
of marks live on different sextic twists (`16D` for cells, the gap classes for gap marks), with
independent characters on the joint cover.

## For the multi-twist Programme B: what not to rely on in PART2

1. **§3 is not computational.** The prescription `Z_{n,10}` cannot be computed, and its exactness
   depends on Rémond's bound (claim 9, not checked). Do not use it to certify that a point lies in
   the open.
2. **§4 gives no local Gram constants.** It gives no explicit local Gram constants, no lower bound for
   heights or lattice minima on the Fermat twists, and no "compressed leading-term formula" (the text
   says this is missing). The tail bounds `C_w` are not evaluated. The uniform floor `0.074` of
   Programme B is for cell marks on Mordell curves; it does not transfer to gap marks.
3. **§5 is geometric only.** No arithmetic degree is computed. Any height cap obtained from it by
   arithmetic Siu would hold off an inexplicit closed set (G3), not on the open.
4. **Normalisation.** PART2's intersection numbers use the origin height on the Fermat curve.
   Programme B Part 3 works on the image under the degree-3 isogeny, where heights are three times
   larger. Keep the factor 3 consistent.
5. **The sector "gap rank ≤ 8" is not implied by any cell-rank condition**, and whether it is
   occupied is unknown (item 3).

As currently written, Programme B Part 3 cites Part 1 (REPORT §5 rank and torsion rules), not PART2.
This is consistent with the list above.

## Statements safe to put in the README

Replacement for the row "Gap marks, continued", ready to paste:

> | I | Gap marks, part 2 (index 10). Intersection form of the 18-mark image: `(L_Φ+tM)⁴ = 24·729(Σ_B det(G_BB+tI) − 2 Re Σ det G_JK)` over the 2,151 independent four-sets, with nine non-zero mixed terms (disjoint pairs with opposite top forms); `M⁴ = 37,633,896`. The minimum of the Siu ratio `L⁴/(4L³M)` over orthonormal ten-row frames is exactly `35/531` (attained at 18 coordinate frames); after rounding to `Z[ω]` at scale 100, `L_Φ − 120M` is big. Through every point of the chart with nine distinct non-zero cells (27 marks: every rational such grid) there is no index-10 anomaly in a coordinate coset and no positive-dimensional abelian translate, and every anomalous curve has genus ≥ 2 and plane-cubic Segre degree ≥ 60. Not shown: that any physical square lies in the index-10 open; no rational grid of nine distinct non-zero cubes is known. The exceptional set has an effective prescription via Rémond (coefficients up to about `10^(7·10^17)`, never computed) | **Refereed** (correct; two proof steps need one sentence each). Prescription via Rémond not checked line by line | index 10: refereed | [`stage0/gap-index/PART2.md`](stage0/gap-index/PART2.md), [`reviews/gap-index/REVIEW-PART2.md`](reviews/gap-index/REVIEW-PART2.md) |

Sentence for the bounded-height consequence (Part 1's row, or prose):

> By Habegger at the sharp index 10, rational grids in the index-10 open whose eighteen gap marks span joint rank ≤ 8 have bounded height (no constant). The hypothesis concerns the gap marks only and places no condition on the cell rank; no square of any cell rank is known to satisfy it.

## What was not checked

- Rémond's Proposition 3.2 and Lemmas 2.5–2.6, and their exponent `(n²2ⁿ+1)²` for `n = 18, 27`, at
  the source.
- The normality and canonical classes of the compactified covers in §3, and the Gram-matrix
  coefficient bound `h!B_n^h` (standard, but not re-derived in detail).
- The constants `C_w` of the Tate series in §4.
- Lean: no Lean targets of PART2 are formalised yet.
- The transpose-surface pairing for pencils and mixed marks (left open in the Part 1 review).

## Reproduction

From this folder, with any Python that has passagemath (`sage -python`). The author's scripts need
only plain `python3`.

```sh
nice -n 19 sage -python -B part2_intersection.py > part2_intersection.out   # about 5 minutes
nice -n 19 sage -python -B part2_coordinate.py   > part2_coordinate.out
nice -n 19 python3 -B part2_sizes.py             > part2_sizes.out
# author's scripts, from stage0/gap-index/
nice -n 19 python3 -B verify_wedges.py
nice -n 19 python3 -B verify_intersections.py
nice -n 19 python3 -B verify_coordinate.py
```
