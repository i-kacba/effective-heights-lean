# Referee report: the nine-cell fourfold and the packet surface (Stage 0)

**Reviewed:** [`classical/geometry/REPORT.md`](../../classical/geometry/REPORT.md) and its scripts `graph_certificate.py`, `identities.py` and `height_bound.py`, at revision `5bc36dc`. They were unchanged when this review was written. The referee is an agent of this attack, independent of the author. All verification scripts are in this folder, and their output is in [`checks.out`](checks.out).

## Outcome

**The central Stage 0 claims hold.** The sharp Habegger index is **6** for the nine marks and **2** for the packet. The table of minimal ranks is **(0,1,2,2,3,3,4,4,4,4)**, and the minimal containing-coset dimensions are 4, 6, 8, 9. I recomputed both degrees, 18 and 472,392. The frozen cross has genus 82, abelian span 4 and degree 108. The packet has exactly 15 anomalous curves at index 2. Every one of these was confirmed by exact computation written independently of the author's scripts. The reduction of the differential criterion over *all* abelian subvarieties of `E₀⁹` to a matroid computation is correct.

**One clear defect.** The numerical bound `ĥ(P) < 2·10⁵⁶` for rank-one packet points rests on three constants misread from Viada's Proposition 5.1. With the constants as printed in arXiv:1609.04615, the report's own argument gives **`ĥ(P) < 10⁶⁵`**.

**One gap that every later stage must respect.** Nothing in the report shows that *physical* grids lie in `W^{oa,[6]}`, and the report does not claim it. "Bounded height at rank ≤ 3" holds only on that open set. The open set provably misses some points of the affine chart `W°`: §5 below gives an explicit degree-12 curve through non-physical points of `W°` that is anomalous at indices 6 and 7.

| Claim | Verdict |
|---|---|
| 1. Models, dimensions, degrees 18 and 472,392, trivial stabilisers, transversality | **Correct as stated.** The analysis of the sextic covers' singularities and the birationality of the nine-mark map were not re-verified; neither is used by claims 2–5. |
| 2. Sharp index 6 (nine marks) and 2 (packet); rank table; coset dimensions 4, 6, 8, 9 | **Correct as stated.** |
| 3. Frozen cross through every physical point: genus 82, span 4, anomalous for every `s ≤ 5` | **Correct as stated.** |
| 4a. Packet: 15 anomalous curves at index 2, all on the boundary | **Correct as stated.** |
| 4b. Grid: no curve of degree ≤ 11 meets `W°` | **Correct as stated, and sharp** (a degree-12 curve exists at non-physical points). It says nothing about anomalous curves through physical points. |
| 4c. Grid boundary curves of degree 1 and 2 | **Plausible; checked in outline only.** One example was verified; the list was not exhaustively recomputed. |
| 5a. Rank bookkeeping (§6) | **Correct as stated.** |
| 5b. Chow height `h₂(S) < 30456` | **Correct (proved, not estimated)** from Viada's Proposition 2.1 and Theorems 2.2–2.3. A sharper bound is `h₂(S) < 20476`. |
| 5c. `ĥ(P) < 2·10⁵⁶` for rank-one points of the packet chart | **False as stated; correct with repair:** `ĥ(P) < 10⁶⁵`, in Viada's normalisation. |

## How each claim was checked

