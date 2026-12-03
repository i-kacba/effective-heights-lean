module

public import EffectiveHeights.CrossingFermat
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination

@[expose] public section

namespace EffectiveHeights.ProgrammeA

def disc {K : Type*} [CommRing K] (a b c : K) : K :=
  (a ^ 3 - b ^ 3 - c ^ 3) ^ 2 - 4 * b ^ 3 * c ^ 3

theorem mixed_discriminant {K : Type*} [CommRing K] (t : K) :
    disc (t * (t + 1)) (t + 1) (t ^ 2 + t + 1) =
      - t ^ 3 * (t ^ 2 + t + 1) ^ 2 * (4 * t ^ 2 + 7 * t + 4) := by
  unfold disc
  ring

theorem mixed_first_ordinate {K : Type*} [CommRing K] (t : K) :
    (t * (t + 1)) ^ 3 - (t + 1) ^ 3 - (t ^ 2 + t + 1) ^ 3 =
      -(t ^ 2 + t + 1) * (3 * t ^ 2 + 4 * t + 2) := by
  ring

theorem mixed_monotonicity_numerator {K : Type*} [CommRing K] (t : K) :
    2 * t * (4 * t ^ 2 + 7 * t + 4) * (6 * t + 4) -
      (3 * (4 * t ^ 2 + 7 * t + 4) + t * (8 * t + 7)) * (3 * t ^ 2 + 4 * t + 2) =
      -12 * (t + 1) ^ 2 * (t ^ 2 + 2 * t + 2) := by
  ring

theorem difference_of_cubes_elimination {K : Type*} [CommRing K] (a b : K) :
    (a ^ 3 - b ^ 3 - (a - b) ^ 3) ^ 3 = 27 * a ^ 3 * b ^ 3 * (a - b) ^ 3 := by
  ring

theorem mixed_value_elimination {K : Type*} [CommRing K] (a b : K) :
    ((a ^ 3 + b ^ 3) * (a ^ 2 + a * b + b ^ 2) ^ 3 -
      (a ^ 3 - b ^ 3) ^ 2 * (a + b) ^ 3) ^ 3 =
      27 * a ^ 6 * b ^ 6 * (a ^ 2 + a * b + b ^ 2) ^ 6 * (a + b) ^ 3 := by
  ring

theorem identity_cubic_discriminant {K : Type*} [CommRing K] (t : K) :
    disc (t ^ 3 + 2) (3 * t) (t ^ 3 - 1) =
      -27 * (t ^ 3 - 1) ^ 3 * (t ^ 3 + 3) := by
  unfold disc
  ring

theorem crossing_rational_factor {K : Type*} [CommRing K] (s : K) :
    (s ^ 2 - s + 1) ^ 3 - 3 * (s ^ 3 - 3 * s + 1) ^ 2 =
      -(s - 2) * (s + 1) * (2 * s - 1) * (s ^ 3 + 3 * s ^ 2 - 6 * s + 1) := by
  ring

theorem crossing_quartic_square {K : Type*} [CommRing K] (q : K) :
    4 * q * (q + 2) ^ 3 - (q - 1) ^ 3 * (q + 3) = 3 * (q ^ 2 + 4 * q + 1) ^ 2 := by
  ring

/-- The projective packets of the crossing sector cannot share the designated
mark. The two equations are equality of the abscissae and of the discriminants
after restoring the two packet scales. The mixed conic uses slot `c`, and the
identity cubic uses slot `a`. -/
theorem crossing_scaled_packets_excluded {r t α β : ℚ}
    (hr : 0 < r) (hrs : r < 1) (ht : t ^ 3 ≠ 1) (hα : α ≠ 0) (hβ : β ≠ 0)
    (hx : α ^ 2 * (4 * r * (1 - r)) = β ^ 2 * (4 * (3 * t) * (t ^ 3 - 1)))
    (hD : α ^ 6 * disc r (1 - r) (1 - r * (1 - r)) =
      β ^ 6 * disc (t ^ 3 + 2) (3 * t) (t ^ 3 - 1)) : False := by
  let p := r * (1 - r)
  let XA := 4 * r * (1 - r)
  let XB := 4 * (3 * t) * (t ^ 3 - 1)
  let DA := disc r (1 - r) (1 - p)
  let DB := disc (t ^ 3 + 2) (3 * t) (t ^ 3 - 1)
  change α ^ 2 * XA = β ^ 2 * XB at hx
  change α ^ 6 * DA = β ^ 6 * DB at hD
  have hxc : α ^ 6 * XA ^ 3 = β ^ 6 * XB ^ 3 := by
    linear_combination congrArg (fun z : ℚ => z ^ 3) hx
  have hc : α ^ 6 * β ^ 6 * (XA ^ 3 * DB - XB ^ 3 * DA) = 0 := by
    linear_combination (β ^ 6 * DB) * hxc - (β ^ 6 * XB ^ 3) * hD
  have hcross := (mul_eq_zero.mp hc).resolve_left (mul_ne_zero (pow_ne_zero _ hα) (pow_ne_zero _ hβ))
  have hfactor : 1728 * p ^ 3 * (t ^ 3 - 1) ^ 3 *
      (crossingCubic ((2 - p) * t) t - 3) = 0 := by
    dsimp only [p, XA, XB, DA, DB] at hcross ⊢
    unfold disc at hcross
    unfold crossingCubic
    linear_combination hcross
  have hp : p ≠ 0 := (mul_pos hr (sub_pos.mpr hrs)).ne'
  have hn : 1728 * p ^ 3 * (t ^ 3 - 1) ^ 3 ≠ 0 :=
    mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero _ hp))
      (pow_ne_zero _ (sub_ne_zero.mpr ht))
  have hF := sub_eq_zero.mp ((mul_eq_zero.mp hfactor).resolve_left hn)
  rcases (crossing_affine_shape_eq hF).1 with hz | ho
  · exact hr.ne' hz
  · exact hrs.ne ho

end EffectiveHeights.ProgrammeA
