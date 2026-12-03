# Referee report: an effective Habegger argument for the nine-mark fourfold (Parts 1 and 2)

**Reviewed:** the following files in [`classical/explicit-habegger/`](../../classical/explicit-habegger/).

| File | SHA-256 prefix |
|---|---|
| `REPORT.md` (Part 1) | `e4110d3b28bca40f` |
| `check.py` | `e3ed4b6b9f8b16f6` |
| `PART2.md` | `4442e5ffdb29449d` |
| `coordinate_orbits.py` | `8271db2bb95a0f28` |

The hidden `.part3-*` files in that folder are not covered. The referee is an agent of this attack, independent of the author. All verification scripts and outputs are in this folder. Reruns of the author's scripts, both of which pass, are in [`author_replay/`](author_replay/).

## Outcome

**Part 1 is correct and proved.** The caps are 2.57·10⁹ (index 6, rank ≤ 3) and 2.21·10⁹ (index 7, rank ≤ 2) on the sum of the nine canonical heights. They rest on three published theorems, each used within its hypotheses: Yuan's arithmetic Siu theorem, Zhang's successive minima and Viada's height comparison. I recomputed every input and constant independently.

The cap holds off a proper Zariski-closed set Z_s. Z_s is the union of the supports of up to about 10²¹² (s = 6) or 10²⁴⁸ (s = 7) small sections. They exist by Yuan, but their multiples, degrees and equations are unknown. **No physical square is known to lie outside Z_s.**

**Part 2 has four pieces.**

1. **The audit of the Part 1 chain is correct.** The unknown power n cancels and affects only the support.
2. **The coordinate-orbit bounds are correct but vacuous for the problem.** These are 2 log Z < 19.83 / 17.3, H < 3.85 / 2.58, and 2 log e < 1.15 for the squares surface. A point is "selected" by Φ = 40π_I only if its six or seven retained marks carry at most 3s/1600 (< 1.4 %) of the total height. An elementary Cayley-decoder inequality forces them to carry at least about half of it on the whole chart. So the selected sets have bounded height **for elementary reasons, whatever the rank, the relation lattice or the field**. They contain no physical square of height above that scale, and none at all once the published search is used.
3. **The new root transfer 2 log Z ≤ 2ĥ_M + 6 log 3 + 8 log 2 is correct and useful.** It replaces Part 1's Prior comparison.
4. **The sharper first-layer caps are correct.** They are 6.23·10⁷ / 2.45·10⁷ over Q̄, and 4.79·10⁷ / 1.85·10⁷ for rational marks on one twist. Like Part 1, they hold off an inexplicit closed set.

| Claim | Verdict |
|---|---|
| **P1 §4.** Caps 2.57·10⁹ and 2.21·10⁹ on V \ Z_s | **(a) Proved.** Exact rational re-derivation. Scope wording needs (b1). |
| **P1 §1.** Formula (1) and degree 472,392 | **Correct.** Independent point counts: 13 Eisenstein matrices and all 126 projections. |
| **P1 §2.** θ₆ = 4/37, θ₇ = 7/44, (2)–(4), failure at index 5 | **Correct.** Recomputed. |
| **P1 §3.** Rounding at Q = 40 and the height gap | **Correct.** Z[ω]-relations modulo torsion; torsion handled. |
| **P1 §5–6.** Algorithm for the full open sets | **Correct in principle.** Habegger's Proposition 5 is applied in the right direction. Nothing is evaluated. |
| **P2 audit.** Yuan → numbers | **Correct.** Model, metrics and comparisons are valid. The number is independent of n; the open set depends on the chosen sections. |
| **P2 §1–2.** n = 1 sections, supports on the boundary, component census | **Correct.** Identities checked symbolically. Counts 50 / 16 / 12 recomputed. |
| **P2 §3.** Doubling map (5) and comparison (6) | **Correct.** Symbolic, resultant 3⁹, local bounds, 88 numerical points. |
| **P2 §3.** 2 log Z < 19.83 / 17.3, all-selector 2 log Z < 21 | **Arithmetic correct. Meaning: vacuous; see (b3).** The rank hypothesis is not used. |
| **P2 §3.** Root transfer (8) | **Correct.** Arms identity verified. It resolves (b2). |
| **P2 §4.** First-layer caps 6.23·10⁷ / 2.45·10⁷ and 4.79·10⁷ / 1.85·10⁷ | **Correct**, off an inexplicit closed set as in (b1). |
| **P2 §5.** Formula (9), θ₂ = 1/10, squares orbit 2 log e < 1.15 | **Arithmetic correct.** The squares input geometry was not re-derived. The orbit statement is vacuous like (b3). |

