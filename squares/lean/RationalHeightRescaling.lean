module

public import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.Linarith

@[expose] public noncomputable section

namespace EffectiveHeights.Squares22

/-- Naïve logarithmic height of a rational in reduced coordinates. -/
def rationalLogHeight (q : ℚ) : ℝ :=
  Real.log (max |(q.num : ℝ)| |((q.den : ℤ) : ℝ)|)

@[simp] theorem rationalLogHeight_one : rationalLogHeight 1 = 0 := by
  norm_num [rationalLogHeight]

private def rationalSize (q : ℚ) : ℕ := max q.num.natAbs q.den

theorem rationalLogHeight_eq_log_max (q : ℚ) :
    rationalLogHeight q = Real.log ((max q.num.natAbs q.den : ℕ) : ℝ) := by
  rw [rationalLogHeight, Nat.cast_max, Int.cast_natCast,
    abs_of_nonneg (show (0 : ℝ) ≤ (q.den : ℝ) from Nat.cast_nonneg _), ← Int.cast_abs,
    ← Int.natCast_natAbs, Int.cast_natCast]

private theorem rationalLogHeight_eq (q : ℚ) : rationalLogHeight q = Real.log (rationalSize q) :=
  rationalLogHeight_eq_log_max q

private theorem rationalSize_pos (q : ℚ) : 0 < rationalSize q := q.pos.trans_le (le_max_right ..)

theorem rationalLogHeight_nonneg (q : ℚ) : 0 ≤ rationalLogHeight q := by
  rw [rationalLogHeight_eq]
  exact Real.log_nonneg (by exact_mod_cast rationalSize_pos q)

private theorem rationalLogHeight_mul_le (x y : ℚ) :
    rationalLogHeight (x*y) ≤ rationalLogHeight x + rationalLogHeight y := by
  have hg := Nat.gcd_pos_of_pos_right (x.num*y.num).natAbs (Nat.mul_pos x.pos y.pos)
  have hn := congrArg Int.natAbs (Rat.num_mul_num_eq_num_mul_gcd x y)
  simp only [Int.natAbs_mul, Int.natAbs_natCast] at hn
  have hn' : (x*y).num.natAbs ≤ x.num.natAbs*y.num.natAbs := by
    rw [hn]
    exact Nat.le_mul_of_pos_right _ (by simpa only [Int.natAbs_mul] using hg)
  have hd := Nat.le_of_dvd (Nat.mul_pos x.pos y.pos) (Rat.mul_den_dvd x y)
  have hs : rationalSize (x*y) ≤ rationalSize x * rationalSize y :=
    max_le (hn'.trans (Nat.mul_le_mul (le_max_left ..) (le_max_left ..)))
      (hd.trans (Nat.mul_le_mul (le_max_right ..) (le_max_right ..)))
  simp only [rationalLogHeight_eq]
  rw [← Real.log_mul (by exact_mod_cast (rationalSize_pos x).ne')
    (by exact_mod_cast (rationalSize_pos y).ne')]
  exact Real.log_le_log (by exact_mod_cast rationalSize_pos (x*y)) (by exact_mod_cast hs)

private theorem rationalLogHeight_inv {d : ℚ} (hd : d ≠ 0) :
    rationalLogHeight d⁻¹ = rationalLogHeight d := by
  simp only [rationalLogHeight_eq, rationalSize, Rat.num_inv, Rat.den_inv_of_ne_zero hd,
    Int.natAbs_mul, Int.natAbs_natCast, Int.natAbs_sign_of_ne_zero (Rat.num_ne_zero.mpr hd),
    one_mul, max_comm d.den]

/-- A fixed rational rescaling changes the height by at most the height of
the factor. -/
theorem rationalLogHeight_rescale {d : ℚ} (hd : d ≠ 0) (x : ℚ) :
    |rationalLogHeight x - rationalLogHeight (x/d)| ≤ rationalLogHeight d := by
  rw [abs_le]
  constructor
  · have h := rationalLogHeight_mul_le x d⁻¹
    rw [← div_eq_mul_inv, rationalLogHeight_inv hd] at h
    linarith
  · have h := rationalLogHeight_mul_le (x/d) d
    rw [div_mul_cancel₀ _ hd] at h
    linarith

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.rationalLogHeight_rescale
