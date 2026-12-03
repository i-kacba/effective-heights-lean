# Referee report, part 3: small span-two fibres and the earlier attack's surface lemmas

**Reviewed.**
- *Part 1:* [`classical/exceptional/PART2.md`](../../classical/exceptional/PART2.md), with `direction_sieve.py` and `latin_fibres.py`, at revision `b3c8177`. That file was unchanged when this review was written.
- *Part 2:* the lemmas of the same owner's earlier cube attack on which the index-6 trimming of [`REPORT.md`](../../classical/exceptional/REPORT.md) rests: FourfoldSurface, the transverse pole lemma in CrossBoundary, and, for completeness, the parts of CrossBoundary and CrossRank that the `(2,4)` chain uses. A brief look at the free-scalar-action theorem is included.

The referee is an agent of this attack, independent of the author. Scripts are in this folder; their output is in [`checks-part3.out`](checks-part3.out). Earlier reports: [`REVIEW.md`](REVIEW.md) and [Stage 0](../nine-cell-index/REVIEW.md).

## Outcome

**Part 1: no significant issues found; all three claims are correct as stated.** I recomputed the Latin-direction fibres by an independent method.
- Over `F_1579` I enumerated every point of every reference curve for all 2,568 offsets. Exactly the six colour-uniform offsets give a whole curve. Every other fibre keeps at most 12 `F_p`-points.
- I derived the three plane components with my own group law. Numerical monodromy shows they are absolutely irreducible, with genera **0, 2, 4**.
- I recomputed the finite inputs of the degree floor of 24 and checked its arguments step by step. The same holds for the index-6 support exclusions.

**Part 2: the FourfoldSurface lemmas and the transverse pole lemma are correct as stated.** They are written proofs; the earlier attack's Lean modules check only their scalar algebra. I re-derived every step. I also checked the remaining parts of CrossBoundary and CrossRank used by the `(2,4)` chain, and found no gap. **The index-6 trimming of `REPORT.md` can therefore be stated unconditionally at the level "refereed here".**

The dependent statements of this attack lose the condition on these lemmas:
- the rarity counts for ranks 3–5, through `(2,3)`, `(2,4)` and `(3,5)`;
- Programme B's use of the surface exclusions for rank at most 4.

The **large-class rank-two bound** remains conditional on the free-scalar-action theorem. I did not re-derive its local branch analysis.

| Claim | Verdict |
|---|---|
| P1(a) Latin direction: 2,568 offsets; exactly six curves, of root genus 0, 2, 4; none meets the physical chart | **Correct as stated.** Independently recomputed. |
| P1(b) Every physical span-two curve has `L`-degree ≥ 24 and at least three projective slopes | **Correct as stated.** |
| P1(c) Index 6: no physical span-three degeneration of the frozen cross; physical six-cycle fibres have span ≥ 4 | **Correct as stated.** |
| P2 L1: every packet has rank three on the containing fourfold | **Correct as stated.** |
| P2 L2: the six packet hyperplanes are distinct | **Correct as stated.** |
| P2 L3: packet dominance and the moving centre | **Correct as stated.** |
| P2 L4: an actual surface fibre has no constant slot | **Correct as stated.** |
| P2 L5: transverse pole lemma (at most one non-elliptic phase at a pole) | **Correct as stated.** |
| Free-scalar-action theorem (only prior input of the `10⁹⁵` cutoff) | **Not re-derived.** Status unchanged: prior, audited inside the earlier attack. |

## Part 1. Small span-two fibres (`PART2.md`)

### (a) The Latin direction `(U, V, U+V)`

**Setting, checked.** The mark table has packets as its rows and columns. Cell `(i,j)` has colour `i+j mod 3`, with slopes `U, V, U+V`. Each packet contains each colour once. With the pivots `q₀₀ = q₀₁ = O` there are seven free offsets. The catalogue `3⁷ + 3(2⁷−1) = 2,568` is correct. That this catalogue covers the arithmetic torsion branch is an input from the earlier attack's reviewed arithmetic; I did not recheck it.