| Script | What it checks | Level of evidence |
|---|---|---|
| [`matroid_table.py`](matroid_table.py) | It builds the grid, its transversals and the torus `U` of Cayley values from scratch. It finds an integral cycle basis and certifies it saturated (gcd of maximal minors 1). The table comes from exact ranks of the character matrix over all 512 coordinate sets, and `s₀` comes from Habegger's inequality. It checks that the characters are primitive and pairwise non-proportional, which gives irreducibility of the Kummer fibre product. The degree uses exact determinants (all equal to 0 or ±1; 81 nonzero, matching the matrix-tree theorem). It does the same for the packet. | Exact finite computation |
| [`jacobian_fp.py`](jacobian_fp.py) | It works at random points of `W` over `F_p`, with `p = 2⁶¹ − 229`, built from the **original root-grid parametrisation**. The tangent map is written in the coordinates `dx/(2y)` and differentiated forward. Checks: the six packet equations; `rank J = 4`; the matroid of the nine tangent forms equals the character matroid; 81 dominant 4-projections; all 512 coordinate quotients; and 358 random full-rank quotient matrices over `Z[ω]` in four families (dense, sparse, rows built from transversals/cycles/differences, and unit-multiple repeated columns). The Jacobian rank is compared with the common-independent-set value computed exactly over `Q(ω)`. | Exact modular computation. A nonzero minor mod `p` proves the lower bound in characteristic 0; equality at random points is strong evidence for the upper bound, which is proved in the text. |
| [`frozen_cross.py`](frozen_cross.py) | Exact in `Q(√Δ)` at three positive real grids with nine distinct cubes, for all 9 crosses each. It checks: the transversal products of the Cayley values equal 1; the torus fibre is a curve; there are four distinct private branch values; the exact valuation matrix of the Kummer radicands; the genus by Riemann–Hurwitz and, separately, as a sum over the 40 cyclic cubic subcovers; and the L-degree. Non-physical points are included for contrast. Over `F_p`, the cross lies on `W`, and its four restricted invariant differentials have rank 4. | Exact computation, plus a written Riemann–Hurwitz argument |
| [`packet_check.py`](packet_check.py) | Symbolic checks: the marks lie on `E₀` and satisfy (1); (1) is equivalent to `r₁r₂r₃ = 1`; the inverse identity; the pair-projection fibres in all four charts; the 15 curves; the Möbius images of the branch set; series expansions at `O, ±T` in the additive parameter; the two leading-order identities; the grid boundary `E₀³` example. | Symbolic computation, plus checking the written case analysis |
| [`viada_bound.py`](viada_bound.py) | Rational upper bounds for the §6 estimate, computed once with the constants as printed and once with the constants of `height_bound.py`. | Exact rational arithmetic |

## 1. Definitions against the sources (item a)

**Habegger, Invent. Math. 176 (2009) 405–447.** The checked text is the author's preprint, dated July 2008; its introduction corresponds to the cited pp. 406–407. The preprint defines `X^{oa,[s]}` as `X(C)` minus every irreducible `Y ⊂ X` lying in a coset `H` of an algebraic subgroup with `dim Y ≥ max{1, s + dim H − dim A + 1}`, and writes `X^{oa} = X^{oa,[dim X]}`. **Theorem 1** covers *any* abelian variety over `Q̄` and *every* integer `s`: for some `ε > 0`, height is bounded on `X^{oa,[s]}(Q̄) ∩ C(A^{[s]}, ε)`. **Corollary 1**, for CM elliptic `E`, gives finiteness of `X^{oa,[s]}(Q̄) ∩ (E^g)^{[1+s]}`.

Habegger attributes Zariski openness of `X^{oa,[s]}` in abelian varieties to **Rémond**, in his notation `X \ Z^{(1+s)}_{X,an}`. In tori, openness is due to Bombieri–Masser–Zannier: their structure theorem is for `G_mⁿ` and is not needed here. The report's convention, "dim Y > s + h − n" for positive-dimensional `Y`, is the same condition. Cosets of disconnected subgroups reduce to translates of abelian subvarieties, because an irreducible `Y` lies in a coset of the identity component.

**The theorem actually used.** For marked CM rank `r`, the point lies in `A^{[9−r]}`. Theorem 1 with `s = 9 − r ≥ s₀` therefore bounds heights on `W^{oa,[9−r]} ⊇ W^{oa,[6]}`. This matches the report's §6.

**Reduction to very general points.**
- *Emptiness direction.* Suppose some quotient `π_B` has generic fibre dimension `f ≥ max(1, s − q + 1)`. Every fibre has dimension at least `f`, so every point lies on an anomalous component, and `W^{oa,[s]} = ∅`. Openness is not needed for this.
- *Non-emptiness direction.* At a very general complex point, outside the countably many jumping loci, local fibre dimensions are the generic ones, so the point lies in the open set. Rémond's openness then gives a Zariski open set defined over `Q̄`, hence with `Q̄`-points. The report's §4 argues exactly this way.

