module

public import DyadicParity
import EffectiveHeights.SquaresRankTwo.ShortRows
import EffectiveHeights.SquaresRankTwo.SmallCenterFloor

@[expose] public section

namespace EffectiveHeights.Squares22

/-- The sole analytic input, obtained from the two coupled Gram bounds
and the rank-two lattice argument for `e ≥ 24`. -/
def ShortRowHeightInput (sector : Board → Prop) : Prop :=
  ∀ B : Board, Primitive B.m B.D B.S → sector B → 24 ≤ B.e.natAbs →
    ∃ r : RelationRow, relationSum B.mark r = 0 ∧ PrimitiveRow r ∧ ∀ i, (r i).natAbs ≤ 2

private theorem no_board_of_short_row {sector : Board → Prop}
    (shortRow : ShortRowHeightInput sector) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ sector B := by
  rintro ⟨B,hB,hRank⟩
  have hfloor := center_floor_64 B
  obtain ⟨r, hr, hp, hb⟩ := shortRow B hB hRank (by omega)
  rcases norm_two_shapes r hb hp (B.relation_even hB r hr) with hu | hg
  · exact no_unit_pair_axis B r hu hr
  · exact no_progression_axis B r hg hr

/-- Given the short relation from heights, no primitive board has both marked
ranks equal to two. The kernel centre floor supplies the analytic threshold. -/
theorem no_board_22_short_kernel (shortRow : ShortRowHeightInput Board.Rank22) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.Rank22 :=
  no_board_of_short_row shortRow

/-- The same argument for rank at most two, with the short-row input on
that larger sector. -/
theorem no_board_rank_at_most_two_short_kernel
    (shortRow : ShortRowHeightInput
      (fun B => B.axisRank ≤ 2 ∧ B.transpose.axisRank ≤ 2)) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.axisRank ≤ 2 ∧ B.transpose.axisRank ≤ 2 :=
  no_board_of_short_row shortRow

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.no_board_22_short_kernel
#print axioms EffectiveHeights.Squares22.no_board_rank_at_most_two_short_kernel
