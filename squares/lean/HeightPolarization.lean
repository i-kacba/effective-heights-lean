module

public import HeightLimits
import Mathlib.Tactic.Linarith

@[expose] public noncomputable section

namespace EffectiveHeights.Squares22

variable {G : Type*} [AddCommGroup G]

def heightPolarization (h : G → ℝ) (P Q : G) : ℝ :=
  (h (P+Q)-h (P-Q))/4

/-- Half the usual polar bilinear map has the height itself on the diagonal. -/
theorem quadratic_height_polarization (q : QuadraticMap ℤ G ℝ) (P Q : G) :
    heightPolarization q P Q = ((1/2 : ℝ) • q.polarBilin) P Q := by
  have h := q.polar_neg_right P Q
  simp only [QuadraticMap.polar, ← sub_eq_add_neg, QuadraticMap.map_neg] at h
  simp only [heightPolarization, LinearMap.smul_apply, smul_eq_mul,
    QuadraticMap.polarBilin_apply_apply, QuadraticMap.polar]
  linarith only [h]

theorem CongruentHeightSpec.parallelogram {d : ℚ}
    {naive h : (congruentCurve d).Point → ℝ} (H : CongruentHeightSpec naive h)
    (P Q : (congruentCurve d).Point) : h (P+Q) + h (P-Q) = 2*h P + 2*h Q := by
  obtain ⟨q,hq⟩ := H.quadratic
  have hs := q.polar_neg_right P Q
  simp only [QuadraticMap.polar, ← sub_eq_add_neg, QuadraticMap.map_neg] at hs
  simp only [hq] at hs
  linarith only [hs]

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.quadratic_height_polarization
#print axioms EffectiveHeights.Squares22.CongruentHeightSpec.parallelogram