**Reduction from all abelian subvarieties to the matroid.** I checked each step.
1. A quotient by an abelian subvariety `B` is isogenous to `E₀^q`, and `Hom(E₀⁹, E₀^q) = M_{q×9}(Z[ω])`. The differential is the same matrix acting on invariant differentials, so the generic image dimension is `rank(A·M)`. Here `M` is the 9×4 matrix of the forms `pr_e* ω` on `T W`.
2. On `W°`, `pr_e* ω = −(x_e/24)·d log r_e`. By Cauchy–Binet, every minor of `A·M` is `Σ_I det A_{R,I} · (∏_{e∈I} x_e) · det(cycle matrix)_{I,C}`. The products `∏_{e∈I} x_e` carry distinct characters of the deck group `μ₃⁹`, so no cancellation is possible. Hence `rank(A·M)` is the largest `I` that is independent both for the columns of `A` over `Q(ω)` and in the cographic (bond) matroid `M*(K₃,₃)` of the characters.
3. Any rank-`q` matrix `A` has `q` independent columns `Q`. Subsets of `Q` independent in `M*` are common independent sets, so `ρ_A ≥ r*(Q) ≥ min_{|Q|=q} r*(Q)`, and coordinate quotients attain the minimum.

So the minimum over **all** quotients is the coordinate table. The argument is complete. The F_p test of step 2 with 358 quotient matrices found no mismatch. It includes the repeated-column family, the quotients most prone to cancellation, which also reached the table minimum at `q = 4` with a non-coordinate kernel.

## 2. The rank table (item b)

`matroid_table.py` recomputes the minimal image dimensions **(0,1,2,2,3,3,4,4,4,4)** for `q = 0..9`, using exact ranks of the character matrix rather than the components formula. From Habegger's inequality it gets `s₀ = 6`, with minimal coset dimensions **4, 6, 8, 9** for `d = 1..4`. For the packet it gets **(0,1,2,2)**, `s₀ = 2`, and coset dimensions 2, 3. `jacobian_fp.py` reproduces the same table from Jacobians of the root-grid parametrisation over all 512 coordinate sets. No quotient matrix in any test family fell below the table.

## 3. The frozen cross (item c)

**Equations.** Freezing one even and one odd transversal fixes 5 cells. On the 4-cycle `U` cuts out the coset `r_e(t) = r_e(p)·t^{z_e}`, where `z = (+1, −1, +1, −1)` around the cycle. Adjacent edges have opposite exponents and meet at a vertex whose third edge is frozen. Opposite edges share a row or a column. In marked coordinates the curve is cut by four relations `(y_m + y_f)(y_{m'} + y_f) = x_f³`, one for each non-frozen transversal, of which three are independent, with `y_f` frozen.

**Through every point.** The curve is the fibre of a coordinate projection, and `W° → U` is finite étale. On the component through `p`, each frozen `x_f` takes finitely many values, so it is constant there. This holds at every point of `W°`, which contains the physical chart. Hence `W^{oa,[s]} = ∅` for `s ≤ 5`.

**Genus and span.** At three physical grids, all 9 crosses each, the computation found the following. There are four distinct private branch values. The valuation vectors mod 3 are `(1,1,1,1)` at `t = 0` and at `t = ∞`, and `−2·e_i` at the private point of edge `i`. The Galois group is `(Z/3)⁴`. The genus is **82** both by Riemann–Hurwitz and by the sum over the 40 cyclic cubic subcovers. The L-degree is `4·27 = 108`. Over `F_p` the four restricted invariant differentials have rank 4, so the abelian span is exactly 4. The genus needs distinct cells on each axis, which physical grids satisfy.

**Away from physical points the cross can degenerate.** With two equal columns, `(P,Q) = ((20,21,25),(0,0,9))`, some crosses have Kummer rank 3: genus 19, degree 36. With also two equal rows, `((20,20,25),(0,0,9))`, a cross has Kummer rank 2: genus 4, degree 12. This is used in §5.

## 4. Degrees, stabilisers, transversality (item d)

