module

public import Mathlib.Basic.Real.Basic

@[expose] public section

namespace EffectiveHeights.Squares22

/-- The multiplicative data of a sequence of reduced abscissae under
duplication. The ratio is the smaller absolute coordinate divided by
the larger, and the cancellation is the gcd removed at each step. -/
structure DuplicationOrbit where
  size : ℕ → ℝ
  ratio : ℕ → ℝ
  cancellation : ℕ → ℕ
  size_pos : ∀ i, 0 < size i
  ratio_bounds : ∀ i, 0 ≤ ratio i ∧ ratio i ≤ 1
  cancellation_pos : ∀ i, 0 < cancellation i
  size_step : ∀ i, (cancellation i : ℝ) * size (i+1) = size i^4 * (1 + ratio i^2)^2

end EffectiveHeights.Squares22
