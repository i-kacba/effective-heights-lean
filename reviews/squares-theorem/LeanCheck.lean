import EffectiveHeights.Squares
import EffectiveHeights.SquaresDuplication
import EffectiveHeights.SquaresRankTwo.SmallCenterFloor
import EffectiveHeights.SquaresRankTwo.AssemblyShortKernel
import EffectiveHeights.SquaresRankTwo.Progression

/-! Referee check: print the statements and axioms of the Lean declarations that
`squares/THEOREM.md` names or relies on.  Nothing is proved here. -/

open EffectiveHeights EffectiveHeights.Squares22

-- centre floor
#check @center_floor_64
#print axioms center_floor_64
#print Board
#check @center_floor_of_check
-- board arithmetic
#check @crossing_content
#print axioms crossing_content
#check @contents_pairwise
-- halving, duplication, chord
#check @Squares.congruent_tangent
#check @Squares.doubling_sum
#check @Squares.doubling_sup_norm
#check @Squares.secant_product
#check @Squares.secant_positive_bound
#check @Squares.doubling_gcd_and_parity
#print axioms Squares.congruent_tangent
#print axioms Squares.doubling_gcd_and_parity
#print axioms Squares.secant_positive_bound
-- short rows
#check @norm_two_shapes
#check @no_unit_pair_axis
#print HeightInputs22Short
#check @no_board_22_short_kernel
#print axioms no_board_22_short_kernel
#print axioms norm_two_shapes
#print axioms no_unit_pair_axis
-- (1,1,2)
#check @no_group_progression
#print axioms no_group_progression