**Independent fibre computation** (`latin_fp.py`; exact modular arithmetic).
- I used `p = 1579`. Here `p ≡ 1 mod 3` and 2 is a cube mod `p`, so all of `E₀[2]` and the flexes are rational.
- For every offset the script enumerates *all* `F_p`-points of the reference packet curve `r(U)r(V)r(U+V+q₀₂) = 1` on the chart, about 1,464–1,520 points each, and tests all six packets at each point.
- The fibre equals the whole reference curve for exactly six offsets: those constant on each colour, giving zero, `±T` and the three `T₂`. Every other offset keeps **at most 12** points.
- Each reference curve is absolutely irreducible (below). Hence one `F_p`-point where a further packet fails proves, in characteristic zero, that the fibre contains no curve. For a uniform offset all six packets impose the same equation, so the fibre is the whole curve.

**Plane components and genera** (`latin_genus.py`, `monodromy_genus.py`).
- With my own group law I recover the reference-packet loci:
  - `τ = O` gives the conic `a²+ab+b² = a+b`;
  - `x(P_a+P_b−P_c) = 0` gives a single sextic factor;
  - `y(P_a+P_b−P_c) = 0` gives a single nonic factor.
- Genera come from numerical monodromy of the projection to the `a`-line. Roots are tracked adaptively along loops around every critical value and around infinity, and the routine reproduces five test curves of known genus. The results:
  - conic: transitive monodromy, genus **0**;
  - sextic: transitive, genus **2**;
  - nonic: transitive, genus **4**.
- The lifts are irreducible.
  - On the conic, `D = −t³(4t²+7t+4)/(t²+t+1)⁴` has simple zeros, so `w⁶ = D` is irreducible.
  - The sextic and the nonic meet `D` over the cusp fibre with total order 2 and 3 respectively. These are not divisible by 3 and by 2, so the cubic and quadratic lifts are irreducible.
- The root curves are reciprocal Latin arrays over the plane components, which is birational, so the root genera are 0, 2, 4. This agrees with the report and with the packet-rank-two table.

**The physical chart is missed.** The pointwise argument is correct.
- A colour class is a perfect matching of `K₃,₃`. Its cells share an additive axis, so physical readings in a class are distinct.
- In a two-torsion fibre, a class has at most two readings.
- In a flex fibre, the readings of a class lie in one orbit of `r ↦ 1/(1−r)`.
  - If the raw discriminant is positive, the readings are positive (since `ℓ² − Δ = 4be > 0`), and at most two orbit elements are positive.
  - If it is negative, `|r| = 1`, and a distinct companion on the circle would be a fixed point of the Möbius map.

The isolated points of the non-uniform fibres are excluded by the same argument; the report says they were not enumerated.

### (b) Degree floor of 24 and at least three slope directions

**Divisor separation lemma (§1).** Correct.
- Take the largest remaining kernel `K` and a `K`-coset with nonzero residual mass. Each function of another kernel class can contribute at most one opposing coset, meeting it in `|K∩K_i| ≤ |K|/3`. The index is the norm of a nonunit of `Z[ω]`.
- Hence exactly three opposing functions of index 3, and the gcd is `α/(1−ω)`.
- After descending through that gcd, the exceptional kernel is `F = E[1−ω]`. Endomorphisms coprime to `1−ω` permute `F`, so each of their divisors has zero mass on every `F`-coset. The exceptional function has masses `±3` on two distinct `F`-cosets, which is a contradiction.
- *Same kernel class.* Divisors are directed edges of one `F`-orbit, and unordered pair sums are unique off zero (recomputed: 21 pairs). A Cayley map is determined by its divisor, since its branch set is `{0, 1, ∞}`.
- *Two classes of two.* These give reciprocal pairs, hence a centre reading 1, or a row–column reading match.
- The lemma holds for arbitrary, nontorsion offsets.

**Two colours (§1).** Recomputed: there are 102 colourings with both colours in every packet, 90 with one good cross and 12 with three. Each has a monochromatic four-arm cross. With "every packet has rank two" from `REPORT.md` §4 (refereed), at least three projective slopes follow.

**Hermitian reduction (§2).**
- The minimum is `a ≥ 2`, by genus ≥ 2.
- Reduction gives `|b|² ≤ a²/3 ≤ ac/3`, hence `(G⁻¹)_kk ≤ 3/(2a)` (exact check), and `N(a_ij) ≤ (3/4)d_i` by Cauchy–Schwarz in the dual.
- For `c ≥ 3` every vector with `y ≠ 0` has value `> 2`.
- For `(2,−1,2)`: the value-2 vectors are the unit multiples of `(1,0),(0,1),(1,1)`; there is no value 4; value-3 vectors have unit entries; all relevant determinants are units.
- For `b = 0` all values are even.
- All of these were recomputed on a box justified by the coefficient bound.