**Degrees.** `L⁴·[W] = 4!·Σ_I 3⁹|det C_I|/3⁴ = 24·81·243 = 472,392`, where `C` is a saturated integral cycle basis; Segre degree `3⁴·472,392 = 38,263,752`. `L²·[S] = 2·3·3 = 18`, Segre degree 162. The Kummer fibre product is irreducible because the nine characters are primitive and pairwise non-proportional, so its degree over `U` is `3⁹`. The grid map is dominant onto it: the Jacobian has rank 4 at random points, and exactly 81 four-coordinate projections are dominant, computed from the root parametrisation itself.

**By hand.** The pair-fibre argument for `Stab(S) = 0` is correct (also checked symbolically), and so is its transfer to `W` through the six transversal projections. Transversality via distinct deck characters of the invariant differentials is correct.

## 5. Exceptional loci (item e)

**Packet, index 2.** I checked the classification line by line. At `s = 2` the anomalous curves are exactly the elliptic translates in `S`, because `S` spans `E₀³`. The cases:
- *Two coordinates constant.* These are the six coordinate lines; their pair values are `(T,−T)` or `(−T,T)`, confirmed in all four charts.
- *Constant `O`.* These are the nine graphs `P_k = −[ω]^j P_l`.
- *Constant `±T`.* This reduces to a coordinate line.
- *Other finite constant `t₀`.* The Möbius map sends `4 ↦ −4`, `−4 ↦ 4` and `∞ ↦ −t₀`, which is finite, so it never preserves `{∞, ±4}`.
- *All three coordinates moving.* The expansions are `y = ±4 + 64z³ + O(z⁶)` at `±T` and `y = −z⁻³ + …` at `O`. A common triple pole forces `α₁³ + α₂³ + α₃³ = 0`, and a single pole forces `α_j³ + α_k³ = 0`. The three-case analysis is then correct.

The 15 curves have degrees 1 and 2 and all lie on the boundary. So `S^{oa,[2]} = S` minus the 15 curves, and it contains `S°`.

**Grid, degree ≤ 11: what it proves.** *Every irreducible curve on `W` of L-degree at most 11 lies in the coordinate boundary `⋃_e pr_e⁻¹{O, T, −T}`.* The argument is correct. A curve meeting `W°` has genus ≥ 2, so each moving coordinate has degree ≥ 2. Its moving support is bridgeless and so has 4 or ≥ 6 edges. In the 4-edge case it is a frozen cross of Kummer rank ≥ 2, so each coordinate has degree ≥ 3. Either way the degree is ≥ 12.

**The bound is sharp, and `W° ⊄ W^{oa,[6]}`.** At the non-physical point `((20,20,25),(0,0,9))` of `W°` the rank-2 cross of §3 has degree 12. On it, `y_a ≡ y_d` and `y_b ≡ y_c`, so it lies in a translate of an abelian *surface* (`P_d = [ω]^k P_a`, `P_c = [ω]^j P_b`, five coordinates frozen). It is therefore anomalous for every `s ≤ 7`. The exclusion says nothing about anomalous curves of degree ≥ 12 at indices 6 and 7 through **physical** points. Those are exactly the curves left open by the earlier attack: curves in translates of abelian surfaces or threefolds.

**Grid boundary, degrees 1 and 2.** The toric description is standard: strata of `Ū ⊂ (P¹)⁹` correspond to signed supports of circulations, and every component of the flat preimage dominates `Ū`. The degree-1 and degree-2 case analysis is sound in outline. I verified the example of an alternating `T/−T` Hamiltonian 6-cycle: the alternating vector is a cocharacter of `U`, the 3 matching edges project onto `G_m³`, and each transversal reads `(T, −T, free)`. So `W` contains a torsion translate of a coordinate `E₀³`. I did not recompute the full list.

## 6. Rank bookkeeping and the Viada estimate (item f)

**§6 bookkeeping is correct.** The conjugation argument shows that the `Z[ω]`-rank of rational marks equals their `Z`-rank. The twist isomorphism commutes with `[ω]` and preserves `ĥ`. The torsion-anomaly arithmetic is right (relative codimension `r < 5`). The conic family `c = (a²+ab+b²)/(a+b)` is scalene for `a ≠ b > 0`, since `c − a = b²/(a+b)` and `c − b = a²/(a+b)`.

