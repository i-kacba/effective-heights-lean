# Lean migration and resumption

## State at the pause

`main` pins Lean, Mathlib and Tau Ceti at `v4.36.0`.
The audited library includes `EffectiveHeights.Squares22.congruent_canonical_height`.
The rank-one headline still takes `RankOneDeepInputs`.
The standalone squares proof still takes the height specification and
the pole-order subgroups.
[Library index](../EffectiveHeights/INDEX.md) ·
[Audited bridge](../EffectiveHeights/SquaresRankTwo/TauCetiHeight.lean)

- `lean-pin-experiment` at `ca57550` preserves the initial port and report. Keep it while existing report and source links use the branch name.
- `lean-v4.36-gate` at `0fe1391` contains the validated full-library port merged into `main`. Its commits are retained on `main`, so the branch can be deleted.

## Resume with the two canonical-height adapters

The library and the standalone squares development already isolate the
height theory needed by their respective classifications. Resume from
these interfaces and their audited callers.

### Cubes

Work in `EffectiveHeights.RankOne`. Prove ellipticity for `mordell k`
when `k ≠ 0` using `mordell_delta`. Define
`mordellHeightQuadratic : (k : ℚ) → QuadraticMap ℤ (MordellPoint k) ℝ`
by taking half of Tau Ceti's `canonicalHeightQuadratic (mordell k)`
on the smooth models and the zero form at `k = 0`.

Use `Point.naiveHeight_zero`, `Point.naiveHeight_eq_logHeight₁`,
`Point.xRep_some`, and `Rat.logHeight₁_eq_log_max` to identify the naïve
height with `Real.log (rationalHeight (pointAbscissa P))`. The point at
infinity has `pointAbscissa 0 = 0` and `rationalHeight 0 = 1`.
Divide `Point.tendsto_naiveHeight_two_pow_nsmul_div_four_pow` by two and
use `canonicalHeightQuadratic_apply`. This supplies the following limit
and lets the headline construct its `RankOneDeepInputs` from the Gram
field alone.

```lean
theorem mordell_canonical_height {k : ℚ} (hk : k ≠ 0) (P : MordellPoint k) :
    CanonicalHeightLimit P (mordellHeightQuadratic k P)

theorem rankOne_scalene_line
    (gram : ∀ (L : Line) (i j k : Fin 3), i ≠ j → i ≠ k → j ≠ k →
      let d := mordellHeightQuadratic L.k (L.point i)
      let B := QuadraticMap.polar (mordellHeightQuadratic L.k) (L.point j) (L.point k)
      B/2-d ≤ 1897672/1000000 ∧ -B-d ≤ 5009966/1000000)
    (L : Line) (nontorsion : ∀ i, ¬ IsTorsion (L.point i))
    (h : CyclicSpan L) : Exceptional L
```

[Current bundle](../EffectiveHeights/RankOne/RankOneHeights.lean) ·
[Tau Ceti canonical-height API](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/CanonicalHeight/Basic.lean)

### Squares

Port the following import closure of `AssemblyPoleHeight` from
`squares/lean/` at `ef434ce` into `EffectiveHeights/SquaresRankTwo/`,
in the order shown. Qualify local imports, remove standalone
`#print axioms` commands, and apply the v4.36 API repairs. Asterisks
mark library files to reconcile with the source revision. Preserve
their audited statements and the migration fixes.

1. `DuplicationOrbit`*, `CongruentDuplicationForms`,
   `NormalizedDuplication`*, `NaiveHeightTelescoping`*,
   `RationalHeightRescaling`*, `NormalizedHeightComparison`*,
   `HeightLimits`, `CongruentHeight`.
2. `AbscissaSum`, `QuarticLimit`, `HeightUpper`, `BoardDoubles`,
   `BoardMarkHeight`, `HeightPolarization`.
3. `RankTwoLattice`*, `AssemblyRankTwoMetric`*, `BoardGeometry`,
   `BoardHeightBounds`, `GramCriterion`, `MarkedPairing`, `GramVertex`,
   `HeightConstants`, `GramDepth`, `AxisHeightBounds`, `BinaryDefiniteness`,
   `AssemblyHeightBounds`, `AssemblyCanonicalHeight`.
4. `BoardChord`, `AxisDenominators`, `RationalHeightPlaces`, `ChordPoleOrder`,
   `FiniteChordHeight`, `RealChordHeight`, `ChordHeight`, `PoleFiltration`,
   `AssemblyPoleHeight`.

In `NormalizedDuplication`, retain the public `abscissaSize_pos` and
`abscissaRatio_bounds` helpers from the standalone revision.
`RationalHeightRescaling` supplies `rationalLogHeight_eq_log_max` and
`AssemblyRankTwoMetric` supplies `short_row_of_form`. These helpers are
used downstream in the port.

