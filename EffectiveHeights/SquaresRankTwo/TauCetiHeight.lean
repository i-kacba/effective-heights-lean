import EffectiveHeights.SquaresRankTwo.Reduction
import TauCeti.AlgebraicGeometry.EllipticCurve.CanonicalHeight.Basic
import Mathlib.NumberTheory.Height.NumberField

/-!
# Tau Ceti's canonical height on the congruent-number curve

A usability check of the Tau Ceti dependency for the squares work. For `d ≠ 0` the model
`congruentCurve d`, that is `y² = x³ − d²x` over `ℚ`, is elliptic, and Tau Ceti's Néron–Tate
height applies to its points.

**Normalisation.** Tau Ceti's `Point.canonicalHeight` is `lim h(x(2ⁿP)) / 4ⁿ`, where the naïve
height of an affine point is the logarithmic height of its abscissa, `log max(|num x|, den x)`,
and the point at infinity has naïve height `0`. The squares papers use half of this limit,
`ĥ(P) = lim h(x(2ⁿP)) / (2·4ⁿ)`; `squaresHeight` is that convention. The papers' normalised
abscissa `X = x/D` is not used here.
-/

namespace EffectiveHeights.Squares22

open WeierstrassCurve WeierstrassCurve.Affine Filter Topology

/-- `y² = x³ − d²x` is elliptic for `d ≠ 0`: its discriminant is `64 d⁶`. -/
theorem congruentCurve_isElliptic {d : ℚ} (hd : d ≠ 0) : (congruentCurve d).IsElliptic := by
  rw [isElliptic_iff]
  have hΔ : (congruentCurve d).Δ = 64 * d ^ 6 := by
    simp only [congruentCurve, Δ, b₂, b₄, b₆, b₈]
    ring
  rw [hΔ]
  exact isUnit_iff_ne_zero.mpr (mul_ne_zero (by norm_num) (pow_ne_zero 6 hd))

/-- The canonical height in the normalisation of the squares papers: half of Tau Ceti's. -/
noncomputable def squaresHeight {d : ℚ} (P : (congruentCurve d).Point) : ℝ :=
  P.canonicalHeight / 2

/-- **Bridge to Tau Ceti.** On `y² = x³ − d²x` over `ℚ` with `d ≠ 0`: the naïve height is
`0` at infinity and `log max(|num x|, den x)` at an affine point; the squares-paper height
`squaresHeight = canonicalHeight / 2` is the limit of `h(x(2ⁿP)) / (2·4ⁿ)`; it is a quadratic
form on the point group; and it vanishes exactly on the torsion points. -/
theorem congruent_canonical_height {d : ℚ} (hd : d ≠ 0) :
    ((0 : (congruentCurve d).Point).naiveHeight = 0 ∧
      ∀ (x y : ℚ) (h : (congruentCurve d).Nonsingular x y),
        (Point.some x y h).naiveHeight = Real.log ((max x.num.natAbs x.den : ℕ) : ℝ)) ∧
    (∀ P : (congruentCurve d).Point,
      Tendsto (fun n : ℕ ↦ ((2 ^ n) • P).naiveHeight / (2 * 4 ^ n)) atTop
        (𝓝 (squaresHeight P))) ∧
    (∃ q : QuadraticMap ℤ (congruentCurve d).Point ℝ, ∀ P, q P = squaresHeight P) ∧
    ∀ P : (congruentCurve d).Point, squaresHeight P = 0 ↔ IsOfFinAddOrder P := by
  have := congruentCurve_isElliptic hd
  refine ⟨⟨Point.naiveHeight_zero, fun x y h ↦ ?_⟩, fun P ↦ ?_,
    ⟨(1 / 2 : ℝ) • canonicalHeightQuadratic (congruentCurve d), fun P ↦ ?_⟩, fun P ↦ ?_⟩
  · rw [Point.naiveHeight_eq_logHeight₁, Point.xRep_some, Matrix.cons_val_zero]
    exact Rat.logHeight₁_eq_log_max x
  · refine ((Point.tendsto_naiveHeight_two_pow_nsmul_div_four_pow P).div_const 2).congr
      fun n ↦ ?_
    ring
  · rw [smul_apply, canonicalHeightQuadratic_apply, smul_eq_mul, squaresHeight]
    ring
  · rw [squaresHeight, div_eq_zero_iff, or_iff_left two_ne_zero,
      Point.canonicalHeight_eq_zero_iff_isOfFinAddOrder]

end EffectiveHeights.Squares22