## 1. Part 1, section 4, and the Part 2 audit: from Yuan to the numbers (item 1)

The passage is a chain of proved inequalities. **Yuan is used only to produce a small section.** Neither n nor the section enters the number.

1. **Model and metrics.**
   - X is the flat closure, over the ring of integers of a field of definition, of the graph of Φ|_V in P^{N₁} × P^{N₂}. The factors are the Segre spaces of the integral plane-cubic model E₀: y² = x³ + 16.
   - A = 3Φ^*L and B = 3M are the restrictions of the two O(1)'s.
   - The metrics are Fubini–Study (Euclidean) at infinity. At finite places the model gives the max norm.
   - So h_Ā(P) = h₂(ΦP) and h_B̄(P) = h₂(P), which are exactly Viada's h₂. Proposition 2.1 therefore applies: |h_Ā − 3ĥ_L∘Φ| ≤ s·C_E and |h_B̄ − 3ĥ_M| ≤ 9C_E, with C_E < 8.2897 < 9.
2. **Viada's normalisation.** Her text is inconsistent: §2.1 says "one third" of the usual height, and the proof of Proposition 5.1 says "3 times". Only ĥ_Viada = 3ĥ_(O) per factor is compatible with Proposition 2.1, because h₂ ~ (3/2)h(x). This is the report's reading. See [`comparison.gp`](comparison.gp) and its [output](comparison.out): on 42 points over quadratic fields, |h₂ − 3ĥ_(O)| ≤ 1.21. PARI's number-field `ellheight` must be divided by the field degree.
3. **Hypotheses of Yuan's Theorem 2.2.** I checked arXiv math/0612424. The theorem needs both bundles *ample* in Zhang's sense: generically ample, relatively semipositive (semipositive curvature and nef on special fibres), and horizontally positive. For F̄ = Ā_ε(1+λ) and Ḡ = B̄_ε(1):
   - the generic bundles are positive combinations of the nef A and the ample A + B;
   - Fubini–Study pullbacks from P^N over Z are semipositive and vertically nef;
   - the shifts add k·c·deg > 0 to ĉ₁(·|_Y)^k on every horizontal Y.

   So the hypotheses hold. This is why Ḡ carries the shift (1).
4. **The intersection identity and its terms.** I re-derived F̂⁵ − 5F̂⁴Ĝ = Â_ε⁵ − 5Â_ε⁴B̂_ε + 5λΔ − 20A_ε³B_ε. The bounds on the terms are:
   - Â_ε⁵ ≥ 0, since the bundle is nef.
   - Â_ε⁴B̂_ε ≤ (1+ε)⁴(m+ε)·H_gr, by monotonicity for nef bundles, since (1+ε)J̄ − Ā_ε = B̄ and (m+ε)J̄ − B̄_ε = mĀ.
   - H_gr = Ĵ⁵ ≤ 5J⁴·μ_J̄(X), by Zhang applied to J̄(c) with c → 0.
   - J⁴ ≤ (R+1)⁴D.
   - μ_J̄(X) ≤ 255,258, from dense root-of-unity points with h₂ < 5 per coordinate.
   - Δ is purely geometric and comes from (1).

   No arithmetic intersection number is computed exactly; all are bounded.
5. **Bigness and the cap.** Strong bigness gives bigness, which gives a nonzero strictly small integral section σ of some multiple n(F̄ − Ḡ). Off supp σ the finite norms are ≤ 1 by integrality and the infinite norms are < 1. So n(h_Ā − m·h_B̄) ≥ −nλ. Divide by n, then apply the comparisons and the rounding gap h_Φ ≤ 3sH. The result is H ≤ [λ + 9(s + 9m)]/[3(m − 3s)].
6. **Independence of n.** The **number** is independent of n and of σ. The **open set** V \ ∪_Φ supp σ_Φ depends on which small sections are chosen. The canonical choice is the complement of the union over Φ of the arithmetic base loci, the common zeros of all small sections of all multiples. That is independent of choices, but this argument does not compute it. In every version Z_s is inexplicit, and the existence of a dense open set with this cap is what is proved.

