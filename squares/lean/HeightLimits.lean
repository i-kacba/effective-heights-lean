module

public import RationalHeightRescaling
public import EffectiveHeights.SquaresRankTwo.Reduction
public import Mathlib.LinearAlgebra.QuadraticForm.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

@[expose] public noncomputable section

namespace EffectiveHeights.Squares22

open Filter WeierstrassCurve.Affine.Point
open scoped Topology

/-- The half-scaled doubling sequence for any choice of abscissa height. -/
def scaledDoubling {G : Type*} [AddCommGroup G]
    (f : G → ℝ) (P : G) (n : ℕ) : ℝ :=
  f ((2^n : ℕ) • P) / (2*4^n)

theorem scaledDoubling_succ {G : Type*} [AddCommGroup G]
    (f : G → ℝ) (P : G) (n : ℕ) :
    scaledDoubling f P (n+1) = scaledDoubling f (P+P) n / 4 := by
  have h : (2^(n+1) : ℕ) • P = (2^n : ℕ) • (P+P) := by
    rw [pow_succ, mul_nsmul, two_nsmul, nsmul_add]
  unfold scaledDoubling
  rw [h, pow_succ (4 : ℝ)]
  ring

def ordinaryXHeight {d : ℚ} (P : (congruentCurve d).Point) : ℝ :=
  rationalLogHeight (P.xRep 0)

/-- A characterisation of the normalisation `ĥ ∼ h(x)/2`. -/
def IsDoublingHeight {d : ℚ} (h : (congruentCurve d).Point → ℝ) : Prop :=
  ∀ P, Tendsto (scaledDoubling ordinaryXHeight P) atTop (𝓝 (h P))

theorem IsDoublingHeight.double {d : ℚ} {h : (congruentCurve d).Point → ℝ} (hh : IsDoublingHeight h)
    (P : (congruentCurve d).Point) : h (P+P) = 4*h P := by
  have ht := (tendsto_add_atTop_iff_nat 1).2 (hh P)
  simp only [scaledDoubling_succ] at ht
  have he := tendsto_nhds_unique ((hh (P+P)).div_const (4 : ℝ)) ht
  linarith

/-- The bridge properties for the half-scaled congruent-number height. -/
structure CongruentHeightSpec {d : ℚ} (naive h : (congruentCurve d).Point → ℝ) : Prop where
  naiveFormula : naive 0 = 0 ∧
    ∀ (x y : ℚ) (H : (congruentCurve d).Nonsingular x y),
      naive (.some x y H) = Real.log ((max x.num.natAbs x.den : ℕ) : ℝ)
  doublingLimit : ∀ P, Tendsto (scaledDoubling naive P) atTop (𝓝 (h P))
  quadratic : ∃ q : QuadraticMap ℤ (congruentCurve d).Point ℝ, ∀ P, q P = h P
  torsion : ∀ P, h P = 0 ↔ IsOfFinAddOrder P

/-- The reported affine and infinite naive heights identify the library's
height sequence with the ordinary rational abscissa sequence. -/
theorem CongruentHeightSpec.isDoublingHeight {d : ℚ}
    {naive h : (congruentCurve d).Point → ℝ} (H : CongruentHeightSpec naive h) :
    IsDoublingHeight h := by
  have he : naive = ordinaryXHeight := by
    funext P
    cases P with
    | zero =>
      rw [← zero_def, H.naiveFormula.1, ordinaryXHeight, xRep_zero]
      simp
    | some x y hs =>
      rw [H.naiveFormula.2, ordinaryXHeight, xRep_some, Matrix.cons_val_zero,
        rationalLogHeight_eq_log_max]
  simpa only [IsDoublingHeight, he] using H.doublingLimit

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.CongruentHeightSpec.isDoublingHeight
#print axioms EffectiveHeights.Squares22.IsDoublingHeight.double
