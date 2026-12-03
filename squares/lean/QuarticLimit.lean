module

public import HeightLimits
import Mathlib.Tactic.Linarith

public section

namespace EffectiveHeights.Squares22

open Filter
open scoped Topology

/-- The first strict log-sum drop bounds the doubling limit. The sum of
the absolute coordinates controls their maximum at each iterate. -/
theorem doubling_limit_lt_log_sum {G : Type*} [AddCommGroup G]
    {coordMax coordSum : G → ℝ} {P : G} {h : ℝ}
    (hpos : ∀ Q, 0 < coordMax Q) (hmax : ∀ Q, coordMax Q ≤ coordSum Q)
    (hstep : ∀ Q, coordSum (Q+Q) ≤ (coordSum Q)^4)
    (hfirst : coordSum (P+P) < (coordSum P)^4)
    (hlim : Tendsto (scaledDoubling (fun Q => Real.log (coordMax Q)) P) atTop (𝓝 h)) :
    h < Real.log (coordSum P)/2 := by
  let f (Q : G) := Real.log (coordSum Q)
  let s := scaledDoubling f P
  have hl (Q : G) : f (Q+Q)/4 ≤ f Q := by
    have H := Real.log_le_log ((hpos (Q+Q)).trans_le (hmax (Q+Q))) (hstep Q)
    rw [Real.log_pow] at H
    norm_num at H
    unfold f
    linarith
  have hmono (n : ℕ) : s (n+1) ≤ s n := by
    change scaledDoubling f P (n+1) ≤ scaledDoubling f P n
    rw [scaledDoubling_succ]
    let Q := (2^n : ℕ) • P
    have hq : (2^n : ℕ) • (P+P) = Q+Q := nsmul_add ..
    unfold scaledDoubling
    rw [hq]
    change f (Q+Q)/(2*4^n)/4 ≤ f Q/(2*4^n)
    rw [div_right_comm]
    exact div_le_div_of_nonneg_right (hl Q) (by positivity)
  have htail (n : ℕ) : s (n+1) ≤ s 1 := by
    induction n with
    | zero => rfl
    | succ n ih => exact (hmono (n+1)).trans ih
  have hlt : s 1 < Real.log (coordSum P)/2 := by
    have H := Real.log_lt_log ((hpos (P+P)).trans_le (hmax (P+P))) hfirst
    rw [Real.log_pow] at H
    norm_num at H
    change scaledDoubling f P (0+1) < _
    rw [scaledDoubling_succ]
    simp only [scaledDoubling, pow_zero, one_nsmul, mul_one, f]
    linarith
  have ht := hlim.comp (tendsto_add_atTop_nat 1)
  apply lt_of_le_of_lt (le_of_tendsto' ht fun n => ?_) hlt
  change scaledDoubling _ P (n+1) ≤ s 1
  apply le_trans _ (htail n)
  unfold scaledDoubling s f
  exact div_le_div_of_nonneg_right (Real.log_le_log (hpos _) (hmax _)) (by positivity)

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.doubling_limit_lt_log_sum