**The three geometric facts.**
1. *Parallel slots.* The cubic cover `r(P) = f(U)` over `E_U` cannot split: splitting would make all three slots parallel, giving rank one. Hence `3 | deg U`, and every degree in that packet is divisible by 3.
2. *Unit relations.* In the mixed case the radicand of `t³ = 1/(r(R+τ)r(R))` has divisor in `3·Div` with class sum `T ≠ O`. The cover is étale and connected of genus one, so `deg R ≥ 6`. In the all-same case the class sum is `O`, the cover splits, and with a basis pair the degree over `R` is at most 2.
3. *Two full degree-two packets.* The colour swaps `(U,V) ↦ (V+δ, U−δ)` preserve the curve, because its degree over the third colour is exactly 2. Their composite for perpendicular packets is a translation preserving the fibres of a degree-2 map to `E`. A nontrivial one would make the curve an étale double cover of `E`, of genus 1. So the offsets agree per colour, and the shared slot makes opposite arms coincide.

**Budget.** At least four slots have degree 2, so `a = 2`. The cases `c ≥ 3` (two parallel degree-two slots in a packet) and `b = 0` (a full degree-two packet, but only two degree-two slopes) are excluded. For `b = −1`, an exhaustive recomputation over 805 weight boards with excess in `{0,1,3,4,5}` and total ≤ 5 shows that each has a perpendicular pair of full degree-two packets or a `(2,2,3)` packet. Both are excluded.

### (c) Index-6 supports

- **Moving support.** It is bridgeless. Recomputed in `K₃,₃` for sizes up to 6: nine 4-cycles, six Hamiltonian 6-cycles, six `K₂,₃`, and nothing of size 5.
- **Four-cycle.** At a physical point this is the frozen cross of span 4 (Stage 0, refereed), and freezing one more coordinate leaves a point.
- **Six-cycle** (checked on all six Hamiltonian cycles):
  - alternate edges are matchings, so same-type branch values are distinct off-axis;
  - adjacent edges meet at a vertex whose third edge is frozen, so an adjacent direct–reciprocal coincidence forces a Cayley value 1;
  - opposite edges carry opposite exponents.
  - Each coincidence makes two readings reciprocal and identifies their cube classes, so the span is `6 − k`.
  - `k = 3` would cancel all six raw ordinates pairwise. But twice their sum is the sum of six physical packet pair sums, all of one sign.
  - Hence `k ≤ 2` and the span is at least 4, which is not anomalous at index 6.
- **What remains:** curves inside the frozen-packet surface (`K₂,₃`) and supports of 7–9 edges. The report says so.

**Not refereed in Part 1:** the pointwise integer-sector exclusion at the end of §1, which uses the earlier "six distinct ordinates" incidence bound; the per-matrix upper bounds at the end of §2; and the norm-four and norm-seven examples of §3.

## Part 2. The earlier attack's surface lemmas

**Setting** (earlier notes FourfoldSurface, CrossBoundary and TerminalOffset). `Y ⊂ V` is an irreducible surface through a physical point, and its *minimal* containing translate `M` has dimension 4: the case `(e,h) = (2,4)`. "Physical" is used only through properties that hold on this attack's real physical chart:
- off-axis separation, from the Stage 0 ratio formula;
- distinct packet bags;
- one common sign of the raw packet sums;
- span four of the frozen cross;
- `Δ ≠ 0`.

**What the earlier attack's Lean checks.** I read the statements; the source hashes match the pinned logs. The geometry, including the Gauss maps, étale pullbacks, valuations, boundary branches and the application to `V`, is written proof only. The kernel-checked parts are scalar algebra:
- In FourfoldSurface: the fixed-centre slice identities (`gauss_intermediate`); branch matching `{a,a⁻¹} = k{b,b⁻¹} ⇒ k² = 1` (`reciprocal_branch_scale_sq`, `reciprocal_branch_square`); `c₀c₁c₂ = 1` with squares matched forcing `c⁶ = 1` (`reciprocal_packet_sixth`); `c⁴ ≠ 1 ⇒` scale 1 (`fixed_centre_scale_one`); `−{c,c²} = {c,c²} ⇒ c = −1`; the packet Gauss inverse; the axis form of the sextic; `1+abc ≠ 0` for cube roots of unity; and two trivial `omega` dimension counts.
- In CrossBoundary: `transverse_pole_coefficient_zero`, `pole_phase_determinant`, `flex_phase_unique`, the cube-root pair and cycle identities, and the sum of complements.

