module

public import NormalizedDuplication
public import NaiveHeightTelescoping
public import RationalHeightRescaling

public section

namespace EffectiveHeights.Squares22

open Filter WeierstrassCurve.Affine.Point
open scoped Topology

private theorem log_abscissaSize_some {d x y : ℚ} (h : (congruentCurve d).Nonsingular x y) :
    Real.log (abscissaSize (.some x y h)) = rationalLogHeight (x/d) := by
  simp only [abscissaSize, normalizedAbscissa, if_neg (some_ne_zero h), xRep_some,
    Matrix.cons_val_zero, rationalLogHeight]

/-- Normalizing the abscissa changes the logarithmic height by a bounded amount
for the fixed curve, including at the point at infinity. -/
theorem normalized_abscissa_logHeight_bound {d : ℚ} (hd : d ≠ 0)
    (P : (congruentCurve d).Point) :
    |rationalLogHeight (P.xRep 0) - Real.log (abscissaSize P)| ≤ rationalLogHeight d := by
  cases P with
  | zero =>
    rw [← zero_def, xRep_zero]
    simpa [abscissaSize, max_eq_left] using rationalLogHeight_nonneg d
  | some x y h =>
    rw [xRep_some, log_abscissaSize_some h]
    exact rationalLogHeight_rescale hd x

/-- Comparison for a double, given its half-scaled ordinary doubling limit. -/
theorem double_height_comparison_of_limit {d : ℚ} (hd : d ≠ 0)
    (P : (congruentCurve d).Point) {h : ℝ}
    (hlim : Tendsto (fun n : ℕ => rationalLogHeight (((2^n : ℕ) • (P+P)).xRep 0) / (2*4^n))
      atTop (𝓝 h)) :
    let ξ := ∑' i : ℕ, Real.log (1 + abscissaRatio ((2^i : ℕ) • (P+P))^2) / 4^(i+1)
    0 ≤ ξ ∧ ξ ≤ Real.log 2 / 3 ∧ h = Real.log (abscissaSize (P+P)) / 2 + ξ := by
  let O := normalizedDoublingOrbit hd (P+P)
  have hc : ∀ i, O.cancellation i = 1 :=
    normalizedDoublingOrbit_uncancelled hd (P+P) (normalizedAbscissa_double_parity hd P).2
  let f (n : ℕ) := rationalLogHeight (((2^n : ℕ) • (P+P)).xRep 0)
  have hb (n : ℕ) : |f n - O.logHeight n| ≤ rationalLogHeight d :=
    normalized_abscissa_logHeight_bound hd ((2^n : ℕ) • (P+P))
  have hcomp := O.height_comparison_of_limit hc hb hlim
  have h0 : O.logHeight 0 = Real.log (abscissaSize (P+P)) := by
    change Real.log (abscissaSize ((2^0 : ℕ) • (P+P))) = _
    rw [pow_zero, one_nsmul]
  rw [h0] at hcomp
  exact hcomp

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.normalized_abscissa_logHeight_bound
#print axioms EffectiveHeights.Squares22.double_height_comparison_of_limit
