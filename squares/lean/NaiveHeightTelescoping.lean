module

public import DuplicationOrbit
public import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.LinearCombination

@[expose] public noncomputable section

namespace EffectiveHeights.Squares22.DuplicationOrbit

open Filter
open scoped Topology BigOperators

def logHeight (O : DuplicationOrbit) (i : ℕ) : ℝ := Real.log (O.size i)

def scaledLogHeight (O : DuplicationOrbit) (i : ℕ) : ℝ := O.logHeight i / (2*4^i)

/-- The full naïve logarithmic height gains two copies of `log (1+w²)`.
Halving gives the normalization used for the height comparison. -/
theorem logHeight_step (O : DuplicationOrbit) (i : ℕ) :
    O.logHeight (i+1) = 4*O.logHeight i + 2*Real.log (1 + O.ratio i^2) -
      Real.log (O.cancellation i) := by
  have hg : (0 : ℝ) < O.cancellation i := by exact_mod_cast O.cancellation_pos i
  have h := congrArg Real.log (O.size_step i)
  rw [Real.log_mul hg.ne' (O.size_pos (i+1)).ne',
    Real.log_mul (pow_ne_zero _ (O.size_pos i).ne') (by positivity),
    Real.log_pow, Real.log_pow] at h
  unfold logHeight
  push_cast at h
  linarith

theorem halfLogHeight_step (O : DuplicationOrbit) (i : ℕ) :
    O.logHeight (i+1) / 2 = 4*(O.logHeight i / 2) + Real.log (1 + O.ratio i^2) -
      Real.log (O.cancellation i) / 2 := by
  linarith only [O.logHeight_step i]

/-- Finite telescoping with the exact cancellation at every iteration. -/
theorem logHeight_telescope (O : DuplicationOrbit) (n : ℕ) :
    O.scaledLogHeight n = O.logHeight 0 / 2 +
      ∑ i ∈ Finset.range n, (Real.log (1 + O.ratio i^2) -
        Real.log (O.cancellation i) / 2) / 4^(i+1) := by
  induction n with
  | zero => simp [scaledLogHeight]
  | succ n ih =>
    rw [Finset.sum_range_succ, ← add_assoc, ← ih]
    unfold scaledLogHeight
    rw [logHeight_step, pow_succ (4 : ℝ) n]
    ring

/-- The correction for an orbit starting at a rational double has no
cancellation terms. -/
theorem logHeight_telescope_uncancelled (O : DuplicationOrbit) (hc : ∀ i, O.cancellation i = 1)
    (n : ℕ) :
    O.scaledLogHeight n = O.logHeight 0 / 2 +
      ∑ i ∈ Finset.range n, Real.log (1 + O.ratio i^2) / 4^(i+1) := by
  simpa only [hc, Nat.cast_one, Real.log_one, zero_div, sub_zero] using O.logHeight_telescope n

/-- Existence and bounds of the normalized naïve height limit on an
uncancelled orbit, with the correction given by its convergent series. -/
theorem tendsto_scaledLogHeight (O : DuplicationOrbit) (hc : ∀ i, O.cancellation i = 1) :
    let ξ := ∑' i : ℕ, Real.log (1 + O.ratio i^2) / 4^(i+1)
    0 ≤ ξ ∧ ξ ≤ Real.log 2 / 3 ∧
      Tendsto O.scaledLogHeight atTop (𝓝 (O.logHeight 0 / 2 + ξ)) := by
  let f (i : ℕ) := Real.log (1 + O.ratio i^2) / (4:ℝ)^(i+1)
  let g (i : ℕ) := Real.log 2 / (4:ℝ)^(i+1)
  have hg : HasSum g (Real.log 2 / 3) := by
    have h := (hasSum_geometric_of_lt_one (show 0 ≤ (1/4 : ℝ) by norm_num)
      (show (1/4 : ℝ) < 1 by norm_num)).mul_left (Real.log 2 / 4)
    have he : g = fun i => Real.log 2 / 4 * (1/4 : ℝ)^i := by
      funext i
      simp only [g, pow_succ, div_pow, one_pow]
      ring
    rw [he]
    convert h using 1 <;> try rfl
    ring
  have hf₀ (i : ℕ) : 0 ≤ f i := by
    unfold f
    exact div_nonneg (Real.log_nonneg (le_add_of_nonneg_right (sq_nonneg _))) (by positivity)
  have hf₁ (i : ℕ) : f i ≤ g i := by
    have ⟨h₀,h₁⟩ := O.ratio_bounds i
    apply div_le_div_of_nonneg_right _ (by positivity : (0 : ℝ) ≤ 4^(i+1))
    apply Real.log_le_log (by positivity)
    nlinarith [mul_nonneg h₀ (sub_nonneg.mpr h₁)]
  have hf := Summable.of_nonneg_of_le hf₀ hf₁ hg.summable
  refine ⟨tsum_nonneg hf₀, hg.tsum_eq ▸ hf.tsum_le_tsum hf₁ hg.summable, ?_⟩
  rw [show O.scaledLogHeight = (fun n : ℕ => O.logHeight 0 / 2 + ∑ i ∈ Finset.range n, f i) from
      funext (O.logHeight_telescope_uncancelled hc)]
  exact tendsto_const_nhds.add hf.hasSum.tendsto_sum_nat

/-- A uniformly bounded change in the unscaled height preserves the limit. -/
theorem tendsto_of_bounded_height_difference (O : DuplicationOrbit) (hc : ∀ i, O.cancellation i = 1)
    {f : ℕ → ℝ} {C : ℝ} (h : ∀ i, |f i - O.logHeight i| ≤ C) :
    let ξ := ∑' i : ℕ, Real.log (1 + O.ratio i^2) / 4^(i+1)
    0 ≤ ξ ∧ ξ ≤ Real.log 2 / 3 ∧
      Tendsto (fun n : ℕ => f n / (2*4^n)) atTop (𝓝 (O.logHeight 0 / 2 + ξ)) := by
  obtain ⟨hl,hu,hO⟩ := O.tendsto_scaledLogHeight hc
  refine ⟨hl,hu,?_⟩
  have he : Tendsto (fun n : ℕ => f n / (2*4^n) - O.scaledLogHeight n) atTop (𝓝 0) := by
    apply tendsto_zero_iff_norm_tendsto_zero.mpr
    have hG : Tendsto (fun n : ℕ => (C / 2) * (1/4 : ℝ)^n) atTop (𝓝 0) := by
      simpa only [mul_zero] using
        (tendsto_pow_atTop_nhds_zero_of_lt_one (show 0 ≤ (1/4 : ℝ) by norm_num)
          (show (1/4 : ℝ) < 1 by norm_num)).const_mul (C / 2)
    apply squeeze_zero (fun n => norm_nonneg _) _ hG
    intro n
    simp only [scaledLogHeight, Real.norm_eq_abs, ← sub_div, abs_div,
      abs_of_pos (show (0 : ℝ) < 2*4^n by positivity), div_pow, one_pow]
    rw [div_mul_div_comm, mul_one]
    exact div_le_div_of_nonneg_right (h n) (by positivity)
  simpa only [sub_add_cancel, zero_add] using he.add hO

/-- Identify a candidate height from the limit of any uniformly comparable
naïve height sequence. -/
theorem height_comparison_of_limit (O : DuplicationOrbit) (hc : ∀ i, O.cancellation i = 1)
    {f : ℕ → ℝ} {C h : ℝ} (hb : ∀ i, |f i - O.logHeight i| ≤ C)
    (hlim : Tendsto (fun n : ℕ => f n / (2*4^n)) atTop (𝓝 h)) :
    let ξ := ∑' i : ℕ, Real.log (1 + O.ratio i^2) / 4^(i+1)
    0 ≤ ξ ∧ ξ ≤ Real.log 2 / 3 ∧ h = O.logHeight 0 / 2 + ξ := by
  obtain ⟨hl,hu,hO⟩ := O.tendsto_of_bounded_height_difference hc hb
  exact ⟨hl,hu,tendsto_nhds_unique hlim hO⟩

end EffectiveHeights.Squares22.DuplicationOrbit

#print axioms EffectiveHeights.Squares22.DuplicationOrbit.logHeight_step
#print axioms EffectiveHeights.Squares22.DuplicationOrbit.halfLogHeight_step
#print axioms EffectiveHeights.Squares22.DuplicationOrbit.logHeight_telescope
#print axioms EffectiveHeights.Squares22.DuplicationOrbit.tendsto_scaledLogHeight
#print axioms EffectiveHeights.Squares22.DuplicationOrbit.tendsto_of_bounded_height_difference
#print axioms EffectiveHeights.Squares22.DuplicationOrbit.height_comparison_of_limit