**The hypotheses of Proposition 5.1 are met.**
- `E: y² = x³ + 1` has CM by `τ` with `End E = Z[τ] = O_K` and `D_K = −3`.
- A rank-≤1 point lies in a torsion variety of dimension `m = 1`; `s = 2 < N = 3`; `T ≥ 1` is real.
- The auxiliary curve `H + P` meets `S` properly at `P`, because no elliptic translate in `S` meets `S°`.
- Arithmetic Bézout is used with `S` irreducible of Segre degree 162 and component heights ≥ 0, and `ĥ ≤ h₂ + 3C(E)` follows from Proposition 2.1.

**The Chow-height bound is proved, not estimated.** `S` is the full hyperplane section of `X(E,3)`, with four coefficients equal to 1. Then `h₂(E³) ≤ 4·162·3C(E)` by Zhang and (9). `h₂(Hyp) ≤ 26·½ log 35`, using points whose 26 free coordinates are roots of unity. Theorem 2.2 then gives the stated bound. With `C₀` exact (`C₀(3,25,26) < 13.97`, `C₀(2,1,26) < 18.45`), `h₂(S) < 20,476`; the report's 30,456 is also valid.

**Defect: three constants are misread.** I read them from the rendered statement (p. 14) and the last display of the proof (p. 18) of arXiv:1609.04615.

| Quantity | Printed by Viada | Used in `height_bound.py` |
|---|---|---|
| `C₂(m)` | `m³(2m!)⁴ / 2^{4m−5}`, so `C₂(1) = 32` | `16`, from reading the denominator as `m^{4m−5}` |
| middle factor of `C₄` | `N² · s · 2^{N+2}`, equal to `9·64` here | `N² · s^{2N+2}`, equal to `9·256` here |
| last factor of `C₄` | `(2(2N)^{2N})^{2/m}`, equal to `(2·6⁶)²` here | `(2·6⁶)^{1/m}`, equal to `2·6⁶` here |

The net factor on `A` is `2 · ¼ · 2·6⁶ = 6⁶ = 46,656`. Since `t = (2Aδ)²`, `t` grows by `6¹² ≈ 2.2·10⁹`. With the printed constants and rigorous rational bounds, `viada_bound.py` gives `A < 10^{23.55}`, `t < 10^{52.12}` and

> **`ĥ(P) < 10^{64.96} < 10⁶⁵`** for every rank-≤1 point `P` of `S°` over `Q̄`, in Viada's normalisation.

The report's arithmetic is otherwise correct: its script reproduces `1.03·10⁵⁶` from its own constants. The companion literature review [`literature/bounded-height/REPORT.md`](../../literature/bounded-height/REPORT.md) has since corrected `C₄` in its current revision. It still prints `C₂ = m³((2m)!)⁴/m^{4m−5}`, which is wrong by a factor 2 at `m = 1`, so its `m = 1` benchmarks are low by about `log₁₀ 4 ≈ 0.6`. `height_bound.py` was not updated.

**Label.** The repaired bound is a *written deduction with exact rational arithmetic from Viada's Propositions 2.1 and 5.1 and Theorems 2.2–2.3, refereed here*. It is far from any search scale. For positive scalene packets the earlier rank-one exclusion already makes it moot.

## 7. Comparison with the earlier attack (item g)

There is **full agreement** on every overlapping statement:
- sharp generic index 6 for the nine marks and 2 for the packet;
- the rank table `(0,1,2,2,3,3,4,4,4,4)` from the `K₃,₃` cycle structure;
- the frozen row/column cross with Cayley pattern `(λ, λ⁻¹; λ⁻¹, λ)`, private branch values `1/a, b, c, 1/d`, degree 81 over the `t`-line, genus 82, span 4;
- the exact-subgroup range rank ≤ 3;
- Segre degree 162 for the packet.

The report adds the degree 472,392, the complete index-2 list for the packet, and the degree-11 exclusion. None of these contradicts the earlier attack. My degree-12 example has the type the earlier attack left open at index 6 (a curve in an abelian-surface translate), but it lies off the physical chart. I found no disagreement.

## Classified findings

**(a) Clear defects**
1. *Viada constants (§6).* `C₂`, the factor `s·2^{N+2}` and the exponent `2/m` were misread. The bound `2·10⁵⁶` is unsupported; with the printed constants the same argument gives `< 10⁶⁵`. **Repair:** replace the three constants in `height_bound.py`, as done in `viada_bound.py`, and restate the bound.

