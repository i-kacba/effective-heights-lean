module

public import Mathlib.Algebra.Order.Field.Rat
import CubeProgressionDescent
import Mathlib.Algebra.Order.Ring.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The 3-isogeny coordinate formulas turn the fixed Mordell-curve calculation
into Legendre's theorem on three cubes in arithmetic progression. -/

namespace EffectiveHeights.RankOne

/-- Three integer cubes in arithmetic progression with nonzero middle term coincide. -/
@[expose] public def CubeArithmeticProgression : Prop :=
  ∀ a b c : ℤ, c ≠ 0 → a^3 + b^3 = 2*c^3 → a = b

private theorem rational_cubes_eq_of_sum_two (euler : CubeArithmeticProgression)
    {u v : ℚ} (h : u^3 + v^3 = 2) : u = v := by
  let d : ℤ := u.den * v.den
  let a : ℤ := u.num * v.den
  let b : ℤ := v.num * u.den
  have hd : (d : ℚ) ≠ 0 := by dsimp [d]; push_cast; positivity
  have ha : (a : ℚ) = u * d := by
    have H := (div_eq_iff (by positivity : (u.den : ℚ) ≠ 0)).mp (Rat.num_div_den u)
    dsimp [a, d]
    push_cast
    rw [H]
    ring
  have hb : (b : ℚ) = v * d := by
    have H := (div_eq_iff (by positivity : (v.den : ℚ) ≠ 0)).mp (Rat.num_div_den v)
    dsimp [b, d]
    push_cast
    rw [H]
    ring
  have hab : a^3 + b^3 = 2*d^3 := by
    apply Int.cast_injective (α := ℚ)
    push_cast
    rw [ha, hb, mul_pow, mul_pow, ← add_mul, h]
  have heq : u * (d : ℚ) = v * d := by rw [← ha, ← hb, euler a b d (by exact_mod_cast hd) hab]
  exact mul_right_cancel₀ hd heq

/-- Only the coordinate equations for the 3-isogeny are used here. -/
public theorem mordell_one_abscissa_of_cube_arithmetic_progression (euler : CubeArithmeticProgression)
    (x y : ℚ) (h : y^2 = x^3+1) (hx : x ≠ 0) (hy : y ≠ 0) : x = 2 := by
  let X := (x^3+4)/x^2
  let Y := y*(x^3-8)/x^3
  have he : Y^2 = X^3-27 := by
    dsimp [X, Y]
    calc
      (y*(x^3-8)/x^3)^2 = (y^2*(x^3-8)^2)/x^6 := by
        rw [div_pow, mul_pow, ← pow_mul]
      _ = ((x^3+4)/x^2)^3-27 := by
        rw [h]
        field_simp [hx]
        ring
  have hX : X ≠ 0 := by
    intro H
    rw [H] at he
    nlinarith [sq_nonneg Y]
  have hd : 3*X ≠ 0 := mul_ne_zero (by norm_num) hX
  have hsum : ((9+Y)/(3*X))^3 + ((9-Y)/(3*X))^3 = 2 := by
    rw [div_pow, div_pow, ← add_div]
    apply (div_eq_iff (pow_ne_zero 3 hd)).mpr
    linear_combination 54*he
  have heq := rational_cubes_eq_of_sum_two euler hsum
  have hy₀ : Y = 0 := by
    have H := (div_left_inj' hd).mp heq
    linarith only [H]
  have hc := (mul_eq_zero.mp ((div_eq_zero_iff.mp hy₀).resolve_right (pow_ne_zero 3 hx))).resolve_left hy
  exact (Odd.strictMono_pow (show Odd 3 by decide)).injective (by linarith only [hc])

/-- The nonzero-coordinate rational points on the coefficient-one model have abscissa two. -/
public theorem mordell_one_abscissa (x y : ℚ) (h : y^2 = x^3+1) (hx : x ≠ 0) (hy : y ≠ 0) :
    x = 2 := mordell_one_abscissa_of_cube_arithmetic_progression cube_arithmetic_progression x y h hx hy

#print axioms mordell_one_abscissa_of_cube_arithmetic_progression
#print axioms mordell_one_abscissa

end EffectiveHeights.RankOne
