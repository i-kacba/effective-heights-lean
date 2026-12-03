module

public import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

@[expose] public noncomputable section

namespace EffectiveHeights.Squares22

def gramCap : ℝ := 11091/10000
def offDiagCap : ℝ := 19/125
def shallowDepth : ℝ := 9/50
def deepDepth : ℝ := 4269/10000

def stepShape (e : ℝ) : ℝ := 4*(2-1/e)*(1-1/e)^2

theorem stepShape_bounds {e : ℝ} (he : 65 ≤ e) : 7 < stepShape e ∧ stepShape e < 8 := by
  have hep : 0 < e := by linarith
  have hi := one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 65) he
  have hp : 0 < 1/e := one_div_pos.mpr hep
  constructor
  · calc
      7 < (4*(2-1/65)*(1-1/65)^2 : ℝ) := by norm_num
      _ ≤ stepShape e := by
        unfold stepShape
        gcongr <;> linarith
  · have hs : (1-1/e)^2 ≤ 1 := by
      have h := pow_le_pow_left₀ (show 0 ≤ 1-1/e by linarith) (show 1-1/e ≤ 1 by linarith) 2
      simpa using h
    unfold stepShape
    have h := mul_le_mul_of_nonneg_left hs (show 0 ≤ 4*(2-1/e) by linarith)
    linarith

private theorem log_center_bound {e : ℝ} (he : 65 ≤ e) :
    6*Real.log 2 < Real.log e := by
  have hl := Real.log_lt_log (by positivity : 0 < (2 : ℝ)^6)
    (show (2 : ℝ)^6 < e by norm_num; linarith)
  rw [Real.log_pow] at hl
  norm_num at hl
  exact hl

theorem diagonal_log_cap {e : ℝ} (he : 65 ≤ e) :
    Real.log e + Real.log 2 / 2 < (13/12 : ℝ)*Real.log e ∧
      (13/12 : ℝ)*Real.log e < gramCap*Real.log e := by
  have hp := Real.log_pos (show 1 < e by linarith)
  exact ⟨by linarith only [log_center_bound he],
    mul_lt_mul_of_pos_right (by norm_num [gramCap]) hp⟩

/-- The residual off-diagonal allowance from the squared step estimate. -/
def residualLog (e : ℝ) : ℝ :=
  Real.log e/8 + Real.log 6/4 - Real.log (stepShape e)/8 - Real.log 2/6

theorem residual_log_caps {e : ℝ} (he : 65 ≤ e) :
    Real.log e/8 < residualLog e ∧ residualLog e < (85/576 : ℝ)*Real.log e ∧
      (85/576 : ℝ)*Real.log e < offDiagCap*Real.log e := by
  obtain ⟨hlo,hhi⟩ := stepShape_bounds he
  have hl := Real.log_lt_log (by norm_num : (0 : ℝ) < 7) hlo
  have hu := Real.log_lt_log (by linarith : 0 < stepShape e) hhi
  have h8 : Real.log 8 = 3*Real.log 2 := calc
    Real.log 8 = Real.log ((2 : ℝ)^3) := by norm_num
    _ = _ := by rw [Real.log_pow]; norm_num
  rw [h8] at hu
  have hc := Real.log_lt_log (by norm_num : (0 : ℝ) < 6^6)
    (by norm_num : (6^6 : ℝ) < 7^3*2^4*9)
  rw [Real.log_mul (by positivity) (by norm_num),
    Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow, Real.log_pow] at hc
  have h9 := Real.log_lt_log (by norm_num : (0 : ℝ) < 9^4)
    (by norm_num : (9^4 : ℝ) < 2^13)
  rw [Real.log_pow, Real.log_pow] at h9
  have hlow := Real.log_lt_log (by norm_num : (0 : ℝ) < 2^13)
    (by norm_num : (2^13 : ℝ) < 6^6)
  rw [Real.log_pow, Real.log_pow] at hlow
  refine ⟨?_,?_,mul_lt_mul_of_pos_right (by norm_num [offDiagCap])
    (Real.log_pos (show 1 < e by linarith))⟩
  · unfold residualLog
    norm_num at hlow
    linarith only [hu, hlow]
  · unfold residualLog
    norm_num at hc h9
    linarith only [hl,hc,h9,log_center_bound he]

theorem step_logs {e g : ℝ} (he : 65 ≤ e) (hg : 0 < g) (hs : 4*(e-1)^2*(2*e-1) ≤ g^2) :
    (3/2 : ℝ)*Real.log e ≤ Real.log g ∧
      Real.log (6*e^2/g)/4-Real.log 2/6 < offDiagCap*Real.log e := by
  have he0 : 0 < e := by linarith
  have hφ : 0 < stepShape e := by linarith [(stepShape_bounds he).1]
  have heq : e^3*stepShape e = 4*(e-1)^2*(2*e-1) := by
    unfold stepShape
    field_simp [he0.ne']
  have hl := Real.log_le_log (mul_pos (pow_pos he0 _) hφ)
    (show e^3*stepShape e ≤ g^2 by rwa [heq])
  rw [Real.log_mul (by positivity) hφ.ne', Real.log_pow, Real.log_pow] at hl
  norm_num at hl
  have hn := Real.log_nonneg (show 1 ≤ stepShape e by linarith [(stepShape_bounds he).1])
  refine ⟨by linarith only [hl,hn], ?_⟩
  rw [Real.log_div (by positivity) hg.ne', Real.log_mul (by norm_num) (by positivity), Real.log_pow]
  have hc := (residual_log_caps he).2.1.trans (residual_log_caps he).2.2
  unfold residualLog at hc
  norm_num
  linarith only [hl,hc]

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.diagonal_log_cap
#print axioms EffectiveHeights.Squares22.residual_log_caps
#print axioms EffectiveHeights.Squares22.step_logs
