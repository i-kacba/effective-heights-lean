module

public import EffectiveHeights.CrossingCubic
public import EffectiveHeights.CrossingMordell
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

public section

namespace EffectiveHeights.ProgrammeA

/-- The fibre of the crossing binary cubic above 3 consists of three rational pairs. -/
theorem crossing_cubic_eq_three_iff (U T : ℚ) : crossingCubic U T = 3 ↔
    (U = 2 ∧ T = 1) ∨ (U = -1 ∧ T = 1) ∨ (U = -1 ∧ T = -2) := by
  constructor
  · intro hF
    have hJ := crossing_covariant_identity U T
    rw [hF] at hJ
    have hx : (4 * crossingCovariant U T) ^ 2 = (4 * crossingHessian U T) ^ 3 - 432 := by
      linear_combination 16 * hJ
    have hQ : crossingHessian U T = 3 := by linarith [crossing_mordell_abscissa hx]
    unfold crossingHessian at hQ
    unfold crossingCubic at hF
    have ht : T ≠ 0 := by
      intro h
      subst T
      simp at hF hQ
      have hU : U = 1 := by nlinarith only [hF, hQ, congrArg (fun x : ℚ => U * x) hQ]
      norm_num [hU] at hQ
    have hfactors : (U - 2 * T) * (U + T) * (2 * U - T) *
        (U ^ 3 + 3 * U ^ 2 * T - 6 * U * T ^ 2 + T ^ 3) = 0 := by
      linear_combination (9 + 3 * (U ^ 3 - 3 * U * T ^ 2 + T ^ 3)) * hF -
        (9 + 3 * (U ^ 2 - U * T + T ^ 2) + (U ^ 2 - U * T + T ^ 2) ^ 2) * hQ
    have hl : U ^ 3 + 3 * U ^ 2 * T - 6 * U * T ^ 2 + T ^ 3 ≠ 0 := by
      intro h
      apply crossing_remaining_factor (U / T)
      field_simp [ht]
      linear_combination h
    have hcases := (mul_eq_zero.mp hfactors).resolve_right hl
    rcases mul_eq_zero.mp hcases with hx | hx
    · rcases mul_eq_zero.mp hx with hx | hx
      · have hu : U = 2 * T := by linarith
        rw [hu] at hF
        have hT : T = 1 := (show Odd (3 : ℕ) by decide).pow_injective (by nlinarith only [hF])
        exact Or.inl ⟨by linarith, hT⟩
      · have hu : U = -T := by linarith
        rw [hu] at hF
        have hT : T = 1 := (show Odd (3 : ℕ) by decide).pow_injective (by nlinarith only [hF])
        exact Or.inr (Or.inl ⟨by linarith, hT⟩)
    · have hu : T = 2 * U := by linarith
      rw [hu] at hF
      have hU : U = -1 := (show Odd (3 : ℕ) by decide).pow_injective (by nlinarith only [hF])
      exact Or.inr (Or.inr ⟨hU, by linarith⟩)
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) <;> norm_num [crossingCubic]

/-- The two affine rational points of the crossing shape equation are on the boundary. -/
theorem crossing_affine_shape_eq {r t : ℚ}
    (h : crossingCubic ((2 - r * (1 - r)) * t) t = 3) : (r = 0 ∨ r = 1) ∧ t = 1 := by
  have hr : r * (1 - r) ≤ 1 / 4 := by nlinarith [sq_nonneg (r - 1 / 2)]
  rcases (crossing_cubic_eq_three_iff _ _).mp h with (⟨h, rfl⟩ | ⟨h, rfl⟩ | ⟨h, rfl⟩)
  · refine ⟨?_, rfl⟩
    have hr' : r * (1 - r) = 0 := by linarith
    rcases mul_eq_zero.mp hr' with h | h
    · exact Or.inl h
    · exact Or.inr (by linarith)
  · nlinarith
  · nlinarith


end EffectiveHeights.ProgrammeA
