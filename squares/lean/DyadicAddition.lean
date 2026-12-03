module

public import EffectiveHeights.SquaresRankTwo.Reduction
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

@[expose] public section

namespace EffectiveHeights.Squares22

/-- The short Weierstrass projective addition polynomials of
Renes, Costello and Batina (2016), specialized to `a₆ = 0`.
The two input representatives have coordinates `(x, y, z)` and `(u, v, w)`. -/
def shortAddCoordinates {R : Type*} [CommRing R] (a x y z u v w : R) : R × R × R :=
  let xy := x * v + y * u
  let xz := x * w + z * u
  let yz := y * w + z * v
  let n := 3 * x * u + a * z * w
  let b := a * (x * u - a * z * w)
  let l := y * v - a * xz
  let m := y * v + a * xz
  (xy * l - yz * b, l * m + n * b, yz * m + xy * n)

/-- The formula is of degree two in each projective representative. -/
theorem shortAddCoordinates_scale {R : Type*} [CommRing R] (a x y z u v w c d : R) :
    shortAddCoordinates a (c*x) (c*y) (c*z) (d*u) (d*v) (d*w) =
      let P := shortAddCoordinates a x y z u v w
      ((c*d)^2 * P.1, (c*d)^2 * P.2.1, (c*d)^2 * P.2.2) := by
  simp only [shortAddCoordinates, Prod.mk.injEq]
  refine ⟨?_, ?_, ?_⟩ <;> ring

private theorem chord_identities {a x y u v s : ℚ}
    (h : y^2 = x^3 + a*x) (hline : v = y + s*(u-x))
    (hsec : s*(y+v) = x^2+x*u+u^2+a) :
    let (X,Y,Z) := shortAddCoordinates a x y 1 u v 1
    let X' := s^2-x-u
    X = X'*Z ∧ Y = (s*(x-X')-y)*Z := by
  have ha : a = s*(y+v) - (x^2+x*u+u^2) := by linear_combination -hsec
  rw [ha, hline] at h ⊢
  simp only [shortAddCoordinates, mul_one, one_mul]
  constructor
  · linear_combination
      (-3*(-s^3*u+s^3*x-2*s^2*y-s*u*x+s*x^2-u*y-x*y))*h
  · linear_combination
      (-3*(s^4*u-s^4*x+2*s^3*y-2*s^2*u^2+2*s^2*u*x-3*s*u*y-s*x*y
        +u^3+2*u^2*x+2*u*x^2+x^3-y^2))*h

open WeierstrassCurve.Affine

/-- At a nonvertical chord or tangent, the homogeneous polynomials give
Mathlib's affine sum after division by their last coordinate. -/
theorem shortAddCoordinates_affine {d x y u v : ℚ}
    (hP : (congruentCurve d).Nonsingular x y) (hQ : (congruentCurve d).Nonsingular u v)
    (hxy : ¬ (x = u ∧ y = (congruentCurve d).negY u v)) :
    let C := shortAddCoordinates (-d^2) x y 1 u v 1
    let s := (congruentCurve d).slope x u y v
    C.1 = (congruentCurve d).addX x u s * C.2.2 ∧
      C.2.1 = (congruentCurve d).addY x u y s * C.2.2 := by
  have h₁ : y^2 = x^3 + (-d^2)*x := by
    simpa [congruentCurve, add_comm, add_left_comm, add_assoc] using
      ((congruentCurve d).equation_iff x y).mp hP.1
  have h₂ : v^2 = u^3 + (-d^2)*u := by
    simpa [congruentCurve, add_comm, add_left_comm, add_assoc] using
      ((congruentCurve d).equation_iff u v).mp hQ.1
  let s := (congruentCurve d).slope x u y v
  have hneg (b c : ℚ) : (congruentCurve d).negY b c = -c := by simp [negY, congruentCurve]
  have hs : v = y+s*(u-x) ∧ s*(y+v) = x^2+x*u+u^2+(-d^2) := by
    by_cases hx : x = u
    · subst u
      have hy : y ≠ (congruentCurve d).negY x v := fun h => hxy ⟨rfl, h⟩
      have hv : y = v := Y_eq_of_Y_ne hP.1 hQ.1 rfl hy
      subst v
      rw [hneg] at hxy
      have hy' : y ≠ 0 := fun h => hxy ⟨rfl, by rw [h, neg_zero]⟩
      have hadd : y + y ≠ 0 := by intro h; apply hy'; linarith
      refine ⟨by ring, ?_⟩
      dsimp only [s]
      rw [slope_of_Y_ne rfl hy, hneg]
      simp only [congruentCurve, mul_zero, zero_mul, add_zero, sub_zero, sub_neg_eq_add]
      field_simp [hadd]
      ring
    · have hdx : u-x ≠ 0 := sub_ne_zero.mpr (Ne.symm hx)
      have hline : s*(u-x) = v-y := by
        dsimp only [s]
        rw [slope_of_X_ne hx]
        field_simp [sub_ne_zero.mpr hx]
        ring
      refine ⟨by rw [hline]; ring, ?_⟩
      apply mul_right_cancel₀ hdx
      linear_combination (y+v)*hline + h₂ - h₁
  have hx : (congruentCurve d).addX x u s = s^2-x-u := by simp [addX, congruentCurve]
  have hy : (congruentCurve d).addY x u y s = s*(x-(s^2-x-u))-y := by
    rw [addY, hneg, negAddY, hx]
    ring
  dsimp only
  rw [show (congruentCurve d).slope x u y v = s from rfl, hx, hy]
  exact chord_identities h₁ hs.1 hs.2

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.shortAddCoordinates_affine
#print axioms EffectiveHeights.Squares22.shortAddCoordinates_scale
