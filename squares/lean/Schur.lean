import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Symmetric
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Squares22

/-- Scalar form of the rank-two Schur certificate. The determinant equation is
the only rank input needed. The leading block bounds also suffice without a
positive semidefiniteness hypothesis on the full matrix. -/
theorem rank_two_schur (a b u v w r t h : ℝ) (hb : 0 ≤ b) (hab : b < a)
    (hu : a ≤ u) (hv : a ≤ v) (hw : |w| ≤ b) (hr : |r| ≤ b) (ht : |t| ≤ b)
    (hdet : (u * v - w ^ 2) * h = v * r ^ 2 + u * t ^ 2 - 2 * w * r * t) :
    h ≤ 2 * b ^ 2 / (a - b) := by
  have ha : 0 < a := hb.trans_lt hab
  have hab' : 0 < a - b := sub_pos.mpr hab
  have hw₂ : w ^ 2 ≤ b ^ 2 := by simpa [sq_abs] using pow_le_pow_left₀ (abs_nonneg w) hw 2
  have hr₂ : r ^ 2 ≤ b ^ 2 := by simpa [sq_abs] using pow_le_pow_left₀ (abs_nonneg r) hr 2
  have ht₂ : t ^ 2 ≤ b ^ 2 := by simpa [sq_abs] using pow_le_pow_left₀ (abs_nonneg t) ht 2
  have huv := mul_le_mul hu hv ha.le (ha.le.trans hu)
  have hdetpos : 0 < u * v - w ^ 2 := by
    nlinarith only [huv, hw₂, mul_pos hab' (show 0 < a + b by linarith)]
  obtain ⟨hwlo, hwhi⟩ := abs_le.mp hw
  have hquad : 0 ≤ b * (r ^ 2 + t ^ 2) + 2 * w * r * t := by
    nlinarith only [mul_nonneg (show 0 ≤ b + w by linarith) (sq_nonneg (r + t)),
      mul_nonneg (show 0 ≤ b - w by linarith) (sq_nonneg (r - t))]
  have huv_r : 0 ≤ v * (u - a) * r ^ 2 :=
    mul_nonneg (mul_nonneg (ha.le.trans hv) (sub_nonneg.mpr hu)) (sq_nonneg r)
  have huv_t : 0 ≤ u * (v - a) * t ^ 2 :=
    mul_nonneg (mul_nonneg (ha.le.trans hu) (sub_nonneg.mpr hv)) (sq_nonneg t)
  have hvb : 0 ≤ b * (v - a) + (b ^ 2 - w ^ 2) :=
    add_nonneg (mul_nonneg hb (sub_nonneg.mpr hv)) (sub_nonneg.mpr hw₂)
  have hub : 0 ≤ b * (u - a) + (b ^ 2 - w ^ 2) :=
    add_nonneg (mul_nonneg hb (sub_nonneg.mpr hu)) (sub_nonneg.mpr hw₂)
  have hnum : (a - b) * (v * r ^ 2 + u * t ^ 2 - 2 * w * r * t) ≤
      (r ^ 2 + t ^ 2) * (u * v - w ^ 2) := by
    nlinarith only [huv_r, huv_t, mul_nonneg hvb (sq_nonneg r),
      mul_nonneg hub (sq_nonneg t), mul_nonneg hab'.le hquad]
  rw [← hdet] at hnum
  apply (le_div_iff₀ hab').mpr
  apply le_of_mul_le_mul_right _ hdetpos
  calc
    (h * (a - b)) * (u * v - w ^ 2) = (a - b) * ((u * v - w ^ 2) * h) := by ring
    _ ≤ (r ^ 2 + t ^ 2) * (u * v - w ^ 2) := hnum
    _ ≤ (2 * b ^ 2) * (u * v - w ^ 2) := by
      exact mul_le_mul_of_nonneg_right (by linarith) hdetpos.le

theorem matrix_rank_two_schur (G : Matrix (Fin 3) (Fin 3) ℝ) (a b : ℝ)
    (hs : G.IsSymm) (hrank : G.rank = 2) (hb : 0 ≤ b) (hab : b < a)
    (hu : a ≤ G 0 0) (hv : a ≤ G 1 1) (hw : ∀ i j, i ≠ j → |G i j| ≤ b) :
    G 2 2 ≤ 2 * b ^ 2 / (a - b) := by
  have hd : G.det = 0 := by
    by_contra hn
    have h := Matrix.rank_of_det_ne_zero hn
    simp [hrank] at h
  apply rank_two_schur a b (G 0 0) (G 1 1) (G 0 1) (G 0 2) (G 1 2) (G 2 2)
    hb hab hu hv (hw 0 1 (by decide)) (hw 0 2 (by decide)) (hw 1 2 (by decide))
  rw [Matrix.det_fin_three, hs.apply 0 1, hs.apply 0 2, hs.apply 1 2] at hd
  linear_combination hd

theorem schur_constant : (2 : ℚ) * (179 / 1000)^2 / (3 / 8 - 179 / 1000) < 327 / 1000 := by
  norm_num

theorem coefficient_constant : (29 / 25 : ℚ) * 20 * (1 + 7 / 240) < 24 := by
  norm_num

#print axioms rank_two_schur
#print axioms matrix_rank_two_schur
#print axioms schur_constant
#print axioms coefficient_constant

end Squares22
