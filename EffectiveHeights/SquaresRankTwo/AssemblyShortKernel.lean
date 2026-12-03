module

public import EffectiveHeights.SquaresRankTwo.ShortRows
public import EffectiveHeights.SquaresRankTwo.SmallCenterFloor

public section

namespace EffectiveHeights.Squares22

/-- The written analytic threshold is 24. The kernel search through 64
supplies that premise without a compiler evaluation. -/
theorem no_board_22_short_kernel (H : HeightInputs22Short) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.Rank22 := by
  apply no_board_22_short_of_floor H
  intro B
  have h := center_floor_64 B
  omega

end EffectiveHeights.Squares22
