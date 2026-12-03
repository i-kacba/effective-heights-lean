module

public import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

public section

namespace EffectiveHeights.Squares22

theorem doubling_sum_lt_quartic {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    (a^2+b^2)^2+4*a*b*(a^2-b^2) < (a+b)^4 := by
  have h : 0 < 4*a*b^2*(a+2*b) := by positivity
  nlinarith only [h]

/-- The real-place estimate for the two normalized chord numerators.
The ordinates are chosen positive, as in Proposition 4.5. -/
theorem real_chord_log_bound {u v y z : ℝ} (hu : 1 < u) (hv : 1 < v) (hne : u ≠ v)
    (hy : 0 < y) (hz : 0 < z) (ey : y^2 = u^3-u) (ez : z^2 = v^3-v) :
    let b := (u+v)*(u*v-1)
    let c := 2*y*z
    Real.log ((b+c)/(b-c))/4 < Real.log (2*(u+v)/|u-v|)/2 := by
  let b := (u+v)*(u*v-1)
  let c := 2*y*z
  let d := |u-v|
  let w := u*v+1
  have hu0 : 0 < u := by linarith
  have hv0 : 0 < v := by linarith
  have huv : 1 < u*v := by nlinarith only [mul_lt_mul_of_pos_left hv hu0, hu]
  have hb : 0 < b := mul_pos (add_pos hu0 hv0) (sub_pos.mpr huv)
  have hc : 0 < c := by unfold c; positivity
  have hd : 0 < d := abs_pos.mpr (sub_ne_zero.mpr hne)
  have hw : 0 < w := by unfold w; positivity
  have hdisc : b^2-c^2 = (d*w)^2 := by
    dsimp [b,c,d,w]
    simp only [mul_pow, sq_abs, ey, ez]
    ring
  have hbc : 0 < b-c := by
    by_contra! h
    nlinarith only [hdisc, sq_pos_of_ne_zero (mul_pos hd hw).ne',
      mul_nonneg (show 0 ≤ c-b by linarith) (show 0 ≤ c+b by linarith)]
  have hn : 0 < b+c := add_pos hb hc
  have he : (b+c)/(b-c) = ((b+c)/(d*w))^2 := by
    rw [div_pow]
    apply (div_eq_div_iff hbc.ne' (pow_ne_zero _ (mul_pos hd hw).ne')).2
    nlinarith only [congrArg ((b+c) * ·) hdisc]
  have hbound : (b+c)/(d*w) < 2*(u+v)/d := by
    have h₀ : b+c < 2*b := by linarith
    have h₁ : 2*b < (2*(u+v))*w := by
      dsimp [b,w]
      nlinarith only [hu0,hv0]
    calc
      _ < (2*(u+v)*w)/(d*w) := div_lt_div_of_pos_right (h₀.trans h₁) (mul_pos hd hw)
      _ = _ := by field_simp [hd.ne', hw.ne'] <;> ring
  change Real.log ((b+c)/(b-c))/4 < _
  rw [he, Real.log_pow]
  have h := Real.log_lt_log (div_pos hn (mul_pos hd hw)) hbound
  norm_num
  linarith only [h]

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.doubling_sum_lt_quartic
#print axioms EffectiveHeights.Squares22.real_chord_log_bound
