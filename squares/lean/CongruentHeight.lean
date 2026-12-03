module

public import NormalizedHeightComparison
public import HeightLimits
import Mathlib.Tactic.Linarith

@[expose] public section

namespace EffectiveHeights.Squares22

open Filter
open scoped Topology

noncomputable def normalizedXHeight {d : ℚ} (P : (congruentCurve d).Point) : ℝ :=
  Real.log (abscissaSize P)

noncomputable def doublingCorrection {d : ℚ} (P : (congruentCurve d).Point) : ℝ :=
  ∑' i : ℕ, Real.log (1 + abscissaRatio ((2^i : ℕ) • P)^2) / 4^(i+1)

private theorem double_limit_tendsto {d : ℚ} (hd : d ≠ 0)
    (P : (congruentCurve d).Point) :
    Tendsto (scaledDoubling normalizedXHeight (P+P)) atTop
      (𝓝 (normalizedXHeight (P+P)/2 + doublingCorrection (P+P))) ∧
    Tendsto (scaledDoubling ordinaryXHeight (P+P)) atTop
      (𝓝 (normalizedXHeight (P+P)/2 + doublingCorrection (P+P))) := by
  let R := P+P
  let O := normalizedDoublingOrbit hd R
  have hc : ∀ i, O.cancellation i = 1 :=
    normalizedDoublingOrbit_uncancelled hd R (normalizedAbscissa_double_parity hd P).2
  have h₀ : O.logHeight 0 = normalizedXHeight R := by
    change normalizedXHeight ((2^0 : ℕ) • R) = normalizedXHeight R
    rw [pow_zero, one_nsmul]
  have h₁ := (O.tendsto_scaledLogHeight hc).2.2
  have h₂ := (O.tendsto_of_bounded_height_difference (f := fun n =>
    ordinaryXHeight ((2^n : ℕ) • R)) hc (fun n =>
      normalized_abscissa_logHeight_bound hd ((2^n : ℕ) • R))).2.2
  rw [h₀] at h₁ h₂
  exact ⟨h₁,h₂⟩

theorem IsDoublingHeight.tendsto_normalized {d : ℚ} (hd : d ≠ 0)
    {h : (congruentCurve d).Point → ℝ} (hh : IsDoublingHeight h)
    (P : (congruentCurve d).Point) :
    Tendsto (scaledDoubling normalizedXHeight P) atTop (𝓝 (h P)) := by
  have ⟨hn,ho⟩ := double_limit_tendsto hd P
  rw [tendsto_nhds_unique ho (hh (P+P)), hh.double] at hn
  apply (tendsto_add_atTop_iff_nat 1).1
  have hcancel : 4*h P/4 = h P := by ring
  simpa only [scaledDoubling_succ, hcancel] using hn.div_const 4

theorem IsDoublingHeight.double_comparison {d : ℚ} (hd : d ≠ 0)
    {h : (congruentCurve d).Point → ℝ} (hh : IsDoublingHeight h)
    (P : (congruentCurve d).Point) :
    0 ≤ doublingCorrection (P+P) ∧ doublingCorrection (P+P) ≤ Real.log 2/3 ∧
      h (P+P) = normalizedXHeight (P+P)/2 + doublingCorrection (P+P) :=
  double_height_comparison_of_limit hd P (hh (P+P))

/-- On every point the first as well as the later duplication errors are
accounted for. The only possible cancellation has size four. -/
theorem IsDoublingHeight.comparison {d : ℚ} (hd : d ≠ 0)
    {h : (congruentCurve d).Point → ℝ} (hh : IsDoublingHeight h)
    (P : (congruentCurve d).Point) :
    normalizedXHeight P/2-Real.log 2/4 ≤ h P ∧
      h P ≤ normalizedXHeight P/2+Real.log 2/3 := by
  let O := normalizedDoublingOrbit hd P
  have hstep := O.halfLogHeight_step 0
  have hzero : O.logHeight 0 = normalizedXHeight P := by
    change normalizedXHeight ((2^0 : ℕ) • P) = normalizedXHeight P
    rw [pow_zero, one_nsmul]
  have hone : O.logHeight 1 = normalizedXHeight (P+P) := by
    change normalizedXHeight ((2^1 : ℕ) • P) = normalizedXHeight (P+P)
    rw [pow_one, two_nsmul]
  rw [hzero,hone] at hstep
  obtain ⟨hw₀,hw₁⟩ := O.ratio_bounds 0
  have hl : 0 ≤ Real.log (1+(O.ratio 0)^2) :=
    Real.log_nonneg (le_add_of_nonneg_right (sq_nonneg _))
  have hu : Real.log (1+(O.ratio 0)^2) ≤ Real.log 2 := by
    apply Real.log_le_log (by positivity)
    nlinarith only [mul_nonneg hw₀ (sub_nonneg.mpr hw₁),hw₁]
  have hg : O.cancellation 0 = 1 ∨ O.cancellation 0 = 4 := by
    change duplicationCancellation ((2^0 : ℕ) • P) = 1 ∨
      duplicationCancellation ((2^0 : ℕ) • P) = 4
    rw [pow_zero,one_nsmul,duplicationCancellation_eq]
    split_ifs <;> simp
  have hlog : Real.log 4 = 2*Real.log 2 := calc
    Real.log 4 = Real.log ((2 : ℝ)^2) := by norm_num
    _ = _ := by rw [Real.log_pow]; norm_num
  obtain ⟨hξ₀,hξ₁,hξ⟩ := hh.double_comparison hd P
  rw [hh.double] at hξ
  rcases hg with hg | hg <;> rw [hg] at hstep
  · simp only [Nat.cast_one, Real.log_one, zero_div, sub_zero] at hstep
    constructor <;> linarith only [hstep,hl,hu,hξ,hξ₀,hξ₁, Real.log_nonneg (by norm_num : (1 : ℝ) ≤ 2)]
  · have hcast : ((4 : ℕ) : ℝ) = 4 := by norm_num
    rw [hcast,hlog] at hstep
    constructor <;> linarith only [hstep,hl,hu,hξ,hξ₀,hξ₁, Real.log_nonneg (by norm_num : (1 : ℝ) ≤ 2)]

