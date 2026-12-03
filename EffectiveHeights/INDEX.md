# Formal results

The library pins Lean, Mathlib and Tau Ceti at `v4.36.0`.
The [Lean state at the pause](../docs/LEAN-STATE.md) records the verified
migration and the next height adapters for cubes and squares.

Run `lake exe cache get` to fetch the pinned Mathlib cache, then run `scripts/check.sh`.
Run `scripts/check.sh --update` after changing the list or its axiom dependencies.

| Lean declaration | Statement | Level | Named hypotheses |
| --- | --- | --- | --- |
| `EffectiveHeights.mark_on_curve` | The first mark satisfies the packet curve equation over a commutative ring. | Lean-verified | — |
| `EffectiveHeights.cyclic_marks_on_curve` | The other two marks satisfy the same equation. | Lean-verified | — |
| `EffectiveHeights.mark_pair_relation` | The sum of pairwise products of the three ordinates is `−16D`. | Lean-verified | — |
| `EffectiveHeights.restricted_fermat_cubic` | Coefficients of the Fermat cubic in the line chart. | Lean-verified | — |
| `EffectiveHeights.restricted_fermat_discriminant` | In the line chart `(cU,cV,−aU−bV)`, the binary cubic has discriminant `−27 c⁶ D`. | Lean-verified | — |
| `EffectiveHeights.repeatedMinimum_iff` | The three inequalities defining a repeated minimum give exactly the three possible positions of the tied minima. | Lean-verified | — |
| `EffectiveHeights.depth_repeated_minimum` | The ordinate relation on a common Mordell model forces two equal minimal depths for any multiplicative valuation. | Lean-verified | — |
| `EffectiveHeights.packet_depth_repeated_minimum` | The three packet depths have a repeated minimum whenever `16D ≠ 0`. | Lean-verified | — |
| `EffectiveHeights.grid_support_classification` | Kernel enumeration of all 512 subsets. A proper subset whose complement meets no transversal exactly once is empty, contained in one row or column, a transversal, or a corner with its opposite block. | Lean-verified | — |
| `EffectiveHeights.grid_depth_support` | Repeated minima on the transversals give the classified shapes above any attained threshold. | Lean-verified | — |
| `EffectiveHeights.grid_excess_support` | The union of the transversal excess supports agrees with the support above the global minimum, with a possible omission of the corner in the corner-and-block case. | Lean-verified | — |
| `EffectiveHeights.corner_without_transversal_excess` | A depth array with repeated transversal minima has a corner above the global minimum that is absent from the union of transversal excess supports. | Lean-verified | — |
| `EffectiveHeights.line_packet_discriminant` | Every transversal packet on the additive cube grid has the same discriminant. | Lean-verified | — |
| `EffectiveHeights.line_mark_x` | A packet mark's abscissa agrees with the cell abscissa, independent of the transversal. | Lean-verified | — |
| `EffectiveHeights.cube_grid_repeated_minima` | The common cell depths have a repeated minimum on each transversal. | Lean-verified | — |
| `EffectiveHeights.cube_grid_depth_support` | At any multiplicative valuation, the additive cube grid's support above the minimum has one of the classified shapes when the common curve constant is nonzero. | Lean-verified | — |
| `EffectiveHeights.packet_line_relation` | On `c = a + b`, the first two marks sum to twice the third, on the stated smooth chord–tangent locus. | Lean-verified | — |
| `EffectiveHeights.packet_conic_relation` | On `a² + ab + b² = c(a+b)`, the first two marks sum to the third. | Lean-verified | — |
| `EffectiveHeights.packet_conic_parametrization` | The conic parametrization and its factored packet discriminant. | Lean-verified | — |
| `EffectiveHeights.packet_quartic_order_three` | On `(a² + ab + b²)² = (a+b)c³`, the chord sum has exact order three. | Lean-verified | — |
| `EffectiveHeights.cube_gap_card` | For `g ≠ 0`, positive integral root pairs with cube difference `g` form a finite type of cardinality at most the number of positive divisors of `\|g\|`. | Lean-verified | — |
| `EffectiveHeights.common_cube_rows_card` | Two distinct offsets in an additive integer table with injective row levels share at most that many positive cube rows. | Lean-verified | — |
| `EffectiveHeights.trace_rank_bound` | Squared trace is bounded by the rank times the trace of the square for real symmetric matrices. | Lean-verified | — |
| `EffectiveHeights.seven_cell_rank_four` | A seven-cell correlation matrix with ten axial pairs and eleven other pairs has rank at least four under the Gram bounds at common depth at least 14. | Lean-verified modulo named hypotheses | `SevenCellGramBounds` supplies the two normalized correlation bounds. |
| `EffectiveHeights.incidence_is_complete_bipartite` | Cells give all nine edges between the two triples of transversal labels. | Lean-verified | — |
| `EffectiveHeights.grid_coordinate_rank_lower` | The table `0,1,2,2,3,3,4,4,4,4` bounds the incidence rank below for all 512 coordinate masks. | Lean-verified | — |
| `EffectiveHeights.grid_coordinate_rank_attained` | Each entry in the incidence rank table is attained. | Lean-verified | — |
| `EffectiveHeights.GapCertificates.frozen_label_counts` | The counts of fixed pencils after varying one label are 9, 10 and 15 for the mixed triangles, triangles and full pencils, and 4 and 9 for the two-gap and full-axis systems. | Lean-verified | — |
| `EffectiveHeights.GapCertificates.two_gap_wedge_certificate` | Selected two-gap quartets have unique total character and nonzero minor modulo 1009, and cover every five-column subset. | Lean-verified | — |
| `EffectiveHeights.GapCertificates.full_axis_wedge_certificate` | Selected full-axis quartets have unique total character and nonzero minor modulo 1009, and cover every ten-column subset. | Lean-verified | — |
| `EffectiveHeights.GapCertificates.mixed_heron_discriminant` | The quadratic-pencil mixed Heron identity holds over every commutative ring. | Lean-verified | — |
| `EffectiveHeights.GapCertificates.search_sound` | A successful pruned search certifies that every subset of the chosen size contains a supplied quartet. | Lean-verified | — |
| `EffectiveHeights.GapCertificates.count_eq_one_of_checkUnique` | If the character check passes, each requested character present in the full list occurs exactly once. | Lean-verified | — |
| `EffectiveHeights.GramSpec.GramHypotheses.transversal_no_excess` | A transversal pairing opposite a zero-excess cell lies in the prescribed two-sided interval. | Lean-verified modulo named hypotheses | `GramHypotheses.transversalError` |
| `EffectiveHeights.GramSpec.GramHypotheses.transversal_pairing_abs` | Bounds the absolute transversal pairing by the opposite cell's whole-grid excess plus 2.252. | Lean-verified modulo named hypotheses | `GramHypotheses.transversalError` |
| `EffectiveHeights.GramSpec.GramHypotheses.height_le_line_size` | Upper height bound for a cell in terms of its line size. | Lean-verified modulo named hypotheses | `GramHypotheses.diagonal`, `GramHypotheses.naiveHeightBounds` |
| `EffectiveHeights.GramSpec.GramHypotheses.transversal_diagonal_dominance` | The three-cell Gram form is positive on nonzero real triples under the depth and excess thresholds. | Lean-verified modulo named hypotheses | `GramHypotheses.diagonal`, `GramHypotheses.transversalError` |
| `EffectiveHeights.GramSpec.GramHypotheses.seven_cell_rank_four` | The seven-cell rank-four criterion using the shared Gram specification and normalized correlation matrix. | Lean-verified modulo named hypotheses | `GramHypotheses.diagonal`, `GramHypotheses.transversalError`, `GramHypotheses.formalFloor`, and the selected axial nonidentity sum and difference presentations `hwords`. |
| `EffectiveHeights.ProgrammeB.smallRelations` | Independent bounded Cramer words in the relation lattice. | Lean-verified modulo named hypotheses | `hermite`, the stated covolume bound in terms of shortest length and Hermite constant. |
| `EffectiveHeights.ProgrammeB.recombineLang` | The four local alternatives imply the uniform rounded Lang bound. | Lean-verified modulo named hypotheses | `vy`, the four Voutier–Yabuta inequalities. |
| `EffectiveHeights.ProgrammeB.favourableRatio` | In the stated height sector the height ratio is less than 97. | Lean-verified modulo named hypotheses | `floor`, `lang`, `pole`, `height`, `finitePart`, `realPart`. |
| `EffectiveHeights.RankOne.Floor.finite_height_floor` | The fifth-iterate height certificate for the bounded fraction range and stated exceptions. | Lean-verified | — |
| `EffectiveHeights.RankOne.Floor.height_from_fifth` | Transfers the fifth-iterate bound using the canonical/naive height comparison. | Lean-verified modulo named hypotheses | `hcomp`, the comparison for the fifth iterate. |
| `EffectiveHeights.RankOne.Sieve.audit_schedule` | Checks the sample schedule of shifted-sieve certificate rows. | Lean-verified | — |
| `EffectiveHeights.RankOne.Sieve.audited_table_chunks` | Checks the sampled ordinate and mask rows for the first 64 shifted cases. | Lean-verified | — |
| `EffectiveHeights.RankOne.wordTable_eq_certifiedWords` | The generated word table equals the checked list. | Lean-verified | — |
| `EffectiveHeights.RankOne.word_certificate_size` | The checked list contains 457 words. | Lean-verified | — |
| `EffectiveHeights.RankOne.word_certificate_stats` | Checks the class counts and coefficient cutoffs for the 457 words. | Lean-verified | — |
| `EffectiveHeights.RankOne.cyclicSpan_presentation` | Constructs an ordered integral word and torsion offsets from a cyclic span. | Lean-verified | — |
| `EffectiveHeights.RankOne.quadraticHeightOfParallelogram` | The parallelogram law gives an integer quadratic map on an abelian group. | Lean-verified | — |
| `EffectiveHeights.RankOne.quadratic_height_cyclic` | The height of an integer multiple with a torsion offset is its squared-index height. | Lean-verified | — |
| `EffectiveHeights.RankOne.quadratic_height_cyclic_pair` | The polar form of two multiples with torsion offsets is twice the product of their indices and the generator height. | Lean-verified | — |
| `EffectiveHeights.RankOne.rationalHeight_mordell_duplication` | One step of normalized rational duplication loses at most `18³` from the fourth power of the input height. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordellW_rescale` | The parameter `W = x³/(4k)` is invariant under sixth-power rescaling. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordellW_duplicate` | The rational duplication formula for `W` agrees with doubling the point. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordellW_height_comparison` | The naive height of `W` is at most `18 * exp (6 * g)`. | Lean-verified modulo named hypotheses | `hlim : CanonicalHeightLimit P g`. |
| `EffectiveHeights.RankOne.mordell_height_floor` | The height of every nontorsion rational point on a smooth Mordell curve exceeds `37/500`. | Lean-verified modulo named hypotheses | A quadratic height `q` with limit `hlim` on nontorsion points. |
| `EffectiveHeights.RankOne.gram_bounds_of_local` | The diagonal and pairing residual bounds imply the two packet Gram inequalities. | Lean-verified | — |
| `EffectiveHeights.RankOne.RankOneDeepInputs.floor` | The canonical limit supplies the nontorsion height floor. | Lean-verified modulo named hypotheses | `RankOneDeepInputs.height` and `.canonicalLimit`. |
| `EffectiveHeights.RankOne.RankOneDeepInputs.height_zero_iff_torsion` | On a smooth Mordell curve, the height vanishes exactly on torsion. | Lean-verified modulo named hypotheses | `RankOneDeepInputs.height` and `.canonicalLimit`. |
| `EffectiveHeights.RankOne.RankOneDeepInputs.naiveComparison` | The height of `x³/k` is at most `72 * exp (6 * g)`. | Lean-verified modulo named hypotheses | `RankOneDeepInputs.height` and `.canonicalLimit`. |
| `EffectiveHeights.RankOne.presentation_in_certificate` | A cyclic presentation has three equal indices or belongs to the certified word list. | Lean-verified modulo named hypotheses | `RankOneDeepInputs`. |
| `EffectiveHeights.RankOne.presentation_height_cap` | A certified word of index at least seven gives generator height at most 0.385382. | Lean-verified modulo named hypotheses | `RankOneDeepInputs`. |
| `EffectiveHeights.RankOne.packet_height_exp_cap` | The rational height comparison factor is below 729 at the certified generator height cap. | Lean-verified | — |
| `EffectiveHeights.RankOne.PureFactors.Trace.normalizedTrace_complete` | The verified pure-word trace constraints leave only the normalized exceptional cases. | Lean-verified | — |
| `EffectiveHeights.RankOne.pureWords_proved` | A certified word with vanishing offsets forces the exceptional ordinates. | Lean-verified | — |
| `EffectiveHeights.RankOne.SmallShifted.covers_two` | The complete small-word certificate covers the order-two offset cases. | Lean-verified | — |
| `EffectiveHeights.RankOne.SmallShifted.covers_three` | The complete small-word certificate covers the order-three offset cases. | Lean-verified | — |
| `EffectiveHeights.RankOne.SmallShifted.ordinate_specializes` | For the certified fractions, the small sieve's ordinates specialize to the stated prime fields. | Lean-verified | — |
| `EffectiveHeights.RankOne.SmallShifted.smallShifted_proved` | Every small certified shifted presentation is excluded. | Lean-verified modulo named hypotheses | `hfam : OffsetFamily L P`. |
| `EffectiveHeights.ClearedReduction.affine_three_relation_specializes` | Specialization preserves the three-point relation under the stated affine-anchor and chart conditions. | Lean-verified | — |
| `EffectiveHeights.RankOne.Sieve.direct_mask_row_from_parts` | Assembles a direct mask row from the checked coverage and bit identities. | Lean-verified | — |
| `EffectiveHeights.RankOne.Sieve.direct_mask_bit` | A surviving bit of the direct mask agrees with the trace test at its case index. | Lean-verified | — |
| `EffectiveHeights.RankOne.Sieve.order_two_masks_proved` | The kernel verifies every stored order-two mask row. | Lean-verified | — |
| `EffectiveHeights.RankOne.Sieve.order_three_masks_proved` | The kernel verifies every stored order-three mask row. | Lean-verified | — |
| `EffectiveHeights.RankOne.Sieve.normalized_rational_ordinate` | The normalized rational word ordinate agrees with the affine point-group operations. | Lean-verified | — |
| `EffectiveHeights.RankOne.Sieve.shifted_ordinates_specialize` | The selected rational word ordinates specialize to the finite sieve ordinates under the stated residue conditions. | Lean-verified | — |
| `EffectiveHeights.RankOne.Sieve.large_two_by_sieve` | The order-two mask sieve excludes every candidate in its large-word parameter box. | Lean-verified modulo named hypotheses | `maskChecks : MaskChecks 2 packedTwo`, discharged by `order_two_masks_proved`. |
| `EffectiveHeights.RankOne.Sieve.large_three_by_sieve` | The order-three mask sieve excludes every candidate in its large-word parameter box. | Lean-verified modulo named hypotheses | `maskChecks : MaskChecks 3 packedThree`, discharged by `order_three_masks_proved`. |
| `EffectiveHeights.RankOne.largeShifted_proved` | Every large certified shifted presentation is excluded. | Lean-verified modulo named hypotheses | `RankOneDeepInputs` and `hfam : OffsetFamily L P`. |
| `EffectiveHeights.RankOne.dvd_six_of_dvd_prime_add_one` | Divisibility by `p + 1` for all sufficiently large primes `p ≡ 2 mod 3` bounds the order by six. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordell_order_preserved_large_primes` | The order of a nonzero torsion point is preserved by reduction at sufficiently large primes. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordell_point_count` | A smooth Mordell curve over a prime field with `p > 3` and `p ≡ 2 mod 3` has `p + 1` points. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordell_order_dvd_large_primes` | The order of a nonzero rational torsion point divides `p + 1` for all sufficiently large primes `p ≡ 2 mod 3`. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordell_torsion_order_dvd_six` | The order of every torsion point on a smooth rational Mordell curve divides six. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordell_six_nsmul_torsion` | Multiplication by six kills every rational torsion point on a smooth Mordell curve. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordell_two_nsmul_iff` | The ordinate-zero test characterizes finite points killed by two. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordell_three_nsmul_iff` | The explicit coordinate test characterizes finite points killed by three. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordell_nonflex_three_forces_torsion` | A nonflex rational point of order three forces every rational point of the same Mordell curve to be torsion. | Lean-verified | — |
| `EffectiveHeights.RankOne.offsetFamily_of_six` | A cyclic presentation whose offsets are killed by six obeys one of the three torsion alternatives. | Lean-verified modulo named hypotheses | `hone : MordellOneAbscissa`. |
| `EffectiveHeights.RankOne.mordellTorsionFamily_of_one` | The offsets of every cyclic presentation obey one of the three torsion alternatives. | Lean-verified modulo named hypotheses | `hone : MordellOneAbscissa`. |
| `EffectiveHeights.RankOne.eisenstein_cube_norm` | A primitive integer cube norm in the descent has the Eisenstein cube parametrization. | Lean-verified | — |
| `EffectiveHeights.RankOne.cube_arithmetic_progression` | Three integer cubes in arithmetic progression with nonzero middle term coincide. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordell_one_abscissa_of_cube_arithmetic_progression` | The cube progression theorem implies the abscissa classification on the coefficient-one Mordell curve. | Lean-verified modulo named hypotheses | `euler : CubeArithmeticProgression`, discharged by `cube_arithmetic_progression`. |
| `EffectiveHeights.RankOne.mordell_one_abscissa` | Every rational point on `y² = x³ + 1` with both coordinates nonzero has `x = 2`. | Lean-verified | — |
| `EffectiveHeights.RankOne.mordellTorsionFamily_proved` | The offsets of every cyclic presentation obey one of the three torsion alternatives. | Lean-verified | — |
| `EffectiveHeights.RankOne.rankOne_scalene` | A cyclic presentation of a primitive, nonzero, scalene smooth packet forces the signed exceptional triple. | Lean-verified modulo named hypotheses | `RankOneDeepInputs`. |
| `EffectiveHeights.RankOne.rankOne_scalene_line` | A primitive, nonzero, scalene smooth packet with nontorsion marks in a cyclic span modulo torsion is a permutation of `(1, −2, −3)` up to common sign. | Lean-verified modulo named hypotheses | `RankOneDeepInputs`. |
| `EffectiveHeights.ProgrammeA.cross_products` | Frozen-cross product identity. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.cross_parameter` | Frozen-cross parameter identity. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.cross_centre` | Frozen-cross centre identity. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.cross_centre_polynomial` | Frozen-cross centre polynomial. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.sum_secant` | Factorization for the secant sum. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.mixed_secant` | Mixed secant factorization. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.mixed_secant_ordinate` | Mixed secant ordinate factorization. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.torsion_quartic_discriminant` | Factorization for the torsion-quartic discriminant. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.cross_characters` | The four frozen-cross valuation rows force trivial cubic character. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.phase_inverse` | Inverts the three axial complementary sums modulo 3. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.modular_conics` | Checks three conic values modulo 23. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.modular_minor` | The specified witness minor equals 16 modulo 23. | Lean-verified | — |
| `EffectiveHeights.Squares.congruent_tangent` | Four tangent identities on the congruent-number twist for three squares in arithmetic progression. | Lean-verified | — |
| `EffectiveHeights.Squares.doubling_gcd_and_parity` | The duplication gcd is four in the odd–odd case and one otherwise, and the reduced coordinates have the stated parity. | Lean-verified | — |
| `EffectiveHeights.Squares.doubling_sum` | Factorization of the sum of the homogeneous duplication forms. | Lean-verified | — |
| `EffectiveHeights.Squares.doubling_sup_norm` | The numerator dominates the denominator in the real sup norm. | Lean-verified | — |
| `EffectiveHeights.Squares.six_signs_trivial` | The six row and column bits are fixed by the cell-line and column parity equations. | Lean-verified | — |
| `EffectiveHeights.Squares.eight_signs_trivial` | The same conclusion with the two diagonal valuation equations. | Lean-verified | — |
| `EffectiveHeights.Squares.axis_jacobian_nonzero` | The cleared two-by-two Jacobians of all pairs of distinct abscissae are nonzero over the rational function field. | Lean-verified | — |
| `EffectiveHeights.Squares.distinct_sign_sum_ne_zero` | A nonzero summand with a distinct sign character cannot cancel under the sign action. | Lean-verified | — |
| `EffectiveHeights.Squares.opposite_axis_depth` | The odd-place opposite-axis valuation identity in multiplicative form. | Lean-verified | — |
| `EffectiveHeights.Squares.secant_product` | The product of the two secant numerators factors as the square of the stated polynomial. | Lean-verified | — |
| `EffectiveHeights.Squares.secant_positive_bound` | For real abscissae greater than one the strict lower and weak upper bounds on the absolute secant cross term hold. | Lean-verified | — |
| `EffectiveHeights.grid_reindex_inverses` | The explicit additive and semi-magic reindexings are inverse. | Lean-verified | — |
| `EffectiveHeights.semi_magic_iff_additive` | A rational semi-magic table is equivalent to an additive table under the reindexing. | Lean-verified | — |
| `EffectiveHeights.semi_magic_transversals` | The six semi-magic lines are exactly the six additive transversals. | Lean-verified | — |
| `EffectiveHeights.empty_fermat_parameter_rational` | A positive point of the ruling admits only a rational parameter, even when the defining equations are interpreted over the complex numbers. | Lean-verified | — |
| `EffectiveHeights.additive_cube_grid_fermat_exclusion` | The specified nonlinear threefold contains no positive rational additive cube grid. | Lean-verified | — |
| `EffectiveHeights.additive_integer_cube_fermat_exclusion` | In particular the threefold contains no additive grid of positive integer cubes. | Lean-verified | — |
| `EffectiveHeights.semi_magic_cube_fermat_exclusion` | The same exclusion in ordinary semi-magic order, using cells 00, 21, 22 and 20. | Lean-verified | — |
| `EffectiveHeights.nonzero_cube_gap_not_cube` | The nonzero difference of two nonzero rational cubes is never a rational cube. | Lean-verified | — |
| `EffectiveHeights.additive_cube_column_gap_not_cube` | In a nonzero rational additive cube grid every nonzero column spacing is a noncube. | Lean-verified | — |
| `EffectiveHeights.rational_packet_discriminant_ne_zero` | A packet with nonzero rational coefficients has nonzero discriminant by exponent-three Fermat. | Lean-verified | — |
| `EffectiveHeights.rational_cube_grid_discriminant_ne_zero` | The common discriminant of a nonzero rational additive cube grid is nonzero. | Lean-verified | — |
| `EffectiveHeights.ProgrammeB.exists_column_hermite_basis` | Constructs a reduced triangular integer basis for a sublattice containing a positive multiple of the ambient lattice. | Lean-verified | — |
| `EffectiveHeights.ProgrammeB.ColumnHermiteBasis.column_sum_le_index` | The ℓ¹ norm of each reduced column is at most the lattice index. | Lean-verified | — |
| `EffectiveHeights.ProgrammeB.saturated_kernel_basis_bound` | A nonsingular pivot block dominating its single-column replacements bounds every entry of an integer kernel basis by the absolute pivot determinant. | Lean-verified | — |
| `EffectiveHeights.ProgrammeB.pivot_kernel_saturated` | The kernel of the integer relation map is saturated. | Lean-verified | — |
| `EffectiveHeights.TwistClass.sextic_representative` | Recovers a sextic twist representative from the invariant coordinate on the Mordell model. | Lean-verified | — |
| `EffectiveHeights.TwistClass.quartic_representative` | Recovers a quartic twist representative from the invariant coordinate on the congruent-number model. | Lean-verified | — |
| `EffectiveHeights.TwistClass.quadratic_representative` | Recovers a quadratic twist representative from the abscissa on a quadratic twist. | Lean-verified | — |
| `EffectiveHeights.TwistClass.abs_dvd_of_quotient_power` | A power-free integral twist representative divides any nonzero integral representative of its rational power class in absolute value. | Lean-verified | — |
| `EffectiveHeights.TwistClass.sextic_dvd` | Divisibility by the reduced sextic twist parameter. | Lean-verified | — |
| `EffectiveHeights.TwistClass.quartic_dvd` | Divisibility by the reduced quartic twist parameter. | Lean-verified | — |
| `EffectiveHeights.TwistClass.quadratic_dvd` | Divisibility by the reduced quadratic twist parameter. | Lean-verified | — |
| `EffectiveHeights.TwistPacking.separatedBall` | The ball-volume bound for a separated finite subset of a real normed vector space. | Lean-verified | — |
| `EffectiveHeights.TwistPacking.countTuples` | Bounds the number of tuples from a finite alphabet and a uniform fibre bound. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.crossing_covariant_identity` | The Hessian and cubic covariant satisfy `J² + 3F² = 4H³` over any commutative ring. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.crossing_remaining_factor` | The residual cubic factor has no rational root, by reduction modulo two of a reduced fraction. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.crossing_mordell_abscissa` | Every rational affine point on `y² = x³ - 432` has abscissa 12 by exponent-three Fermat. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.crossing_cubic_eq_three_iff` | The binary cubic `F = 3` has exactly the rational pairs `(2,1)`, `(-1,1)` and `(-1,-2)`. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.crossing_affine_shape_eq` | A rational solution of the crossing affine shape equation has `t = 1` and `r ∈ {0,1}`. | Lean-verified | — |
| `EffectiveHeights.GramTwoPlace.divisible` | A word in both independent finite kernels has evaluation divisible by the common prime in both coordinates. | Lean-verified modulo named hypotheses | `Data.pFactors`, `Data.qFactors`, `Data.independentRows`. |
| `EffectiveHeights.GramTwoPlace.eightWords` | Eight independent short words in both finite kernels force `(ℓ/N)² ≤ h/μ` in rank two. | Lean-verified modulo named hypotheses | `Data.agreement`, `Data.rankTwo`, the two independent finite maps, and `Data.heightMultiple`, `Data.minimum`, `Data.triangleBound`. |
| `EffectiveHeights.GramTwoPlace.dimensionOfWordImages` | The images of `d` independent words under evaluation of rank `r` have dimension at least `d + r - 9`. | Lean-verified | — |
| `EffectiveHeights.GramTwoPlace.eightWordsRankThree` | The squared rank-three bound from the area inequality for eight words. | Lean-verified modulo named hypotheses | `hermite` and `area`. |
| `EffectiveHeights.GramTwoPlace.nineWordsRankThree` | The cubed rank-three bound from the volume inequality for nine words. | Lean-verified modulo named hypotheses | `hermite` and `volume`. |
| `EffectiveHeights.ProgrammeA.mixed_discriminant` | Factored discriminant of the mixed-conic parametrization. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.mixed_first_ordinate` | Factored first ordinate in the mixed-conic parametrization. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.mixed_monotonicity_numerator` | Factored numerator for the mixed-conic monotonicity calculation. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.difference_of_cubes_elimination` | Value identity obtained by cubing the difference-of-cubes factorization. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.mixed_value_elimination` | Cleared elimination identity for the mixed-conic cube values. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.identity_cubic_discriminant` | Factored discriminant of the identity cubic parametrization. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.crossing_rational_factor` | Factorization of the residual polynomial of the crossing shape equation. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.crossing_quartic_square` | Square identity for the quartic arising from the other shared slots. | Lean-verified | — |
| `EffectiveHeights.ProgrammeA.crossing_scaled_packets_excluded` | The mixed conic at slot `c` and identity cubic at slot `a` cannot share an abscissa and discriminant after rescaling, with the stated nondegeneracy and positivity. | Lean-verified | — |
| `EffectiveHeights.Squares22.crossing_content` | The crossing contents on the two axes are coprime and their product divides the crossing cell. | Lean-verified | — |
| `EffectiveHeights.Squares22.crossing_product` | The product of two crossing middles is greater than half the centre times the crossing cell. | Lean-verified | — |
| `EffectiveHeights.Squares22.two_small_contents` | At least two of the three squared contents are at most the step under the stated primitive odd-centre hypotheses. | Lean-verified | — |
| `EffectiveHeights.Squares22.Board.modThree` | The primitive square board has centre prime to three and both steps divisible by three. | Lean-verified | — |
| `EffectiveHeights.Squares22.Board.modTwo` | The primitive square board has odd centre and both steps divisible by eight. | Lean-verified | — |
| `EffectiveHeights.Squares22.Board.two_small_on_D` | At least two squared contents are at most the horizontal step. | Lean-verified | — |
| `EffectiveHeights.Squares22.singularIndex_data` | A singular index identifies a vanishing step and middle in the local chart. | Lean-verified | — |
| `EffectiveHeights.Squares22.prime_stages_prime` | Every stage in the sieve list is prime. | Lean-verified | — |
| `EffectiveHeights.Squares22.allowed_of_singularTest` | A successful singular order test implies local allowance. | Lean-verified | — |
| `EffectiveHeights.Squares22.first_obstruction_exists` | An empty cover provides a first place rejecting a pair of profiles. | Lean-verified | — |
| `EffectiveHeights.Squares22.first_obstruction_unique` | The first rejecting place is unique. | Lean-verified | — |
| `EffectiveHeights.Squares22.rectangle_incompatible` | A covered rectangle consists of pairs incompatible at its assigned place. | Lean-verified | — |
| `EffectiveHeights.Squares22.cover_of_run_empty` | An empty sieve run implies the pair cover. | Lean-verified | — |
| `EffectiveHeights.Squares22.congruent_smooth` | A congruent-number model is smooth at the specified good characteristics when the parameter is nonzero. | Lean-verified | — |
| `EffectiveHeights.Squares22.singular_unique` | A primitive board with a vanishing step has at most one vanishing middle at the given prime. | Lean-verified | — |
| `EffectiveHeights.Squares22.content_is_square` | The content of a square progression is a square. | Lean-verified | — |
| `EffectiveHeights.Squares22.singular_scale` | Constructs the integral scaling data at a singular mark. | Lean-verified | — |
| `EffectiveHeights.Squares22.SingularScale.smooth_image` | The scaled image is smooth under the stated local hypotheses. | Lean-verified | — |
| `EffectiveHeights.Squares22.singular_order_dvd` | The order at a singular mark divides the corresponding relation coefficient. | Lean-verified | — |
| `EffectiveHeights.Squares22.Board.two_small_on_S` | At least two squared contents are at most the vertical step. | Lean-verified | — |
| `EffectiveHeights.Squares22.ChartLift.singular_scale` | A singular chart lift gives the scaling data at the reflected index. | Lean-verified | — |
| `EffectiveHeights.Squares22.axis_allowed` | A bounded primitive relation on one axis passes the local test. | Lean-verified modulo named hypotheses | `ReductionInputs22.nonsingular` and `ReductionInputs22.singular`. |
| `EffectiveHeights.Squares22.board_relations_allowed` | A bounded pair of exact axis relations passes the simultaneous local test at every sieve prime. | Lean-verified modulo named hypotheses | `ReductionInputs22.normalization`, `ReductionInputs22.nonsingular`, and `ReductionInputs22.singular`. |
| `EffectiveHeights.Squares22.no_board_22` | There is no primitive square board with both marked ranks equal to two, given a profile cover at a bound of at least 23 and the height and reduction inputs. | Lean-verified modulo named hypotheses | `HeightInputs22` and `Cover bound`. |
| `EffectiveHeights.Squares22.rank_two_schur` | The rank-two determinant identity yields the stated scalar Schur bound. | Lean-verified | — |
| `EffectiveHeights.Squares22.matrix_rank_two_schur` | The Schur bound in symmetric matrix form. | Lean-verified | — |
| `EffectiveHeights.Squares22.schur_constant` | The rational numerical bound used for the Schur estimate. | Lean-verified | — |
| `EffectiveHeights.Squares22.coefficient_constant` | The rational numerical inequality giving the coefficient cutoff below 24. | Lean-verified | — |
| `EffectiveHeights.Squares22.offset_parameters` | Opposite square offsets arise from the integral Pythagorean parametrization. | Lean-verified | — |
| `EffectiveHeights.Squares22.catalogue_mem` | The finite catalogue includes each positive opposite-square offset within its centre bound. | Lean-verified | — |
| `EffectiveHeights.Squares22.center_floor_of_check` | A successful finite offset check excludes every square board up to its centre bound. | Lean-verified | — |
| `EffectiveHeights.Squares22.run4_empty` | The kernel checked norm-four sieve run is empty. | Lean-verified | — |
| `EffectiveHeights.Squares22.cover4` | The norm-four run yields the finite profile-pair cover at its checked stages. | Lean-verified | — |
| `EffectiveHeights.Squares22.center_check_64` | The kernel verifies the finite centre check through 64. | Lean-verified | — |
| `EffectiveHeights.Squares22.center_floor_64` | Every square board in the stated normalized form has central root greater than 64. | Lean-verified | — |
| `EffectiveHeights.Squares22.checked19` | Kernel checks the square-root table and the unit-square chart normalization at 19. | Lean-verified | — |
| `EffectiveHeights.Squares22.normalize_chart` | Square residues from a primitive board give a genuine lifted chart given successful root and chart checks. | Lean-verified modulo named hypotheses | `checked`, discharged at 19 by `checked19`. |
| `EffectiveHeights.Squares22.charts19_smooth` | No chart at 19 has a singular middle and the chart table is closed under interchanging steps. | Lean-verified | — |
| `EffectiveHeights.Squares22.run4_empty_at19` | The kernel checks that the norm-four profile-pair sieve is already empty at 19 alone. | Lean-verified | — |
| `EffectiveHeights.Squares22.cover4_at19` | Two norm-four profiles passing the preliminary filters are incompatible on every chart at 19. | Lean-verified | — |
| `EffectiveHeights.Squares22.unit_pair_shape_of_profile` | Both endpoint-ordered unit-pair profiles correspond to permutations of magnitudes (0,1,1). | Lean-verified | — |
| `EffectiveHeights.Squares22.val_three_of_square_neighbors` | A nonconstant rational square progression centred at 1 has step of positive 3-adic valuation. | Lean-verified | — |
| `EffectiveHeights.Squares22.midpoint_residual_excluded` | The midpoint residual equation contradicts the even valuation of a nonzero square. | Lean-verified | — |
| `EffectiveHeights.Squares22.endpoint_residual_excluded` | The endpoint residual equation contradicts the possible 3-adic valuations of its two sides. | Lean-verified | — |
| `EffectiveHeights.Squares22.finite_double_squares` | The abscissa of a finite rational double on the congruent-number curve is a nonzero square, and both step shifts are squares. | Lean-verified | — |
| `EffectiveHeights.Squares22.double_of_positive_split` | Every point above three positive squares in arithmetic progression is a rational double on the congruent-number curve. | Lean-verified | — |
| `EffectiveHeights.Squares22.no_group_progression` | A group progression of finite doubles cannot have three distinct abscissae in arithmetic progression in any order. | Lean-verified | — |
| `EffectiveHeights.Squares22.norm_two_shapes` | A primitive row of norm at most two with even coefficient sum has magnitude shape (0,1,1) or (1,1,2). | Lean-verified | — |
| `EffectiveHeights.Squares22.no_unit_pair_axis` | Distinct abscissae exclude every signed relation of magnitude shape (0,1,1) on an axis. | Lean-verified | — |
| `EffectiveHeights.Squares22.no_progression_axis` | The 3-adic obstruction excludes every signed relation of magnitude shape (1,1,2) on an axis. | Lean-verified | — |
| `EffectiveHeights.Squares22.HeightInputs22'.preliminary` | A primitive exact row of norm at most four passes the preliminary profile filters. | Lean-verified modulo named hypotheses | `HeightInputs22'.signedSums`. |
| `EffectiveHeights.Squares22.no_board_22_kernel` | The finite norm-four cover at 19 excludes primitive boards with both marked ranks equal to two. | Lean-verified modulo named hypotheses | `HeightInputs22'.shortRows` (an exact primitive row of norm at most four on each axis), `HeightInputs22'.signedSums` (the row profile passes the signed-sum tests modulo 4 and 3), and `HeightInputs22'.reduction19` (the row passes `Allowed 4 19` in its genuine lifted chart). |
| `EffectiveHeights.Squares22.shortAddCoordinates_scale` | The projective addition polynomials for the short model with zero constant term are homogeneous of degree two in each input. | Lean-verified | — |
| `EffectiveHeights.Squares22.shortAddCoordinates_affine` | The projective addition polynomials agree with Mathlib's affine chord and tangent coordinates at nonvertical inputs. | Lean-verified | — |
| `EffectiveHeights.Squares22.dyadic_chart_neg` | Negation negates both coordinates in the integral `(x/y, 1/y)` chart. | Lean-verified | — |
| `EffectiveHeights.Squares22.dyadic_chart_add` | In the integral chart at two, the first coordinate of the group sum reduces to the sum of the two first coordinates. | Lean-verified | — |
| `EffectiveHeights.Squares22.dyadic_chart_add_mod_four` | After the dyadic scaling, the parameter at infinity is additive modulo four. | Lean-verified | — |
| `EffectiveHeights.Squares22.dyadic_relation_even` | An integral relation among chart points of residue one has even coefficient sum. | Lean-verified | — |
| `EffectiveHeights.Squares22.Board.relation_even` | Every exact relation among the three marks of a primitive oriented square board has even coefficient sum. | Lean-verified | — |
| `EffectiveHeights.Squares22.no_board_22_short_kernel` | The centre floor through 64 and norm-two obstruction exclude primitive boards with both marked ranks equal to two. | Lean-verified modulo named hypotheses | `ShortRowHeightInput Board.Rank22`, an exact primitive row of norm at most two on the first axis for each such board with central root at least 24. |
| `EffectiveHeights.Squares22.no_board_rank_at_most_two_short_kernel` | The same obstruction excludes primitive boards with both marked ranks at most two given the short-row input on that sector. | Lean-verified modulo named hypotheses | `ShortRowHeightInput (fun B => B.axisRank ≤ 2 ∧ B.transpose.axisRank ≤ 2)`. |
| `EffectiveHeights.Squares22.congruent_canonical_height` | On `y² = x³ − d²x` over ℚ with `d ≠ 0`, half of Tau Ceti's canonical height is the limit of `h(x(2ⁿP))/(2·4ⁿ)` with `h(x) = log max(\|num x\|, den x)`, is a `ℤ`-quadratic form, and vanishes exactly on torsion points. | Lean-verified | — |
| `EffectiveHeights.Squares22.normalizedAbscissa_double_cross` | Homogeneous duplication calculates the normalized abscissa on the congruent-number curve, including infinity. | Lean-verified | — |
| `EffectiveHeights.Squares22.normalizedAbscissa_double_factor` | The homogeneous doubling forms reduce by the exact gcd, with the denominator sign adjustment. | Lean-verified | — |
| `EffectiveHeights.Squares22.normalizedAbscissa_double_parity` | A doubled point has odd normalized numerator and even denominator. | Lean-verified | — |
| `EffectiveHeights.Squares22.normalizedDoublingOrbit_uncancelled` | From an even denominator, the normalized doubling orbit has cancellation factor one at every step. | Lean-verified | — |
| `EffectiveHeights.Squares22.DuplicationOrbit.logHeight_step` | One duplication gives the logarithmic gain with the exact cancellation term. | Lean-verified | — |
| `EffectiveHeights.Squares22.DuplicationOrbit.logHeight_telescope` | Summing the exact gains telescopes the logarithmic recurrence. | Lean-verified | — |
| `EffectiveHeights.Squares22.DuplicationOrbit.tendsto_scaledLogHeight` | Along an uncancelled orbit the scaled logarithmic height converges, with a bounded series correction. | Lean-verified | — |
| `EffectiveHeights.Squares22.DuplicationOrbit.height_comparison_of_limit` | A uniformly comparable naïve height sequence with a supplied scaled limit gives the same height and correction. | Lean-verified modulo named hypotheses | `hlim`, the identification of the supplied height with the scaled naïve-height limit. |
| `EffectiveHeights.Squares22.rationalLogHeight_rescale` | The rational logarithmic height of a scaling factor bounds the change in naïve height. | Lean-verified | — |
| `EffectiveHeights.Squares22.double_height_comparison_of_limit` | On a rational double, the supplied doubling limit differs from half the normalized abscissa height by a correction in `[0, log(2)/3]`. | Lean-verified modulo named hypotheses | `hlim`, the ordinary abscissa doubling limit. |
| `EffectiveHeights.Squares22.BinaryLatticeForm.rankTwo_det_lower` | Positive definiteness and the shortest-vector bound imply the rank-two covolume bound. | Lean-verified | — |
| `EffectiveHeights.Squares22.BinaryLatticeForm.rankTwo_exists_primitive_relation` | Three bounded vectors with a nonzero minor give a primitive relation with the stated norm bound. | Lean-verified | — |
| `EffectiveHeights.Squares22.shortRowHeightInput_of_rankTwo_metric` | A marked metric and coupled depth inequality supply the short row for rank (2,2). | Lean-verified modulo named hypotheses | `RankTwoMetricInputs.markedForm` and `.coupledDepth`. |
| `EffectiveHeights.Squares22.no_board_22_of_rankTwo_metric` | The metric and depth bound exclude primitive boards of marked ranks (2,2). | Lean-verified modulo named hypotheses | `RankTwoMetricInputs.markedForm` and `.coupledDepth`. |
| `EffectiveHeights.line_mark_y` | Either transversal through a cell gives the same raw ordinate. | Lean-verified | — |
| `EffectiveHeights.cell_on_mordell` | The raw coordinates of every cell satisfy the common Mordell equation over a commutative ring. | Lean-verified | — |
| `EffectiveHeights.mordell_nonsingular` | Every affine point of a Mordell equation with nonzero constant term is nonsingular over a characteristic-zero field. | Lean-verified | — |
| `EffectiveHeights.CubeGrid.ordinate_sum_ne_zero` | On a rational additive board of nonzero cubes, the sum of any two raw ordinates is nonzero, including a cell paired with itself. | Lean-verified | — |
| `EffectiveHeights.CubeGrid.mark_ne_neg` | Two marks, including a mark paired with itself, cannot be exact opposites on any commonly scaled Mordell model of a rational nonzero cube board. | Lean-verified | — |
| `EffectiveHeights.CubeGrid.mark_eq_iff_cellX_eq` | Marks on a rational nonzero cube board coincide exactly when their abscissae coincide. | Lean-verified | — |
| `EffectiveHeights.CubeGrid.equal_marks_off_axes` | With injective row and column labels, equal marks at different cells share neither axis. | Lean-verified | — |
| `EffectiveHeights.CubeGrid.equal_marks_iff_matched_readings` | Equal off-axis marks are equivalent to proportional Fermat readings on the remaining row and column. The gap multiplier is the cube of the reading scale. | Lean-verified | — |
| `EffectiveHeights.CubeGrid.cellX_injective_of_disjoint_gap_classes` | With injective labels and disjoint row and column gap classes modulo rational cubes, all nine cell abscissae differ. | Lean-verified | — |

