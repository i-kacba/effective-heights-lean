import Mathlib.Tactic.Ring
import Mathlib.Data.Fin.Basic

namespace ProgrammeA

theorem cross_products {K : Type*} [CommRing K] (s L M N : K) :
    (s - 1 - M * L) * (s - L - N) - (s - 1 - L) * (s - M * L - N) =
      (1 - M) * (1 - N) * L := by
  ring

theorem cross_parameter {K : Type*} [CommRing K] (j L M N A : K) :
    j * (j + 1 - N + (M - 1) * L) - A * L =
      j * (j + 1 - N) - (A - (M - 1) * j) * L := by
  ring

theorem cross_centre {K : Type*} [CommRing K] (j L M N : K) :
    1 + N + (1 + M) * L - (j + 1 + M * L) = L + N - j := by
  ring

theorem cross_centre_polynomial {K : Type*} [CommRing K] (L M N A : K) :
    (L + N) * (1 + M * L) - A * L = M * L ^ 2 + (1 + M * N - A) * L + N := by
  ring

theorem sum_secant {K : Type*} [CommRing K] (a b c : K) :
    b * (a ^ 2 + a * b + b ^ 2) - c * (a ^ 2 + a * c + c ^ 2) =
      (b - c) * (a ^ 2 + b ^ 2 + c ^ 2 + a * b + a * c + b * c) := by
  ring

theorem mixed_secant {K : Type*} [CommRing K] (a b c : K) :
    (c - a) * (a ^ 2 + a * b + b ^ 2) - c * b ^ 2 =
      a * (c * (a + b) - (a ^ 2 + a * b + b ^ 2)) := by
  ring

theorem mixed_secant_ordinate {K : Type*} [CommRing K] (a b : K) :
    (a ^ 2 + a * b + b ^ 2) ^ 3 - (a ^ 3 + b ^ 3) * (a + b) ^ 3 =
      (a * b) ^ 2 * (3 * (a + b) ^ 2 - a * b) := by
  ring

theorem torsion_quartic_discriminant {K : Type*} [CommRing K] (s p : K) :
    ((s ^ 2 - p) ^ 2 - s * (s ^ 3 - 3 * p * s)) ^ 2 - 4 * p ^ 3 * s ^ 2 =
      p ^ 2 * (s ^ 2 - p) ^ 2 := by
  ring

-- Valuation rows for L = 0 away from j = 0, the zeros of z, and the two points at infinity.
theorem cross_characters :
    ∀ a b c d : Fin 3, a = 0 → d = 0 → a + c + d = 0 → a + b + d = 0 →
      a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 := by
  decide

-- Apply the inverse to the three complementary sums in one axis.
theorem phase_inverse : ∀ a b c : Fin 3,
    0 - ((b + c) + (a + c) + (a + b) + (b + c)) = a ∧
    0 - ((b + c) + (a + c) + (a + b) + (a + c)) = b ∧
    0 - ((b + c) + (a + c) + (a + b) + (a + b)) = c := by
  decide

def mixedConicMod23 (a b c : Fin 23) : Fin 23 := c * (a + b) - a * a - a * b - b * b

theorem modular_conics :
    mixedConicMod23 3 2 13 = 0 ∧
    mixedConicMod23 4 11 9 = 0 ∧
    mixedConicMod23 20 12 13 = 0 := by
  decide

theorem modular_minor :
    ((11 * (9 * 4 - 3 * 12) - 11 * (8 * 4 - 3 * 20) + 21 * (8 * 12 - 9 * 20)) : Fin 23)
      = 16 := by
  decide

#print axioms cross_products
#print axioms cross_parameter
#print axioms cross_centre
#print axioms cross_centre_polynomial
#print axioms sum_secant
#print axioms mixed_secant
#print axioms mixed_secant_ordinate
#print axioms torsion_quartic_discriminant
#print axioms cross_characters
#print axioms phase_inverse
#print axioms modular_conics
#print axioms modular_minor

end ProgrammeA