theorem IsDoublingHeight.raw_comparison {d : ℚ} (hd : d ≠ 0)
    {h : (congruentCurve d).Point → ℝ} (hh : IsDoublingHeight h)
    (P : (congruentCurve d).Point) :
    ordinaryXHeight P/2-rationalLogHeight d/2-Real.log 2/4 ≤ h P ∧
      h P ≤ ordinaryXHeight P/2+rationalLogHeight d/2+Real.log 2/3 := by
  have hr := abs_le.mp (normalized_abscissa_logHeight_bound hd P)
  change -rationalLogHeight d ≤ ordinaryXHeight P - normalizedXHeight P ∧
    ordinaryXHeight P - normalizedXHeight P ≤ rationalLogHeight d at hr
  have hc := hh.comparison hd P
  exact ⟨by linarith only [hc.1,hr.2],by linarith only [hc.2,hr.1]⟩

private theorem normalized_denominator_pos {d : ℚ} {R : (congruentCurve d).Point} (hR : R ≠ 0) :
    0 < (normalizedAbscissa R).2 := by
  unfold normalizedAbscissa
  rw [if_neg hR]
  change 0 < ((R.xRep 0 / d).den : ℤ)
  exact_mod_cast (R.xRep 0 / d).pos

theorem IsDoublingHeight.double_denominator_bound {d : ℚ} (hd : d ≠ 0)
    {h : (congruentCurve d).Point → ℝ} (hh : IsDoublingHeight h)
    (P : (congruentCurve d).Point) (hP : P+P ≠ 0) :
    Real.log ((normalizedAbscissa (P+P)).2 : ℝ)/2 ≤ h (P+P) := by
  have hden : (0 : ℝ) < (normalizedAbscissa (P+P)).2 := by
    exact_mod_cast normalized_denominator_pos hP
  have hs : ((normalizedAbscissa (P+P)).2 : ℝ) ≤ abscissaSize (P+P) :=
    (le_abs_self _).trans (le_max_right ..)
  have hl := Real.log_le_log hden hs
  obtain ⟨hξ,_,he⟩ := hh.double_comparison hd P
  unfold normalizedXHeight at he
  linarith only [hl,hξ,he]

theorem IsDoublingHeight.double_floor {d : ℚ} (hd : d ≠ 0)
    {h : (congruentCurve d).Point → ℝ} (hh : IsDoublingHeight h)
    (P : (congruentCurve d).Point) (hP : P+P ≠ 0) :
    Real.log 2/2 ≤ h (P+P) := by
  have hden := normalized_denominator_pos hP
  obtain ⟨k,hk⟩ := (normalizedAbscissa_double_parity hd P).2
  have hb : (2 : ℝ) ≤ ((normalizedAbscissa (P+P)).2 : ℝ) := by
    exact_mod_cast (show (2 : ℤ) ≤ (normalizedAbscissa (P+P)).2 by omega)
  have hl := Real.log_le_log (by norm_num : (0 : ℝ) < 2) hb
  exact (div_le_div_of_nonneg_right hl (by norm_num)).trans (hh.double_denominator_bound hd P hP)

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.IsDoublingHeight.tendsto_normalized
#print axioms EffectiveHeights.Squares22.IsDoublingHeight.double_comparison
#print axioms EffectiveHeights.Squares22.IsDoublingHeight.comparison
#print axioms EffectiveHeights.Squares22.IsDoublingHeight.raw_comparison
#print axioms EffectiveHeights.Squares22.IsDoublingHeight.double_denominator_bound
#print axioms EffectiveHeights.Squares22.IsDoublingHeight.double_floor