**(b) Fixable gaps**
1. *Physical points versus `W^{oa,[6]}`.* The report proves non-emptiness and density only. Downstream statements must read: "points of `W^{oa,[9−r]}` of rank `r ≤ 3` have bounded height." They must not read "rank ≤ 3 squares have bounded height". `W° ⊄ W^{oa,[6]}` (§5). **Repair:** carry the restriction into the README status rows, or settle the index-6 and index-7 curves through physical points (the earlier attack's leftover strata).
2. *Grid boundary in degrees 1 and 2.* Label this as an outline until the list is recomputed. It is not used by the index.

**(c) Weak concerns**
1. Viada's paper is internally inconsistent about its `ĥ`. Section 2.1 says it is one third of the usual Néron–Tate height; the proof of Proposition 5.1 says three times. Anyone converting the bound to the standard normalisation must settle this. A factor of 3 is immaterial at this scale.
2. The analysis of the sextic covers (normality, weighted blowups) and the birationality of the nine-mark map were not re-verified. Claims 1–5 use only the images `S` and `W`, which were verified directly.

**(d) Optional remarks**
1. In §4 of the report, the separator row of the rank table has one more column than its header.
2. In §2 of the report, `∏(y+4) − ∏(y−4) = 8(e₂+16)` could be displayed to make the Cayley form of (1) immediate.
3. Habegger's Corollary 1 also gives, at no cost, that `W^{oa,[6]}` contains only finitely many points of rank ≤ 2 over `Q̄`.

## Statements safe to use

1. `W ⊂ E₀⁹` is irreducible of dimension 4, transversal, with trivial translation stabiliser and `L⁴·[W] = 472,392` (Segre degree 38,263,752). `S ⊂ E₀³` is an irreducible divisor of class `3L`, transversal, with trivial stabiliser and `L²·[S] = 18` (Segre degree 162). *Refereed here.*
2. `W^{oa,[s]} = ∅` for `s ≤ 5`. For `s ≥ 6`, `W^{oa,[s]}` is a nonempty Zariski open set defined over `Q̄` that meets the positive real chart. The sharp index is **`s₀ = 6`**. For the packet, `S^{oa,[s]} = ∅` for `s ≤ 1`, and `S^{oa,[2]}` is `S` minus 15 explicit torsion translates of elliptic curves; it contains `S°`. *Refereed here.*
3. Every point of `W°` lies on a frozen cross. At physical points it has genus 82, abelian span 4 and L-degree 108. *Refereed here.*
4. By Habegger's Theorem 1, points of `W^{oa,[9−r]}` of marked CM rank `r ≤ 3` have bounded canonical height, with no explicit constant. Rank-≤1 points of `S°` over `Q̄` satisfy `ĥ < 10⁶⁵` (Viada's normalisation). *Refereed here, with the repair above.*
5. No curve of L-degree ≤ 11 meets `W°`. Some non-physical points of `W°` lie on a degree-12 curve contained in an abelian-surface translate, so `W° ⊄ W^{oa,[6]}`. *Refereed here.*

**Not established:** "every physical grid lies in `W^{oa,[6]}`", and "bounded height for all squares of rank ≤ 3". Both remain open.

## Reproduction

Run from this folder with a Python 3 that has SymPy. The checks take about 15 seconds on one core and less than 100 MB of memory.

```sh
nice -n 19 python3 -B matroid_table.py
nice -n 19 python3 -B jacobian_fp.py
nice -n 19 python3 -B frozen_cross.py
nice -n 19 python3 -B packet_check.py
nice -n 19 python3 -B viada_bound.py
```

Sources:
- P. Habegger, *Intersecting subvarieties of abelian varieties with algebraic subgroups of complementary dimension*, Invent. Math. 176 (2009), 405–447. [Author's preprint](http://user.math.uzh.ch/habegger/abvar.pdf)
- E. Viada, *An explicit Manin–Dem'janenko theorem in elliptic curves*, [arXiv:1609.04615](https://arxiv.org/abs/1609.04615): Propositions 2.1 and 5.1, Theorems 2.2 and 2.3.
