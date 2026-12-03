module

public import Mathlib.NumberTheory.FLT.Three
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

namespace EffectiveHeights.ProgrammeA

public theorem crossing_mordell_abscissa {x y : ℚ} (h : y ^ 2 = x ^ 3 - 432) : x = 12 := by
  have hx : x ≠ 0 := by
    intro hz
    have hneg : y ^ 2 = -432 := by simpa [hz] using h
    have hn := sq_nonneg y
    rw [hneg] at hn
    norm_num at hn
  have hd := mul_ne_zero (show (6 : ℚ) ≠ 0 by norm_num) hx
  have hexp : (36 + y) ^ 3 + (36 - y) ^ 3 = (6 * x) ^ 3 := by
    linear_combination 216 * h
  have hsum : ((36 + y) / (6 * x)) ^ 3 + ((36 - y) / (6 * x)) ^ 3 = 1 ^ 3 := by
    rw [div_pow, div_pow, ← add_div, hexp, div_self (pow_ne_zero _ hd), one_pow]
  have hy : y = -36 ∨ y = 36 := by
    by_cases ha : 36 + y = 0
    · left
      linear_combination ha
    by_cases hb : 36 - y = 0
    · exact Or.inr (sub_eq_zero.mp hb).symm
    exfalso
    exact (fermatLastTheoremFor_iff_rat.mp fermatLastTheoremThree)
      _ _ _ (div_ne_zero ha hd) (div_ne_zero hb hd) (by norm_num) hsum
  apply (show Odd (3 : ℕ) by decide).pow_injective
  rcases hy with rfl | rfl <;> linear_combination -h

end EffectiveHeights.ProgrammeA