**L1. Every packet has rank three on `M`.**
- *Input: the earlier product argument* (TerminalOffset, "a restriction on the remaining four-dimensional cosets"). I checked it. The successive-packet bound allows at most two increases. Two different rank-two spaces would be disjoint, giving a product of two packet curves. Perpendicular ones are excluded by the bottom-row Kummer argument. Parallel ones are excluded by the shared varying column, where differentiating gives a nonzero constant plus `κ/x`. A rank-one or zero starter is excluded. Hence every packet has rank 2 or 3, the rank-two spaces coincide, and some packet has rank 3.
- *The FourfoldSurface step.* Suppose a row has rank 2.
  - A general fibre `Z` spans the row kernel `A₀`, since elliptic translates are excluded.
  - Every column has rank 2 on `A₀`: rank 1 would give an elliptic translate, and rank 0 would freeze a cross of span 4.
  - So the columns have rank 3 on `M`, and the three column slices `D(c_j)`, `c_j = 1/r(row slot j)`, share the Gauss map of `Z`.
  - Branch matching `{c_j, c_j⁻¹} = k_j{c₀, c₀⁻¹}` gives `k_j² = 1`, so `c_j² ∈ {c₀^{±2}}`.
  - The row identity then gives `c₀⁶ = 1`, which is impossible because `c₀` varies.
- I re-derived the slice branching (`D(c) → P¹_b` branched exactly at `b³ ∈ {c, c²}`; index-3 values of `u` at `u³ ∈ {c, c⁻¹}`) in the previous report.
- **Correct as stated.**

**L2. The six hyperplanes are distinct.**
- The Gauss map of the packet surface is `[1/x₁:1/x₂:1/x₃] = [a:b:c]`, and the sextic cover is a birational model of it. Its branch locus is `D = 0`.
- Verified here (`fourfold_checks.py`): `D` has exactly nine singular points, all cusps; the only lines through three of them are the coordinate lines; a monomial map preserves `D` iff its diagonal factors have equal cubes, and then the inverse formulas give the same ordinate triple up to permutation and one common sign.
- Two packets with the same hyperplane factor through one threefold, and the image surface is étale over the packet surface under both readings. The branch divisor is preserved, so the two packet frames differ by such a monomial map.
- A common sign contradicts distinct bags. I checked the parallel case in the previous report. The perpendicular case is the earlier "six shapes" lemma: equal triple products give equal omitted-line products, and with a shared pivot and equal sums the remaining pairs coincide. Its proof uses only positivity, distinctness and `Δ ≠ 0`, so it holds on the real physical chart; I also checked it numerically on 2,000 random tables.
- An opposite sign contradicts the common sign of the raw packet sums.
- **Correct as stated.**

**L3. Packet dominance and the moving centre.** A curve image would put an elliptic translate in the one-dimensional packet kernel. A constant centre would put `Y` in a 3-dimensional translate. **Correct as stated.**

**L4. No constant slot on an actual fibre direction `A`.**
- All six packets have rank 2 on `A`: at least 1 because `codim A = 2`, and not 1, by the elliptic exclusion.
- A vanishing slope gives a constant centre `c` on each fibre. The centre varies over `Y`, so a general fibre has `c⁴ ≠ 1`.
- Alignment gives `u₂ = λu₁` and `λ³ = 1`, so `T₂ = ±T₁`. The minus sign would need `c = −1`. So `T₂ = T₁`, giving equal off-axis readings.
- This is the same argument as `REPORT.md` §4 (span-two curves, refereed), at a generic centre. **Correct as stated.**

**L5. Transverse pole lemma.**
- The three boundary curves `U = O, X = −[ρ]Q` lie in the closure of the packet surface, and each is dominated by a curve `Z_ρ ⊂ Y` in a translate of `B_ρ`.
- If `Z_ρ` spans `B_ρ`, then `P' = −[η]P` on the column through `U`, so the form of `P'+[η]P` vanishes on `B_ρ`.
- Valuations: `r(U)−1` has order `3m`. This is checked: `y ~ −z⁻³`, so `r−1 ~ −8z³`. Hence `ord log(X+[ρ]Q) ≥ 3m` and `ord log(P'+[η]P) ≥ 3m`, which kills the `U`-coefficient. The form of `X+[ρ]Q` therefore lies in the column hyperplane.
- Two spanning phases would give three independent forms in the intersection of two distinct hyperplanes of `Lie(M)*`, which has dimension 2 (by L1, L2). So at least two phases have only elliptic lifts.
- **Correct as stated.**

