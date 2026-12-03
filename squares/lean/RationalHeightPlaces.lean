module

public import RationalHeightRescaling
public import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Data.Rat.Cast.Order

public section

namespace EffectiveHeights.Squares22

/-- The nonnegative pole order at a prime is the exponent in the
positive reduced denominator. -/
theorem rationalPoleOrder_eq_den_factorization {p : ℕ} (hp : p.Prime) (q : ℚ) :
    max 0 (-padicValRat p q) = (q.den.factorization p : ℤ) := by
  rw [q.den.factorization_def hp, padicValRat_def]
  by_cases h : p ∣ q.den
  · have hn : ¬ (p : ℤ) ∣ q.num := by
      intro hnum
      have hg := Nat.dvd_gcd (Int.ofNat_dvd_left.mp hnum) h
      rw [q.reduced.gcd_eq_one] at hg
      exact hp.ne_one (Nat.dvd_one.mp hg)
    rw [padicValInt.eq_zero_of_not_dvd hn, Nat.cast_zero, zero_sub, neg_neg,
      max_eq_right (Int.natCast_nonneg _)]
  · rw [padicValNat.eq_zero_of_not_dvd h, Nat.cast_zero, sub_zero, max_eq_left]
    exact neg_nonpos.mpr (Int.natCast_nonneg _)

/-- The rational naive height is a finite denominator term and a real term. -/
theorem rationalLogHeight_eq_log_den_add_real (q : ℚ) :
    rationalLogHeight q = Real.log (q.den : ℝ) + Real.log (max 1 |(q : ℝ)|) := by
  have hd : (0 : ℝ) < q.den := by exact_mod_cast q.pos
  have hmax : max |(q.num : ℝ)| (q.den : ℝ) = (q.den : ℝ) * max 1 |(q : ℝ)| := by
    rw [mul_max_of_nonneg _ _ hd.le, mul_one, Rat.cast_def, abs_div, abs_of_pos hd,
      mul_div_cancel₀ _ hd.ne', max_comm]
  unfold rationalLogHeight
  rw [Int.cast_natCast, abs_of_pos hd, hmax, Real.log_mul hd.ne']
  exact (lt_of_lt_of_le zero_lt_one (le_max_left ..)).ne'

theorem rationalLogHeight_eq_sum_primeFactors_add_real (q : ℚ) :
    rationalLogHeight q = q.den.factorization.sum (fun p t => t * Real.log p) +
      Real.log (max 1 |(q : ℝ)|) := by
  rw [rationalLogHeight_eq_log_den_add_real, Real.log_nat_eq_sum_factorization]

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.rationalPoleOrder_eq_den_factorization
#print axioms EffectiveHeights.Squares22.rationalLogHeight_eq_sum_primeFactors_add_real