Every constant was re-derived in exact rational arithmetic in [`constants.py`](constants.py) ([output](constants.out)): H_gr ≤ 8.228·10²⁶, Δ > 2.659·10¹⁷, shift threshold 1.3304·10¹¹, caps 2.5672·10⁹ and 2.2005·10⁹.

**Answer to item 1: (a) proved.** The published inputs are Yuan's Theorem 2.2, Zhang's Theorem 5.2 and Viada's Proposition 2.1. The refereed model of V is also used.

## 2. Part 1, section 1: intersection form (item 2)

Independent check in [`fibre_degrees.py`](fibre_degrees.py) ([output](fibre_degrees.out)). I count the points of a general fibre Y_K of V with Ψ(P) = Q for random Q over F_p, p = 1,000,003. The count is the vector-space dimension of a zero-dimensional ideal in Singular. The ideal holds the Cayley torus, the Kummer equations and the chord–tangent equations for Ψ. No differential forms or characters are used.

- 13 matrices with i = 1 to 4 and coefficients 1, −1, ω, ω², 2 all agree with 3⁵·Σ_{J⊔K cotree}|det Ψ_J|²: for example 1215 = (4+1)·243 for 2e₈ + e₅. **No cross terms appear.**
- All 126 coordinate 4-projections: 81 have degree 243, and 45 have empty generic fibre.
- Hence M⁴·[V] = 24·81·243 = **472,392**.

## 3. Part 1, sections 2–3 (items 3–4)

See [`margins.py`](margins.py) and its [output](margins.out). My own cotree enumeration reproduces the (u_I, v_I) tables, with θ₆ = 4/37 and θ₇ = 7/44. At s = 5 the nine frozen crosses have (0,32), so the margin vanishes as it must. Also θ₈ = 5/24.

On random complex frames, identity (2) holds to 10⁻²⁰, ratio (3) is the weighted average of u_I/v_I, and bound (4) holds. The minimum u_I is 8 or 21, which justifies S₄ ≥ 8.

**Rounding.**
- The frame lies in the complex span of the Z[ω]-relations modulo torsion, inside the kernel of the Hermitian Néron–Tate Gram matrix.
- Torsion has height 0, so it is absorbed.
- Only Φ must be integral, and it is a genuine homomorphism.
- Weyl's inequality gives the δ windows, and the box |a|,|b| ≤ 46 holds.
- Simulation: height gap ≤ 1.41 against the bound 3s, and |σ − 40| ≤ 1.22.

## 4. Part 1, sections 5–6 (item 5)

**The algorithm is correct in principle.** I checked Habegger's preprint: Proposition 5, via Lemmas 22–25 and Ax's theorem, says that v_Y(φ₀) = 0 for some φ₀ ∈ Hom(A,B)*_R implies Y(C) ∩ X^{oa,[dim B]} = ∅. That is exactly the direction used to drop components.

Testing orthonormal frames suffices, because v vanishes at gU iff it vanishes at U. The descent terminates: depth ≤ 4, finite branching, and the decidable smallness test (10).

**Not evaluated:**
- the multiples n and the equations of the small sections;
- the components of their supports;
- the rank tests and margins on those components;
- their Chow heights;
- the recursive maximum.

The size remarks (6.447·10²⁰·n and 8.94·10³¹·n) and the coarse bound 3·10⁴⁰ check out. Independence of the twist class is correctly stated.

## 5. Part 2

### 5.1 Sections and supports (Part 2 §§1–2)

Checked symbolically in [`part2_checks.py`](part2_checks.py) ([output](part2_checks.out)).