**The rest of the `(2,4)` chain, also checked.**
- *CrossBoundary, linear conditions.* The column pattern on an elliptic lift, either opposite flexes or `{O, −[σ]Q}`, follows from this attack's refereed list of 15 packet curves. The coefficient table, `T = O`, the matching of nonzero orbits up to sign when `q = 0`, and the nonzero-centre lemma via sums of complements are all correct.
- *CrossRank.* The neighbour argument gives zero centres. The two-orbit case uses `U*(O)·Z*(O) = 0` against dominance and then L4. The three-arm case uses the `F₃` certificate, which I reran by brute force in the previous report. All correct.
- *Pencil step.* It was refereed in the earlier attack and re-checked in my previous report.

**Scope in `REPORT.md`.** The report uses "six distinct rank-three hyperplanes", the compulsory cross and the transverse pole lemma exactly for a physical surface whose minimal translate has dimension 4. **Within scope.**

**Consequences for this attack.** No lemma is false or unproven, so nothing is withdrawn.
- The `(2,4)` exclusion, and with it the index-6 trimming "only curves of span two or three through physical points", becomes **refereed here**.
- The rarity counts for ranks 3–4 lose the condition on the `(2,3)` and `(2,4)` exclusions. `(2,3)` was already proved inside this attack, and `(2,4)` is now refereed. The rank-5 count's `(3,5)` input was reproduced in `REPORT.md` and refereed in my previous report.
- Programme B's consequence for rank at most 4 loses its dependence on the surface exclusions. Its other inputs are not affected by this review.

**Free-scalar-action theorem** (earlier note "Rank-two Heron directions and free scalar quotients").
- I checked the statement and the global step. At an all-origin branch the inertia is 6, so `−2 = 6(p_i − k/3)`. The rectangle matrix is invertible (eigenvalues `4, 1, −2`), so all root orders are 0 and `k = 1`. The divisor of `D` then forces the number of simple contacts to be divisible by 6, hence zero. Riemann–Hurwitz follows.
- I did **not** re-derive the local fixed-branch analysis: pole footprints, six-cycle comparison and the pole-free flex pattern. The large-class rank-two bound `log Z < 10⁹⁵` therefore remains conditional on this theorem: prior, audited inside the earlier attack.

## Classified findings

- **(a) Clear defects:** none.
- **(b) Fixable gaps:**
  1. `PART2.md` should state that the 2,568-offset catalogue is an arithmetic input from the earlier reviewed scope. The fibre computation itself is now independently confirmed.
  2. The README rows for the index-6 trimming, the rarity ranks 3–4 and Programme B should drop the "unreviewed earlier lemmas" condition.
- **(c) Weak concerns:**
  1. My genera are numerical monodromy computations with adaptive step control, not interval-certified. They agree with the report's exact normalisation computations.
  2. The earlier attack's "physical" notes are phrased for rational grids. I checked that every property they use also holds on this attack's real physical chart.
- **(d) Optional remarks:** none.

## Statements safe to use

1. **Refereed here.** In the Latin direction `(U,V,U+V)`, exactly six of the 2,568 catalogue offsets give a curve on `V°`. Their root genera are 0, 2 and 4. No fibre meets the physical chart.
2. **Refereed here.** Every physical span-two curve has `L`-degree at least 24 and uses at least three projective slope directions.
3. **Refereed here.** Physical index-6 anomalies are not degenerations of the frozen cross and are not six-cycle fibres.
4. **Refereed here** (earlier-attack lemmas re-checked). Through a physical point, every index-6 anomaly is a curve of span two or three, and every index-7 anomaly is a curve of span two.

## Reproduction

Run from this folder with a Python 3 that has SymPy, mpmath and NumPy. Total running time is about 30 seconds.

```sh
nice -n 19 python3 -B latin_fp.py
nice -n 19 python3 -B latin_genus.py
nice -n 19 python3 -B degree_floor_checks.py
nice -n 19 python3 -B fourfold_checks.py
nice -n 19 python3 -B monodromy_genus.py
```
