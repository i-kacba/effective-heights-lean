import Mathlib.Tactic.Ring

namespace ProgrammeA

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

theorem crossing_hessian {K : Type*} [CommRing K] (u t : K) :
    (u ^ 3 - 6 * u ^ 2 * t + 3 * u * t ^ 2 + t ^ 3) ^ 2 +
      3 * (u ^ 3 - 3 * u * t ^ 2 + t ^ 3) ^ 2 =
      4 * (u ^ 2 - u * t + t ^ 2) ^ 3 := by
  ring

theorem crossing_rational_factor {K : Type*} [CommRing K] (s : K) :
    (s ^ 2 - s + 1) ^ 3 - 3 * (s ^ 3 - 3 * s + 1) ^ 2 =
      -(s - 2) * (s + 1) * (2 * s - 1) * (s ^ 3 + 3 * s ^ 2 - 6 * s + 1) := by
  ring

theorem crossing_quartic_square {K : Type*} [CommRing K] (q : K) :
    4 * q * (q + 2) ^ 3 - (q - 1) ^ 3 * (q + 3) = 3 * (q ^ 2 + 4 * q + 1) ^ 2 := by
  ring

#print axioms mixed_discriminant
#print axioms mixed_first_ordinate
#print axioms mixed_monotonicity_numerator
#print axioms difference_of_cubes_elimination
#print axioms mixed_value_elimination
#print axioms identity_cubic_discriminant
#print axioms crossing_hessian
#print axioms crossing_rational_factor
#print axioms crossing_quartic_square

end ProgrammeA
