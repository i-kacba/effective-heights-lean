module

public import AssemblyCanonicalHeight
public import ChordHeight
public import PoleFiltration

public section

namespace EffectiveHeights.Squares22

/-- The two-axis exclusion from the canonical-height bridge and the standard
local pole-order subgroups. The two board-specific estimates follow. -/
theorem no_board_rank_at_most_two_of_pole_filtration
    {naive height : (d : ℚ) → (congruentCurve d).Point → ℝ}
    (bridge : ∀ d : ℚ, d ≠ 0 → CongruentHeightSpec (naive d) (height d))
    (localDepth : CongruentPoleFiltration) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.axisRank ≤ 2 ∧ B.transpose.axisRank ≤ 2 := by
  apply no_board_rank_at_most_two_of_local_height bridge
  constructor
  intro B hB
  have hD : (B.D : ℚ) ≠ 0 := by exact_mod_cast B.stepD_pos.ne'
  have hh := (bridge (B.D : ℚ) hD).isDoublingHeight
  exact ⟨B.lower_of_pole_filtration hB localDepth hh, B.offDiagonal_of_doublingHeight hB hh⟩

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.no_board_rank_at_most_two_of_pole_filtration
