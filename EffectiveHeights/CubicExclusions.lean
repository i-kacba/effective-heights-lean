module

public import EffectiveHeights.CubeCoordinates
public import Mathlib.NumberTheory.FLT.Three
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

public section

namespace EffectiveHeights

/-- A nonzero difference of two nonzero rational cubes is never a rational cube. -/
theorem nonzero_cube_gap_not_cube (a b : ℚ) (ha : a ≠ 0) (hb : b ≠ 0)
    (hg : b ^ 3 - a ^ 3 ≠ 0) : ¬ ∃ d : ℚ, d ^ 3 = b ^ 3 - a ^ 3 := by
  rintro ⟨d, hd⟩
  have hd0 : d ≠ 0 := by rintro rfl; exact hg (by simpa using hd.symm)
  exact (fermatLastTheoremFor_iff_rat.mp fermatLastTheoremThree a d b ha hd0 hb) (by linarith)

/-- A column spacing in a nonzero additive cube grid is either zero or is
a noncube. The same assertion for row spacings follows by transposition. -/
theorem additive_cube_column_gap_not_cube (r : (Fin 3 × Fin 3) → ℚ) (hroot : ∀ p, r p ≠ 0)
    (P Q : Fin 3 → ℚ) (hadd : ∀ i j, r (i, j) ^ 3 = P i - Q j) (j k : Fin 3)
    (hgap : Q j ≠ Q k) : ¬ ∃ d : ℚ, d ^ 3 = Q j - Q k := by
  have heq : r (0, k) ^ 3 - r (0, j) ^ 3 = Q j - Q k := by rw [hadd, hadd]; ring
  rw [← heq]
  exact nonzero_cube_gap_not_cube _ _ (hroot _) (hroot _) (heq.symm ▸ sub_ne_zero.mpr hgap)

private theorem cube_of_square_cube {x y : ℚ} (hy : y ≠ 0) (h : x ^ 2 = y ^ 3) :
    (x / y) ^ 3 = x := by
  rw [div_pow, div_eq_iff (pow_ne_zero _ hy), ← h]
  ring

/-- No packet with three nonzero rational coefficients has zero discriminant. -/
theorem rational_packet_discriminant_ne_zero (a b c : ℚ) (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    packetDiscriminant a b c ≠ 0 := by
  intro h
  have h₁ := sub_eq_zero.mp h
  have h₂ : (a ^ 3 - b ^ 3 + c ^ 3) ^ 2 = 4 * a ^ 3 * c ^ 3 := by linear_combination h₁
  let u := (a ^ 3 - b ^ 3 - c ^ 3) / (2 * c ^ 3)
  have hu : u ^ 2 = (b / c) ^ 3 := by
    unfold u
    field_simp [hc]
    linear_combination h₁
  have hv : (u + 1) ^ 2 = (a / c) ^ 3 := by
    unfold u
    field_simp [hc]
    linear_combination h₂
  have hu0 : u ≠ 0 := by
    intro e
    rw [e, zero_pow (by decide)] at hu
    exact (pow_ne_zero _ (div_ne_zero hb hc)) hu.symm
  have hv0 : u + 1 ≠ 0 := by
    intro e
    rw [e, zero_pow (by decide)] at hv
    exact (pow_ne_zero _ (div_ne_zero ha hc)) hv.symm
  exact (fermatLastTheoremFor_iff_rat.mp fermatLastTheoremThree (u / (b / c)) 1 ((u + 1) / (a / c))
    (div_ne_zero hu0 (div_ne_zero hb hc)) one_ne_zero (div_ne_zero hv0 (div_ne_zero ha hc)))
    (by rw [cube_of_square_cube (div_ne_zero hb hc) hu, cube_of_square_cube (div_ne_zero ha hc) hv, one_pow])

/-- The common discriminant of a nonzero rational additive cube grid is nonzero. -/
theorem rational_cube_grid_discriminant_ne_zero (r : (Fin 3 × Fin 3) → ℚ) (hr : ∀ p, r p ≠ 0)
    (P Q : Fin 3 → ℚ) (hadd : ∀ i j, r (i, j) ^ 3 = P i - Q j) : gridDiscriminant P Q ≠ 0 := by
  let σ : Equiv.Perm (Fin 3) := Equiv.refl _
  rw [← line_packet_discriminant P Q r hadd σ]
  have h (i : Fin 3) : lineCoeff r σ i ≠ 0 := mul_ne_zero (hr _) (hr _)
  exact rational_packet_discriminant_ne_zero _ _ _ (h 0) (h 1) (h 2)

end EffectiveHeights
