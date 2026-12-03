module

public import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Point
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

@[expose] public section

namespace EffectiveHeights

open WeierstrassCurve.Affine

variable {K : Type*} [Field K] [CharZero K]

def mordellModel (B : K) : WeierstrassCurve.Affine K := ⟨0, 0, 0, 0, B⟩

theorem mordell_nonsingular {B x y : K} (hB : B ≠ 0) (h : y ^ 2 = x ^ 3 + B) :
    (mordellModel B).Nonsingular x y := by
  apply (equation_iff_nonsingular_of_Δ_ne_zero ?_).mp
  · simpa [equation_iff, mordellModel] using h
  · have hΔ : (mordellModel B).Δ = -432 * B ^ 2 := by
      unfold WeierstrassCurve.Δ WeierstrassCurve.b₂ WeierstrassCurve.b₄
        WeierstrassCurve.b₆ WeierstrassCurve.b₈ mordellModel
      ring
    rw [hΔ]
    exact mul_ne_zero (by norm_num) (pow_ne_zero _ hB)

end EffectiveHeights
