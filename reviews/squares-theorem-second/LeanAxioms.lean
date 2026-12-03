import EffectiveHeights.SquaresRankTwo.AssemblyShortKernel
import EffectiveHeights.SquaresRankTwo.ShortRows
import EffectiveHeights.SquaresRankTwo.SmallCenterFloor
import EffectiveHeights.Squares
import EffectiveHeights.SquaresDuplication

/-! Read-only check of the Lean declarations cited by `squares/THEOREM.md`:
their statements and the axioms they depend on.
Run from the repository root (after the library has been built):
`lake env lean reviews/squares-theorem-second/LeanAxioms.lean` -/

open EffectiveHeights.Squares22

#check @no_board_rank_at_most_two_short_kernel
#check @no_board_22_short_kernel
#check @ShortRowHeightInput
#check @center_floor_64
#check @Board.relation_even
#check @no_progression_axis
#check @no_unit_pair_axis
#check @norm_two_shapes
#check @no_group_progression
#check @crossing_content
#check @contents_pairwise
#check @Board.modTwo
#check @Board.modThree

#print axioms no_board_rank_at_most_two_short_kernel
#print axioms no_board_22_short_kernel
#print axioms center_floor_64
#print axioms Board.relation_even
#print axioms no_progression_axis
#print axioms no_unit_pair_axis
#print axioms norm_two_shapes
#print axioms crossing_content
#print axioms contents_pairwise

open EffectiveHeights.Squares in
#check @congruent_tangent
open EffectiveHeights.Squares in
#check @doubling_gcd_and_parity
open EffectiveHeights.Squares in
#check @doubling_sup_norm
open EffectiveHeights.Squares in
#check @doubling_sum
open EffectiveHeights.Squares in
#check @secant_product
open EffectiveHeights.Squares in
#check @secant_positive_bound
#print axioms EffectiveHeights.Squares.congruent_tangent
#print axioms EffectiveHeights.Squares.doubling_gcd_and_parity
#print axioms EffectiveHeights.Squares.doubling_sup_norm
#print axioms EffectiveHeights.Squares.doubling_sum
#print axioms EffectiveHeights.Squares.secant_product
#print axioms EffectiveHeights.Squares.secant_positive_bound
#print axioms EffectiveHeights.Squares.opposite_axis_depth
