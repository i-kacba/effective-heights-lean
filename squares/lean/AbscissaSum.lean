module

public import NormalizedDuplication
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

@[expose] public section

namespace EffectiveHeights.Squares22

noncomputable def abscissaSum {d : ℚ} (P : (congruentCurve d).Point) : ℝ :=
  |((normalizedAbscissa P).1 : ℝ)| + |((normalizedAbscissa P).2 : ℝ)|

theorem abscissaSize_le_sum {d : ℚ} (P : (congruentCurve d).Point) :
    abscissaSize P ≤ abscissaSum P := by
  unfold abscissaSize abscissaSum
  exact max_le (le_add_of_nonneg_right (abs_nonneg _)) (le_add_of_nonneg_left (abs_nonneg _))

private theorem forms_abs_sum (a b : ℝ) :
    |doublingNumerator a b| + |doublingDenominator a b| ≤ (|a|+|b|)^4 ∧
      (a ≠ 0 → b ≠ 0 → |doublingNumerator a b| + |doublingDenominator a b| < (|a|+|b|)^4) := by
  have ordered (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hyx : y ≤ x) :
      (x^2+y^2)^2+4*x*y*|x^2-y^2| ≤ (x+y)^4 ∧
        (0 < x → 0 < y → (x^2+y^2)^2+4*x*y*|x^2-y^2| < (x+y)^4) := by
    rw [abs_of_nonneg (sub_nonneg.mpr (pow_le_pow_left₀ hy hyx 2))]
    have he : (x+y)^4-((x^2+y^2)^2+4*x*y*(x^2-y^2)) = 4*x*y^2*(x+2*y) := by ring
    exact ⟨sub_nonneg.mp (by rw [he]; positivity),
      fun hx' hy' => sub_pos.mp (by rw [he]; positivity)⟩
  have hform : |doublingNumerator a b| + |doublingDenominator a b| =
      (|a|^2+|b|^2)^2 + 4 * |a| * |b| * |(|a|)^2-(|b|)^2| := by
    unfold doublingNumerator doublingDenominator
    simp only [abs_of_nonneg (sq_nonneg (a^2+b^2)), abs_mul,
      abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 4), sq_abs]
  rw [hform]
  rcases le_total |b| |a| with h | h
  · obtain ⟨hle,hlt⟩ := ordered |a| |b| (abs_nonneg _) (abs_nonneg _) h
    exact ⟨hle,fun ha hb => hlt (abs_pos.mpr ha) (abs_pos.mpr hb)⟩
  · rw [show (|a|^2+|b|^2)^2 + 4 * |a| * |b| * |(|a|)^2-(|b|)^2| =
        (|b|^2+|a|^2)^2 + 4 * |b| * |a| * |(|b|)^2-(|a|)^2| by
          rw [abs_sub_comm (|a|^2)]; ring,
      add_comm |a| |b|]
    obtain ⟨hle,hlt⟩ := ordered |b| |a| (abs_nonneg _) (abs_nonneg _) h
    exact ⟨hle,fun ha hb => hlt (abs_pos.mpr hb) (abs_pos.mpr ha)⟩

/-- The sum of absolute reduced coordinates grows at most quartically.
The first step is strict when both coordinates are nonzero. -/
theorem abscissaSum_double {d : ℚ} (hd : d ≠ 0) (P : (congruentCurve d).Point) :
    abscissaSum (P+P) ≤ (abscissaSum P)^4 ∧
      ((normalizedAbscissa P).1 ≠ 0 → (normalizedAbscissa P).2 ≠ 0 →
        abscissaSum (P+P) < (abscissaSum P)^4) := by
  let a := (normalizedAbscissa P).1
  let b := (normalizedAbscissa P).2
  obtain ⟨g,hN,hD,hg⟩ := normalizedAbscissa_double_factor hd P
  have hg' : 1 ≤ g.natAbs := by
    change g.natAbs = duplicationCancellation P at hg
    rw [hg,duplicationCancellation_eq]
    split_ifs <;> decide
  have hgR : (1 : ℝ) ≤ |(g : ℝ)| := by
    rw [← Int.cast_abs, ← Int.natCast_natAbs, Int.cast_natCast]
    exact_mod_cast hg'
  have hN' := congrArg (fun z : ℤ => (z : ℝ)) hN
  have hD' := congrArg (fun z : ℤ => (z : ℝ)) hD
  have he : |doublingNumerator (a:ℝ) (b:ℝ)| + |doublingDenominator (a:ℝ) (b:ℝ)| =
      |(g:ℝ)| * abscissaSum (P+P) := by
    unfold abscissaSum a b
    push_cast [doublingNumerator,doublingDenominator] at hN' hD' ⊢
    rw [hN',hD',abs_mul,abs_mul,mul_add]
  have hle : abscissaSum (P+P) ≤
      |doublingNumerator (a:ℝ) (b:ℝ)| + |doublingDenominator (a:ℝ) (b:ℝ)| := by
    rw [he]
    have hs : 0 ≤ abscissaSum (P+P) := add_nonneg (abs_nonneg _) (abs_nonneg _)
    simpa only [one_mul] using mul_le_mul_of_nonneg_right hgR hs
  obtain ⟨h₁,h₂⟩ := forms_abs_sum (a:ℝ) (b:ℝ)
  exact ⟨hle.trans h₁,fun ha hb => hle.trans_lt
    (h₂ (by exact_mod_cast ha) (by exact_mod_cast hb))⟩

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.abscissaSum_double