Assemble `CongruentHeightSpec` from the four clauses of
`congruent_canonical_height` by unfolding `scaledDoubling` in the
limit clause. The pairing in `axisHeightBounds_of_local` is half of
the quadratic map's polar form, already constructed by the standalone
proof. Apply `no_board_rank_at_most_two_of_pole_filtration` to the new
height specification.

```lean
theorem congruent_height_spec {d : ℚ} (hd : d ≠ 0) :
    CongruentHeightSpec
      (fun P : (congruentCurve d).Point => P.naiveHeight) (@squaresHeight d)

theorem no_board_rank_at_most_two (localDepth : CongruentPoleFiltration) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.axisRank ≤ 2 ∧ B.transpose.axisRank ≤ 2
```

Import `EffectiveHeights.SquaresRankTwo.AssemblyPoleHeight` from the
library root and audit the conditional theorem before removing the
mirrored standalone files. The historical centre search through 8192
and compiler-trusted variants are reproducible through the pinned source.
[Standalone source at ef434ce](https://github.com/i-kacba/effective-heights-lean/tree/ef434ce/squares/lean) ·
[Congruent curve bridge](../EffectiveHeights/SquaresRankTwo/TauCetiHeight.lean)

The remaining adapter must prove `congruent_pole_filtration :
CongruentPoleFiltration` with the following content.

```lean
∀ (d : ℚ), d ≠ 0 → ∀ (p k : ℕ), p.Prime → k ≠ 0 →
  ∃ G : AddSubgroup (congruentCurve d).Point, ∀ P : (congruentCurve d).Point,
    P ∈ G ↔ P = 0 ∨ (k : ℤ) ≤ poleOrder p (P.xRep 0 / d)
```

For the rational valuation-ring route, choose an integer `j` so that
`t = padicValRat p d - k - 2*j` is `-1` or `0`. Rescale the coordinates
by `p^(-2*j)` and `p^(-3*j)` using
`WeierstrassCurve.Affine.Point.addEquivVariableChange`. The new coefficient
parameter has valuation `k + t ≥ 0` and the cut is now `vₚ(x') ≤ t`.
For `t = -1`, take the kernel of `nonsingularReductionHom` inside
`nonsingularReduction` and map it into the point group by the subgroup
inclusion. Its membership is `P = 0 ∨ 1 < v P.xCoord` by
`nonsingularReductionHom_eq_zero_iff`. For `t = 0`, the reduced curve
is `y² = x³` and the subgroup is `nonsingularReduction` itself. Use
`some_mem_nonsingularReduction_iff` and
`mem_nonsingularReduction_of_one_lt` to distinguish unit abscissae,
poles and points reducing to the cusp. Pull back by `AddSubgroup.comap`.

The alternative through a place above `p` in `ℚ(√d)` uses
`WeierstrassCurve.formalPointFiltration` and
`mem_formalPointFiltration_iff_valuation_xCoord` after untwisting.
This requires transport through the local extension, its ramification
index and the factor of two in formal parameter depth.
[Local API and valuation setup](../squares/lean/REPORT.md#remaining-library-adapter) ·
[Formal-point filtration](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/TauCeti/AlgebraicGeometry/EllipticCurve/FormalGroup/Point/Depth.lean)

## Gate and CI

The first full run reached the rank-one certificates and reported an
induction case rename in `CubeProgressionDescent`, two redundant
`all_goals` calls in `PureFactors`, a redundant tactic in
`NaiveHeightTelescoping`, and a renamed integer gcd lemma in
`MordellCanonicalHeight`. The repairs are in `c376d74`.
[First gate run](https://github.com/i-kacba/effective-heights-lean/actions/runs/47167893003)

The second run isolated two unsolved goals in
`PureFactors.Trace.evaluate_multiple`, both in the case `n = 0`.
The goals were `t * 3 = 3 * t` and `2 + t * 2 = 2 * (t + 1)`.
Commit `67184de` uses `ring` after simplification on each remaining
goal. [Second gate run](https://github.com/i-kacba/effective-heights-lean/actions/runs/47172880125)

The third run built the full library and printed all 249 audit entries.
The recorded audit differed on `direct_mask_row_from_parts`. Commit
`0fe1391` records the dependency from that run.
[Third gate run](https://github.com/i-kacba/effective-heights-lean/actions/runs/47176819377)

The cold run took 25 min 31 s. The warm gate at `0fe1391` took 3 min
21 s and passed the strict audit of all 249 entries against the same
compiled library. The cache key includes the toolchain and package pins.
[Green gate](https://github.com/i-kacba/effective-heights-lean/actions/runs/47181712404)

## Declarations adjusted for v4.36.0

The edits preserve the statements. Import-only changes are omitted.
`DyadicIntegers` gains a `noncomputable` modifier.

| Module | Changed declaration |
| --- | --- |
| [CubeCellMarks.lean](../EffectiveHeights/CubeCellMarks.lean) | `equal_marks_off_axes`, `mark_eq_iff_cellX_eq`, `mark_ne_neg` |
| [FermatThreefold.lean](../EffectiveHeights/FermatThreefold.lean) | `cubic_has_rational_root` |
| [GramRankSpec.lean](../EffectiveHeights/GramRankSpec.lean) | `GramHypotheses.seven_cell_rank_four` |
| [HermiteBasis.lean](../EffectiveHeights/HermiteBasis.lean) | `ColumnHermiteBasis.column_sum_le_index` |
| [LatticeLemma.lean](../EffectiveHeights/LatticeLemma.lean) | `minorBound` |
| [CubeProgressionDescent.lean](../EffectiveHeights/RankOne/CubeProgressionDescent.lean) | `cube_arithmetic_progression` |
| [LargeMaskChecks.lean](../EffectiveHeights/RankOne/LargeMaskChecks.lean) | `order_three_masks_proved`, `order_two_masks_proved` |
| [LargeReduction.lean](../EffectiveHeights/RankOne/LargeReduction.lean) | `coefficient_residue`, `normalized_key_mem` |
| [MaskArrayLookup.lean](../EffectiveHeights/RankOne/MaskArrayLookup.lean) | `restriction_eq` |
| [MordellCanonicalHeight.lean](../EffectiveHeights/RankOne/MordellCanonicalHeight.lean) | `mordellW_floor_step` |
| [MordellOne.lean](../EffectiveHeights/RankOne/MordellOne.lean) | `mordell_one_abscissa_of_cube_arithmetic_progression` |
| [PureFactors.lean](../EffectiveHeights/RankOne/PureFactors.lean) | `evaluate_multiple` |
| [RankOneCore.lean](../EffectiveHeights/RankOne/RankOneCore.lean) | `pointOrdinate_add_flex` |
| [RankOneWords.lean](../EffectiveHeights/RankOne/RankOneWords.lean) | `mixed_mem_wordTable` |
| [RationalDuplicationHeight.lean](../EffectiveHeights/RankOne/RationalDuplicationHeight.lean) | `rationalHeight_div_int` |
| [ResidueAddition.lean](../EffectiveHeights/RankOne/ResidueAddition.lean) | `reduceAdd_encodes` |
| [ResidueTable.lean](../EffectiveHeights/RankOne/ResidueTable.lean) | `shiftedY_ordinate` |
| [SieveCertificates.lean](../EffectiveHeights/RankOne/SieveCertificates.lean) | `packedAfter_sound` |
| [SmallElimination.lean](../EffectiveHeights/RankOne/SmallElimination.lean) | `avoid_roots`, `normalize_three`, `offsets_in_choices` |
| [SmallOrdinate.lean](../EffectiveHeights/RankOne/SmallOrdinate.lean) | `indexWord_complete`, `ordinate_specializes` |
| [SmallPoint.lean](../EffectiveHeights/RankOne/SmallPoint.lean) | `scale_two_point` |
| [TraceLookup.lean](../EffectiveHeights/RankOne/TraceLookup.lean) | `traceLookup_eq` |
| [Squares.lean](../EffectiveHeights/Squares.lean) | `distinct_sign_sum_ne_zero`, `opposite_axis_depth` |
| [Board.lean](../EffectiveHeights/SquaresRankTwo/Board.lean) | `crossing_product` |
| [CenterFloor.lean](../EffectiveHeights/SquaresRankTwo/CenterFloor.lean) | `noStepPair_sound` |
| [DyadicParity.lean](../EffectiveHeights/SquaresRankTwo/DyadicParity.lean) | `DyadicIntegers` |
| [NaiveHeightTelescoping.lean](../EffectiveHeights/SquaresRankTwo/NaiveHeightTelescoping.lean) | `tendsto_scaledLogHeight` |
| [NormalizedDuplication.lean](../EffectiveHeights/SquaresRankTwo/NormalizedDuplication.lean) | `normalizedAbscissa_coprime`, `normalizedAbscissa_double_cross`, `normalizedDoublingOrbit_uncancelled` |
| [NormalizedHeightComparison.lean](../EffectiveHeights/SquaresRankTwo/NormalizedHeightComparison.lean) | `log_abscissaSize_some` |
| [ProgressionValuation.lean](../EffectiveHeights/SquaresRankTwo/ProgressionValuation.lean) | `endpoint_residual_excluded`, `val_factors`, `val_three_of_square_neighbors` |
| [WedgeCertificates.lean](../EffectiveHeights/WedgeCertificates.lean) | `search_sound` |

## Axiom dependency changes since v4.33.1

- `GapCertificates.frozen_label_counts` gains `Classical.choice` and `Quot.sound`.
- `RankOne.Sieve.direct_mask_row_from_parts`, `Squares22.first_obstruction_unique`,
  `Squares22.rectangle_incompatible`, `Squares22.run4_empty` and
  `Squares22.run4_empty_at19` gain `Classical.choice`.
- `Squares22.singularIndex_data` drops `Classical.choice`.
- The new `Squares22.congruent_canonical_height` uses `propext`,
  `Classical.choice` and `Quot.sound`.
