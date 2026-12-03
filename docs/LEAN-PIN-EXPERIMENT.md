# Lean pin experiment: v4.36.0 with Tau Ceti

**The whole library builds and passes the axiom audit on Lean `v4.36.0`, Mathlib `v4.36.0` and Tau Ceti `v4.36.0`, with a Tau Ceti bridge theorem for the congruent-number curve.** `scripts/check.sh` passes locally and in GitHub Actions on branch `lean-pin-experiment`. The port changed proofs in 17 declarations (11 of them indexed) and imports in 7 files; no statement changed. CI time rose by about 8% for the existing modules. **Recommendation: migrate later**, at the next stable toolchain that Tau Ceti tags, when the square-specific height estimates are ready to be written. The experiment was run on base `c0609f7` (186 indexed declarations); `main` has since advanced, see [Status against current main](#status-against-current-main).

## Target

Tau Ceti tags `vX` on the first `main` commit whose toolchain is `X`, with its oleans published ([tag rule](https://github.com/TauCetiProject/TauCeti/blob/d91980bdc255e6e50506be147ad9bcb88eb9fcc0/docs/toolchain-tags.md)). The tags and manifests read from the repository on 3 December 2026 confirm the feasibility study's table and add two tags it did not list.

| Tau Ceti tag | Commit | Date | Lean | Mathlib in manifest | Height API |
| --- | --- | --- | --- | --- | --- |
| `v4.34.0` | `4110400b` | 2026-09-25 | `v4.34.0` | `db1c5741` | half-height, single file |
| `v4.35.0` | `1f9b4414` | 2026-10-15 | `v4.35.0` | `07406378` (master) | current scale, `Basic`/`Limit`/`Isogeny`; Gram matrix and regulator defined, without positivity |
| `v4.35.0+patch1` | `040e460d` | — | `v4.35.0` | `56a00585` = Mathlib `v4.35.0` | as `v4.35.0` |
| **`v4.36.0`** | **`d91980bd`** | **2026-11-19** | **`v4.36.0`** | **`fc4f59e5` = Mathlib `v4.36.0`** | adds Gram positive definiteness, `regulator_pos`, formal depth filtration |
| `v4.37.0-rc1` | `e0e414ce` | 2026-11-20 | `v4.37.0-rc1` | `31ce06ea` = Mathlib `v4.37.0-rc1` | as `v4.36.0` |
| `main-2026-12-02` | `f84473ed` | 2026-12-02 | `v4.37.0-rc1` | `31ce06ea` | adds `CanonicalHeight/Rational.lean` |

`v4.36.0` is the newest stable Lean release (`v4.37.0-rc2` exists, with no Tau Ceti tag), and its Tau Ceti tag pins Mathlib exactly at Mathlib's own `v4.36.0` tag. That is the target. `lake update` resolved every transitive package (batteries, aesop, Qq, plausible, ProofWidgets, LeanSearchClient, import-graph, Cli) to the same revisions as Tau Ceti's manifest, so there is one Mathlib instance.

## Changes

`lean-toolchain`, `lakefile.toml` and `lake-manifest.json` move to the target; Tau Ceti is a second `[[require]]` at `rev = "v4.36.0"`. The new file [`TauCetiHeight.lean`](../EffectiveHeights/SquaresRankTwo/TauCetiHeight.lean) holds the bridge, imported by the root and listed in the index. The breakages, in the order the build met them (times are wall-clock working time, excluding builds):

| # | File | Declaration | Cause | Fix | Time |
| --- | --- | --- | --- | --- | --- |
| 1 | `lakefile.toml` (the 24 plain, non-`module` files; first hit `Depth.lean`) | — | Lake on v4.36.0 warns when a non-`module` file imports a package marked `requiresModuleSystem` (Mathlib); `--wfail` fails on it | `allowNonModules = true` on the library | 5 min |
| 2 | `LatticeLemma.lean` | `minorBound` | renamed lemma: `Finset.prod_le_prod` is now the ordered-monoid lemma; the ordered-semiring one with nonnegativity is `Finset.prod_le_prod₀` | `Finset.prod_le_prod₀` | 3 min |
| 3 | `SquaresRankTwo/ProgressionValuation.lean` | `val_factors` (`v₃ 3 = 1`), `endpoint_residual_excluded` (`v₃ 36 = 2`) | `decide` limit: `padicValRat` is now `noncomputable` and defined through `multiplicity`, so `decide +kernel` no longer reduces it | `padicValRat.self`; `padicValRat.of_nat` with `multiplicity_eq_of_dvd_of_not_dvd` | 8 min |
| 4 | `SquaresRankTwo/ProgressionValuation.lean` | `val_three_of_square_neighbors` | removed API: `padicValNat` lemmas deprecated in favour of `multiplicity` | `multiplicity_eq_zero_of_not_dvd` | with 3 |
| 5 | `FermatThreefold.lean` | `cubic_has_rational_root` | changed signature: `natDegree_X_pow_sub_C` takes the constant explicitly | `natDegree_X_pow_sub_C _` | 2 min |
| 6 | `Squares.lean`, `WedgeCertificates.lean`, `GramRankSpec.lean`, `HermiteBasis.lean`, `RankOne/Classification.lean`, `SquaresRankTwo/CenterFloor.lean` | 21 rewrite sites | core deprecations in Lean 4.36: `if_pos`, `if_neg`, `if_true`, `if_false` | `ite_eq_left`, `ite_eq_right`, `ite_true`, `ite_false` | 4 min |
| 7 | `CubeCellMarks.lean` | three sites | Mathlib deprecation: `div_left_inj'` | `div_left_inj₀` | 1 min |
| 8 | `Squares.lean`, `GramTwoPlace.lean`, `RankOne/HeightFloor.lean`, `RankOne/Classification.lean`, `SquaresRankTwo/Board.lean`, `SquaresRankTwo/Schur.lean`, `FermatThreefold.lean` | imports | Mathlib moved `Mathlib.Data.Real.Basic` and `Mathlib.Data.Complex.Basic` to `Mathlib.Basic.*` | new import paths | 2 min |
| 9 | `SquaresRankTwo/Board.lean` | `crossing_product` | linter change: the unused-tactic linter flags the `skip` fallback in `first \| … \| skip` | `all_goals try exact …` | 2 min |
| 10 | `SquaresRankTwo/DyadicParity.lean` | `DyadicIntegers` (a type abbreviation) | code generation: `Rat.padicValuation` is now `noncomputable` | mark the abbreviation `noncomputable`; its value is unchanged | 3 min |

The declarations with changed proofs are `CubeGrid.equal_marks_off_axes`, `CubeGrid.mark_eq_iff_cellX_eq`, `CubeGrid.mark_ne_neg`, `GapCertificates.search_sound`, `GramSpec.GramHypotheses.seven_cell_rank_four`, `ProgrammeB.ColumnHermiteBasis.column_sum_le_index`, `Squares.distinct_sign_sum_ne_zero`, `Squares.opposite_axis_depth`, `Squares22.crossing_product`, `Squares22.endpoint_residual_excluded` and `Squares22.val_three_of_square_neighbors` (indexed), and the helpers `cubic_has_rational_root`, `minorBound`, `mixed_mem_wordTable`, `noStepPair_sound`, `val_factors` and `DyadicIntegers`. No kernel certificate needed a change, and no `decide` hit a recursion or heartbeat limit; the only `decide` failures were the two valuation facts that stopped being computable.

**Axiom audit.** No declaration depends on anything beyond `propext`, `Classical.choice` and `Quot.sound`. Six existing lines of [`AXIOMS.md`](../EffectiveHeights/AXIOMS.md) changed through upstream definitions: `GapCertificates.frozen_label_counts`, `Squares22.first_obstruction_unique`, `Squares22.rectangle_incompatible`, `Squares22.run4_empty` and `Squares22.run4_empty_at19` now also list `Classical.choice`, and `Squares22.singularIndex_data` no longer does.

## Build numbers

**CI (GitHub Actions, `ubuntu-latest`)** for the same base commit, before and after:

| | v4.33.1 (main, run 47126383834) | v4.36.0 (branch, run 47141577450) |
| --- | --- | --- |
| Whole job | 5 min 13 s | 5 min 57 s |
| `lean-action` (caches) | 2 min 01 s, GitHub `.lake` cache hit (2.4 GB) | 2 min 21 s, cache miss: Mathlib cache download 98 s |
| `scripts/check.sh` (build and audit) | 3 min 09 s | 3 min 32 s |
| Sum of library module times | 176.7 s (51 modules) | 190.3 s (same 51) + 1.8 s bridge + 5.7 s for 4 Tau Ceti modules |

The kernel-heavy modules, CI seconds before → after: `Grid` 17 → 21, `GridMatroid` (rank tables) 12 → 13, `RankOne.SieveCertificates` 16 → 19, `RankOne.Classification` 30 → 34, `SquaresRankTwo.Sieve` 5.3 → 5.4, `SmallCover` (sieve cover) 2.1 → 2.0, `CenterFloor` 2.5 → 2.8, `SmallCenterFloor` (centre floor) 1.3 → 1.2. Only Tau Ceti's four-module import closure of `CanonicalHeight.Basic` is compiled; its oleans come from no cache, since Tau Ceti publishes them through a separate script that this project does not use.

**Local peak memory** (VmHWM per Lean process, one module at a time, `LEAN_NUM_THREADS=1`):

| Module | v4.33.1 | v4.36.0 |
| --- | --- | --- |
| `SquaresRankTwo/Sieve` | 1519 MiB | 1414 MiB |
| `SquaresRankTwo/SmallCover` (sieve cover) | 984 MiB | 915 MiB |
| `SquaresRankTwo/CenterFloor` | 1147 MiB | 1031 MiB |
| `SquaresRankTwo/SmallCenterFloor` (centre floor) | 1144 MiB | 1064 MiB |
| `Grid` | 3486 MiB | 2939 MiB |
| `GridMatroid` (rank tables) | 3258 MiB | 2720 MiB |
| `RankOne/SieveCertificates` | 1949 MiB | 1494 MiB |
| `RankOne/Classification` | 2972 MiB | 2790 MiB |
| `GramSpec` (`import Mathlib`, the peak) | 6690 MiB | 6450 MiB |
| `SquaresRankTwo/TauCetiHeight` (bridge) | — | 3338 MiB |
| Tau Ceti modules (largest, `NaiveHeight`) | — | 1216 MiB |
| Axiom audit (`lake env lean`) | 6442 MiB | 6317 MiB |

No module needs more memory than before; the peak of the whole check is still the files that import all of Mathlib, at about 6.5 GB. The v4.36.0 runs were made under memory pressure, which can only lower a measured peak, so read the decreases as "no increase" rather than as savings.

Local wall and CPU times are not comparable: the baseline ran on a quieter machine, and the v4.36.0 runs shared 16 cores with a load average of 30 to 37 and active swapping, under `nice -n 19`. The CI figures above are the comparable ones.

## The Tau Ceti bridge

[`congruent_canonical_height`](../EffectiveHeights/SquaresRankTwo/TauCetiHeight.lean) is stated for `congruentCurve d`, the library's `⟨0, 0, 0, -d^2, 0⟩` over `ℚ`, with `d ≠ 0`:

```lean
theorem congruent_canonical_height {d : ℚ} (hd : d ≠ 0) :
    ((0 : (congruentCurve d).Point).naiveHeight = 0 ∧
      ∀ (x y : ℚ) (h : (congruentCurve d).Nonsingular x y),
        (Point.some x y h).naiveHeight = Real.log ((max x.num.natAbs x.den : ℕ) : ℝ)) ∧
    (∀ P : (congruentCurve d).Point,
      Tendsto (fun n : ℕ ↦ ((2 ^ n) • P).naiveHeight / (2 * 4 ^ n)) atTop
        (𝓝 (squaresHeight P))) ∧
    (∃ q : QuadraticMap ℤ (congruentCurve d).Point ℝ, ∀ P, q P = squaresHeight P) ∧
    ∀ P : (congruentCurve d).Point, squaresHeight P = 0 ↔ IsOfFinAddOrder P
```

**Normalisation.** `squaresHeight P = P.canonicalHeight / 2`. Tau Ceti's `canonicalHeight` is `lim h(x(2ⁿP))/4ⁿ` with the full abscissa height; the squares papers use `ĥ = lim h(X(2ⁿP))/(2·4ⁿ)` ([THEOREM.md §2](../squares/THEOREM.md#canonical-heights-and-the-gram-estimates)). The first clause pins `h` to `log max(|num x|, den x)` (Mathlib's `Rat.logHeight₁_eq_log_max`) and `0` at infinity; the second makes the factor two explicit as a limit statement, so a future upstream rescaling would break this proof rather than silently change the meaning. The papers' `X = x/D` gives the same limit, but that rescaling lemma is not proved here.

**Used as is.** From Tau Ceti: `Point.canonicalHeight`, `Point.naiveHeight_zero`, `Point.tendsto_naiveHeight_two_pow_nsmul_div_four_pow`, `canonicalHeightQuadratic` with `canonicalHeightQuadratic_apply`, and `Point.canonicalHeight_eq_zero_iff_isOfFinAddOrder`. The Northcott hypothesis of the torsion criterion is found by instance search: Tau Ceti transfers it from Mathlib's `Northcott` instance for `Point.naiveHeight`, which comes from Mathlib's number-field instance for `ℚ`. The only local input is ellipticity, proved from `Δ = 64 d⁶`. The bridge depends on the standard three axioms only.

**Available at the tag but not exercised.** `neronTatePairing` and its polarisation lemmas, `canonicalHeight_pointMap` for isogenies, the all-multiples limit, positive definiteness of `neronTateGramMatrix` on a basis of `PointModTorsion`, `regulator_pos`, and `mem_formalPointFiltration_iff_valuation_xCoord`. The rational tensor-space API (`canonicalHeightRat`, `posDef_canonicalHeightRat`) is not in `v4.36.0`; it was merged on 30 November and first tagged in `main-2026-12-02`, on the `v4.37.0-rc1` toolchain. None of the square-specific estimates was attempted.

## Status against current main

The experiment base is `c0609f7`. Since then `main` has grown to 294 Lean files and 206 indexed declarations, almost all of it rank-one certificate files: 323 `decide +kernel` sites in 217 files, against 20 sites in 10 files at the base. Its CI now caches the library build; uncached runs there took 37 to 45 minutes today. A static scan of `main` at `ca2cf59` finds the same mechanical patterns as above (48 `if_pos`/`if_neg` sites in 18 files, six moved imports, `div_left_inj'`, the same two p-adic files) and nothing new in kind. Whether the new kernel certificates still check on v4.36.0, and at what cost, this run does not show. What remains for that: merge `main` into this branch (one conflict, `RankOne/Classification.lean`, deleted on `main`), apply the same repairs, regenerate `AXIOMS.md`, and run one uncached CI build. Not done here, because `main` is changing hourly and the answer would not change the recommendation.

## Risks

- **Release candidates.** The rational tensor-space API and anything newer exist only on `v4.37.0-rc1`. Each move between candidates repeats this port, and between tags Tau Ceti builds against Mathlib `master`, so only its tags pin a released Mathlib.
- **API churn.** Across three releases Mathlib changed the definition of `padicValRat` (now noncomputable, through `multiplicity`), the meaning of `Finset.prod_le_prod`, and the location of `Real.Basic`; Lean deprecated `if_pos`/`if_neg`. Each pin move repeats this kind of repair, in proportion to the size of the library. Kernel `decide` facts that rely on computable Mathlib definitions are the fragile point; the certificate files themselves were stable.
- **Tau Ceti churn.** Tau Ceti changed its height normalisation by a factor of two on 2 October without renaming the definition, split the height file into a directory, and dropped hypotheses from lemmas. Its `main` moved by 15,642 commits from `v4.36.0` (19 November) to 2 December. The height file itself changed in only two commits in that window. The bridge pins the normalisation by a theorem, so a rescaling would fail the build here.
- **Trust.** Tau Ceti is AI-written and AI-reviewed. Its CI audits axioms; this project's audit covers the bridge's transitive axioms, which are the standard three. The definitions are not independently reviewed here.
- **Module system.** Lake now nudges every plain file toward `module`. `allowNonModules = true` is a sanctioned opt-out, but a later Lake may tighten it.

## Recommendation

**Migrate later.** The port is cheap (about half an hour of fixes, under 10% more CI time) and Tau Ceti is usable, so nothing blocks a migration. Today it would buy only the bridge: every height hypothesis still rests on square-specific estimates that Tau Ceti does not supply, and the rational tensor-space API needs a release candidate. Migrate when work on those estimates starts, onto the newest stable toolchain that Tau Ceti has tagged then, replaying the repairs above.

## Reproduction

```sh
lake exe cache get      # Mathlib oleans; Tau Ceti's four imported modules build from source
scripts/check.sh        # build with --wfail, then the axiom audit
```

Local measurements used a small wrapper that polls `/proc` for each Lean child's `VmHWM` and CPU time.