- On the packet, (y_p + y_q) = −(y_p y_q + 16)/y_j = −(y_p + 4)(y_q + 4)/(y_j − 4) and r_j r_p r_q = 1. So g_j is regular on the compact image, and its affine zero set is (P_p, P_q) = (T,−T) or (−T,T).
- The exponent bookkeeping of S in (2) gives 3(1600 − m) on retained slots and −3m on omitted ones, a section of a bundle isomorphic to 3(L_Φ − mM).
- The supports (4) lie in {P = O, ±T}, so **all of them are on the boundary** and miss the physical chart. This follows trivially from the equations.
- I independently recounted 50 bridgeless edge sets of K₃,₃ (possible flex supports). Non-forest supports number **16** (s = 6) and **12** (s = 7), as reported. The flex-cycle counts 12/8 and 8/6 come from the author's rerun.
- The origin- and flex-component spans and anomaly tests were checked against Habegger's inequality: span 6 is not anomalous at s = 6 or 7; span 5 is anomalous at s = 6 only; span 3 is anomalous at both.
- The forest test is sound. A cycle in J ∩ K gives a positive-dimensional fibre of π_I inside a coset of codimension s, which is anomalous at index s. A forest gives the decoder.

### 5.2 Doubling map and the comparison (6) (Part 2 §3)

- **Doubling map.** Symbolically, r(2P) = (2r−1)³/(r(2−r)³), that is, [U:V] ↦ [V(2U−V)³ : U(2V−U)³].
- **Resultant.** The resultant of the two forms is 3⁹, so the reduction is good away from 3.
- **Local bounds.**
  - 3-adic: (2t−1) + 2(2−t) = 3, so the image norm lies in [|3|³, 1].
  - Archimedean: the image sup norm of a unit vector lies in [1/2, 27]. Sampling 920,000 points gives [0.584, 27]. The written endpoint argument is correct.
- **Telescoping.** This gives −c_− ≤ 3ĥ_O − h(r) ≤ c_+, with c_− = log 3 + (log 2)/3 and c_+ = log 3. Using 3(T) ~ 3(O) makes the limit 3ĥ_O.
- **Numerical test.** See [`part2_heights.gp`](part2_heights.gp) ([output](part2_heights.out)). On 88 points over quadratic and cubic fields, 3ĥ_O − h(r) ∈ [−0.823, 0.800] ⊂ [−1.330, 1.099].

### 5.3 What "points selected by these matrices" means (Part 2 §3)

**Selection.** A point P of rank ≤ 9 − s is assigned Φ = 40π_I when some orthonormal frame U of an s-dimensional subspace of its annihilator R_P ⊗ C satisfies round(40U) = 40π_I. Here R_P is the module of Z[ω]-relations modulo torsion. Each entry of U must be within about 1/(40√3) ≈ 0.014 of the coordinate frame π_I.

In lattice terms, R_P must contain, up to this tolerance, relations N·e_i + v_i for each retained i ∈ I, with v_i supported on the omitted slots J and ‖v_i‖ ≲ N/70. That is, each retained mark is, up to torsion, an N-th division of a small combination of the omitted marks. The necessary condition used is the rounding inequality h_Φ ≤ 3sH, i.e. **H_I ≤ (3s/1600)·H**: the retained marks carry at most 1.125 % (s = 6) or 1.31 % (s = 7) of the total height.

**Why this is empty at large height.**
- On the whole Cayley chart, every point of V (any rank, any field) satisfies h(r_j) ≤ h(r_p) + h(r_q) for each omitted j. This holds because r_j = (r_p r_q)⁻¹ at the packet vertex.
- With (6), this gives H ≤ 2H_I + |J|(2c_− + c_+)/3. The retained marks always carry at least (H − 3.76)/2 of the height.
- The two inequalities together force H < 3.85 (s = 6) and H < 2.58 (s = 7).

**Consequences.**
- No rank hypothesis, relation-lattice information or arithmetic is used. The words "ranks at most 3 / 2" in the Part 2 outcome are idle.
- No mark is forced to be torsion. The set is empty above that height because of this elementary height comparison.
- For physical squares the selected set satisfies 2 log Z < 19.83 (s = 6), < 17.3 (s = 7), and < 21 for all coordinate selectors. That lies inside the range of the published exhaustive search (2 log Z ≤ 27.6). So the coordinate sectors contain **no physical square**, and above that scale **no point at all**. They hold no information about squares of rank ≤ 3 that are not assigned a coordinate matrix — and every square of large height is assigned a non-coordinate matrix.
- The squares-surface orbit is the same. Selection needs H_I ≤ (3/64)·H, while the four other abscissae have height ≤ H_I + (4/3)·log 2 each. So H < 4.84 and 2 log e < 1.15 for elementary reasons.

