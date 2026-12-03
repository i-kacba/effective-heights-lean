module

public import Mathlib.Algebra.Ring.Defs
import Mathlib.Tactic.Ring

/-! The packet identities are from the same owner's earlier attack on semi-magic squares of cubes. -/

@[expose] public section

namespace EffectiveHeights

variable {R : Type*} [CommRing R]

def packetDiscriminant (a b c : R) : R :=
  (a ^ 3 - b ^ 3 - c ^ 3) ^ 2 - 4 * b ^ 3 * c ^ 3

def markX (b c : R) : R := 4 * b * c

def markY (a b c : R) : R := 4 * (a ^ 3 - b ^ 3 - c ^ 3)

theorem mark_on_curve (a b c : R) :
    markY a b c ^ 2 = markX b c ^ 3 + 16 * packetDiscriminant a b c := by
  unfold markY markX packetDiscriminant
  ring

theorem cyclic_marks_on_curve (a b c : R) :
    markY b c a ^ 2 = markX c a ^ 3 + 16 * packetDiscriminant a b c ∧
    markY c a b ^ 2 = markX a b ^ 3 + 16 * packetDiscriminant a b c := by
  constructor <;> unfold markY markX packetDiscriminant <;> ring

theorem mark_pair_relation (a b c : R) :
    markY a b c * markY b c a + markY a b c * markY c a b +
      markY b c a * markY c a b = -16 * packetDiscriminant a b c := by
  unfold markY packetDiscriminant
  ring

/-- The discriminant of the binary cubic with coefficients in descending order of `U`. -/
def cubicDiscriminant (A B C E : R) : R :=
  B ^ 2 * C ^ 2 - 4 * A * C ^ 3 - 4 * B ^ 3 * E - 27 * A ^ 2 * E ^ 2 +
    18 * A * B * C * E

theorem restricted_fermat_cubic (a b c u v : R) :
    (c * u) ^ 3 + (c * v) ^ 3 + (-a * u - b * v) ^ 3 =
      (c ^ 3 - a ^ 3) * u ^ 3 + (-3 * a ^ 2 * b) * u ^ 2 * v +
        (-3 * a * b ^ 2) * u * v ^ 2 + (c ^ 3 - b ^ 3) * v ^ 3 := by
  ring

/-- The chart `x = cU`, `y = cV`, `z = -aU - bV` parametrizes the line over a
field when `c ≠ 0`. Its restricted Fermat cubic has discriminant `-27 c⁶ D`. -/
theorem restricted_fermat_discriminant (a b c : R) :
    cubicDiscriminant (c ^ 3 - a ^ 3) (-3 * a ^ 2 * b) (-3 * a * b ^ 2)
      (c ^ 3 - b ^ 3) = -27 * c ^ 6 * packetDiscriminant a b c := by
  unfold cubicDiscriminant packetDiscriminant
  ring

end EffectiveHeights