## Uniform rank-one theorem for cubes

The Lake library contains the rank-one proof chain and its certificate
data. The development is under [RankOne](RankOne).
The main CI job builds it as part of `EffectiveHeights`. The finite checks
use `decide +kernel` on the word, factor, identity, coverage and mask
certificates. Small closed propositions also use `decide`. Arithmetic
identities and inequalities use checked tactics including `ring`,
`norm_num`, `linarith`, `nlinarith` and `omega`. The data elaborators
load certificate values for these proofs. The independent enumeration
and small-range cross-check remain in the [certificate replay](../classical/rank-one/PROOF.md#replay).

`RankOneDeepInputs` supplies the following fields.

- `height` gives a real-valued quadratic form on the point group of each
  rational Mordell model.
- `canonicalLimit` identifies the form with the half-abscissa doubling
  limit on nontorsion points of smooth models.
- `gram` gives the two inequalities for each packet ordering. The local
  estimates used for them are refereed in this repository.

Quadraticity gives the cyclic identities with torsion offsets. The limit,
rational duplication and the finite floor certificate give the lower bound
`37/500` and the naive height comparison.
[Exact hypotheses](../classical/rank-one/PROOF.md#classification-dependencies)

The torsion argument proves that every rational torsion point on a smooth
Mordell curve has order dividing six. An Eisenstein cube descent proves that
every rational affine point with both coordinates nonzero on `y² = x³ + 1`
has `x = 2`. Together with the nonflex three-torsion exclusion via Fermat's
theorem at exponent three, these results discharge the torsion offset family.
[Torsion proof](../classical/rank-one/TORSION.md)

## Scope of the squares exclusion

The norm-four assembly treats primitive oriented boards with both marked
subgroups of rank exactly two. The norm-two assemblies cover that sector
and the sector with both ranks at most two. Each assumes an exact primitive
row of norm at most two on the first axis for its sector when the central
root is at least 24. The [written theorem](../squares/THEOREM.md) derives
the short relation in rank two by height estimates and treats rank one
separately using the height lower bound for a generator and distinct
abscissae. The pinned Mathlib lacks the canonical heights and comparisons
with abscissa heights and common local pole depths used in those arguments.

The rank-two metric assembly supplies the short row for ranks exactly two.
It assumes a marked integral basis and a positive definite form whose mark
lengths have the normalized upper cap and whose shortest nonzero vector
has the common pole-depth lower bound. It also assumes the coupled depth
inequality. The duplication and telescoping proofs separately give the
height comparison for a supplied doubling limit.
[Metric and depth premises](../squares/lean/README.md#metric-and-depth-premises)

The kernel checks dyadic parity via addition in the integral
`(x/y, 1/y)` chart and checks the 3-adic progression obstruction via
the affine group law and rational valuations. The centre floor through 64
supplies the analytic threshold of 24. The independent kernel search
through 8192 remains in [the standalone formalisation](../squares/lean/README.md)
because its reported 640 seconds of CPU would take the single-threaded CI
check beyond 15 minutes.