### 5.4 Root transfer (Part 2 (8))

The normalised abscissae are w_i = x_i/4, which up to a common scalar are the arm products u_i of the grid dictionary. The arms matrix satisfies C² + C = 2I + 2J; this was checked, and also on random root vectors. Hence [c_i²] = [∏_{j∈N[i]} w_j] projectively, and 2 log Z ≤ Σ h(w_i). Together with w³ = r/(r − 1)² and (6):

> **2 log Z ≤ 2ĥ_M(P) + 6 log 3 + 8 log 2** (≈ 2ĥ_M + 12.14).

This is self-contained given the refereed grid dictionary. It **replaces** Part 1's Prior comparison. Part 1's physical bounds become log Z < 2.57·10⁹ + 6.1 and 2.21·10⁹ + 6.1.

### 5.5 Sharper first layer (Part 2 §4)

I recomputed the caps independently (see [`part2_checks.py`](part2_checks.py), section E). The method is Δ ≥ e_*(1 − m/ρ) − loss, with u_min = 8 and 21.

| Setting | s = 6 | s = 7 |
|---|---|---|
| Q = 75, m = 70 / 89, complex frames, points over Q̄ | 6.2285·10⁷ | 2.4437·10⁷ |
| Q = 65, m = 52 / 67, real frames | 4.7880·10⁷ | 1.8436·10⁷ |

The real-frame version applies to **rational marks on one rational twist**. There the conjugation argument makes the annihilator the complexification of a real (integer) span, integer rounding has squared error 9s/4, and δ² ≥ 9s/4 holds for δ = 15/4 and 4. Both versions hold off the supports of small sections for their own finite matrix families. Those supports are inexplicit, as in (b1).

### 5.6 General theorem and squares surface (Part 2 §5)

Formula (9) is the weighted version of (1). The proof is the same, and the hypothesis stated (distinct product characters) is the right one.

For the squares surface, with 15 pairs of degree 16, (9) gives L_Φ² = 32·det(ΦΦ^*), L_Φ·M = 80‖Φ‖²_F, M² = 480 and θ₂ = 1/10. The arithmetic is checked, and (1/10)·13⁴/19² = 7.91 > 7. The squares geometry (pair degrees, sign characters) was taken from the squares reports and not re-derived here.

## Findings

### (a) Clear defects

None found in either part.

### (b) Fixable gaps

- **(b1) Scope of Z_s** (Part 1 and the Part 2 first-layer caps). State outright, in every summary:
  - Z_s is a union of supports of up to about 10²¹² or 10²⁴⁸ small sections, with no bound on their degree;
  - it depends on the choice of sections, with a canonical but uncomputed minimal version;
  - it is not known to lie in the anomalous locus;
  - it is non-empty: for example it contains monomial curves of exact rank 3 and unbounded height, w_ij = t^(a_ij) with rows (1,1,−2), (1,1,−2), (−2,−2,4);
  - no physical square is known to avoid it.

  The §4 title "off explicit-type section supports" should be reworded.
- **(b2) Root transfer in Part 1.** Part 1 still uses the Prior comparison 2 log Z ≤ 3ĥ_M + 27. **Resolved by Part 2 (8)**, which is proved here. Part 1 should switch to it.
- **(b3) Meaning of the coordinate-orbit bounds** (Part 2 outcome and §3, and the squares orbit). Part 2's own disclaimers ("a statement about these coordinate quotient sectors, and does not apply to a general annihilator frame") are correct but too weak. Without the following, a reader would take "2 log Z < 20 … below the project benchmark 27.6 … for ranks at most 3" as progress on rank ≤ 3 squares. Replace it with:
  - the coordinate sectors are empty above H ≈ 3.85 / 2.58 (cube) and 4.84 (squares) for any point, by the Cayley decoder;
  - the rank hypothesis is not used;
  - the sectors contain no physical square;
  - they do not bear on any square that is assigned a non-coordinate matrix, which includes every square of large height.

