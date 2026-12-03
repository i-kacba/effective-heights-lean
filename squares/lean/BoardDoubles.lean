module

public import EffectiveHeights.SquaresRankTwo.Assembly
public import EffectiveHeights.SquaresRankTwo.Progression
import Mathlib.Tactic.NormNum

public section

namespace EffectiveHeights.Squares22

theorem Board.mark_is_double (B : Board) (i : Fin 3) : IsDouble (B.mark i) := by
  have hb : (B.D : ℚ) ≠ 0 := by exact_mod_cast B.stepD_pos.ne'
  have hs (j : Fin 3) : (0 : ℚ) < (cell B.m B.D B.S i j : ℚ) ∧
      IsSquare (cell B.m B.D B.S i j : ℚ) := by
    have h : (B.root i j : ℚ)^2 = (cell B.m B.D B.S i j : ℚ) := by
      exact_mod_cast B.square_eq i j
    rw [← h]
    exact ⟨sq_pos_of_ne_zero (by exact_mod_cast (B.root_pos i j).ne'),⟨_, pow_two _⟩⟩
  unfold Board.mark
  apply double_of_positive_split hb
  unfold PositiveSplit
  refine ⟨?_,?_,?_⟩
  · simpa [cell,offset] using hs 1
  · simpa [cell,offset,sub_eq_add_neg] using hs 0
  · simpa [cell,offset] using hs 2

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.Board.mark_is_double
