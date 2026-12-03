module

public import RankTwoLattice
import Mathlib.NumberTheory.DiophantineApproximation.Basic
import Mathlib.Tactic.Linarith

public section

namespace EffectiveHeights.Squares22

/-- A positive uniform lower bound on integral vectors forces positive
determinant, including when a real null direction has irrational slope. -/
theorem binary_det_pos_of_integer_floor {a b c μ : ℝ} (hμ : 0 < μ)
    (hfloor : ∀ i j : ℤ, (i,j) ≠ (0,0) →
      μ ≤ a*(i:ℝ)^2 + 2*b*i*j + c*(j:ℝ)^2) :
    0 < a ∧ 0 < a*c - b^2 := by
  have ha' := hfloor 1 0 (by decide)
  norm_num at ha'
  have ha := hμ.trans_le ha'
  refine ⟨ha, ?_⟩
  by_contra! hdet
  obtain ⟨n, hn⟩ := exists_nat_gt (1 + a / μ)
  have hnpos : 0 < n := by
    by_contra! h
    have hn0 : n = 0 := by omega
    simp only [hn0, Nat.cast_zero] at hn
    linarith [div_pos ha hμ]
  obtain ⟨i,j,hj,_,happrox⟩ := Real.exists_int_int_abs_mul_sub_le (b/a) hnpos
  have hsmall : (1 : ℝ) / ((n : ℝ)+1) < μ/a := by
    apply (div_lt_iff₀ (by positivity)).mpr
    have h := (div_lt_iff₀ hμ).mp (show a/μ < (n : ℝ)+1 by linarith)
    exact (by
      field_simp [ha.ne']
      nlinarith only [h] : (1 : ℝ) < μ/a*((n : ℝ)+1))
  have hh : |a*(-(i:ℝ)) + b*j| < μ := by
    have he : a*(-(i:ℝ))+b*j = a*((j:ℝ)*(b/a)-i) := by
      field_simp [ha.ne']; ring
    rw [he, abs_mul, abs_of_pos ha]
    have h := mul_lt_mul_of_pos_left (happrox.trans_lt hsmall) ha
    rwa [mul_div_cancel₀ _ ha.ne'] at h
  have hsq : (a*(-(i:ℝ))+b*j)^2 < μ^2 := by
    simpa only [sq_abs] using pow_lt_pow_left₀ hh (abs_nonneg _) (by decide : 2 ≠ 0)
  have hlo := mul_le_mul_of_nonneg_left (hfloor (-i) j (by
    intro he; exact hj.ne' (congrArg Prod.snd he))) ha.le
  push_cast at hlo
  nlinarith only [hlo, hsq, mul_nonpos_of_nonpos_of_nonneg hdet (sq_nonneg (j:ℝ)),
    mul_le_mul_of_nonneg_right ha' hμ.le]

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.binary_det_pos_of_integer_floor