### (c) Weak concerns

- Zhang's inequality is applied to the unshifted J̄, which is not strictly horizontally positive. Use J̄(c) with c → 0; the bound is unchanged.
- Viada's text is inconsistent about its normalisation of ĥ; see section 1 above. The report's reading is the only one compatible with Proposition 2.1, and my numerical check supports it.
- The squares-surface inputs (pair degrees 16, sign characters, the parametrisation [r:t:z]) were not re-derived here.
- The hidden `.part3-*` files are unreviewed.

### (d) Optional remarks

- λ could be taken as the threshold itself rather than a multiple of log 2. The Part 1 caps would then be 2.46·10⁹ and 2.11·10⁹.
- A one-line explanation of horizontal positivity under the metric shifts would make the use of Yuan self-contained.

## Statements safe to put in the README

> **Explicit cap off an inexplicit closed set** (Stage I; written proof, refereed).
>
> For s = 6 (resp. 7) there is a proper Zariski-closed Z_s ⊊ V. It is a union of supports of arithmetically small sections supplied by Yuan's arithmetic Siu theorem; it is not computed, its degree is not bounded, and it is not known to lie in the anomalous locus. Every P ∈ V(Q̄) \ Z_s whose nine marks span End(E₀)-rank ≤ 3 (resp. ≤ 2) has ĥ_M(P) < 2.57·10⁹ (resp. 2.21·10⁹). Here ĥ_M is the sum of the nine canonical heights in the ½h(x) normalisation, and the bound is independent of the twist class.
>
> For rational marks on one twist, a different inexplicit closed set gives the sharper bounds 4.79·10⁷ (resp. 1.85·10⁷).
>
> For a physical square, 2 log Z ≤ 2ĥ_M + 6 log 3 + 8 log 2. So a physical square of marked rank ≤ 3 (resp. ≤ 2) outside Z_s has log Z < 2.57·10⁹ + 7 (resp. 2.21·10⁹ + 7), or the sharper values above off the corresponding set.
>
> **No physical square is currently known to lie outside these sets.** A terminating algorithm that would replace Z_s by the complement of V^{oa,[s]} is described but not run.
>
> Published inputs: Yuan, Theorem 2.2; Zhang, Theorem 5.2; Viada, Proposition 2.1. Verified in `reviews/explicit-habegger/`.

> **Coordinate sectors are trivial** (elementary, refereed).
>
> On the Cayley chart every point of V satisfies ĥ_M ≤ 2ĥ_I + 3.76 (s = 6) or ĥ_M ≤ 2ĥ_I + 2.51 (s = 7) for the retained marks I of the matching selectors, by the Cayley decoder. Hence points assigned a coordinate rounding matrix 40π_I have ĥ_M < 3.85 (s = 6) or < 2.58 (s = 7), whatever their rank, and contain no physical square. The analogous statement holds for the squares surface. These bounds say nothing about squares outside these sectors.

## Reproduction

Run from this folder. The checks need PARI/GP 2.17, Singular (`elim.lib`; set `SINGULAR` to its path), and Python with SymPy and mpmath (`python3 -m venv .venv && .venv/bin/pip install sympy`).

~~~sh
nice -n 19 .venv/bin/python fibre_degrees.py > fibre_degrees.out   # formula (1), 472,392
nice -n 19 .venv/bin/python margins.py       > margins.out         # Part 1 sections 2-3
nice -n 19 .venv/bin/python constants.py     > constants.out       # Part 1 section 4 constants
nice -n 19 gp -fq comparison.gp              > comparison.out      # Viada comparison sanity
nice -n 19 .venv/bin/python part2_checks.py  > part2_checks.out    # Part 2 identities, selection, counts, caps
nice -n 19 gp -fq part2_heights.gp           > part2_heights.out   # Part 2 comparison (6)
nice -n 19 python3 -B ../../classical/explicit-habegger/coordinate_orbits.py > author_replay/coordinate_orbits.out
nice -n 19 python3 -B ../../classical/explicit-habegger/check.py             > author_replay/check.out
~~~
