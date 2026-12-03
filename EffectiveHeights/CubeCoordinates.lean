module

public import EffectiveHeights.Packet
public import Mathlib.Data.Fintype.Perm
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! The additive cube grid and packet coordinates are from the same owner's earlier
attack on semi-magic squares of cubes. -/

@[expose] public section

namespace EffectiveHeights

variable {R : Type*} [CommRing R]

/-- The discriminant of the difference `∏ (T - qⱼ) - ∏ (T - pᵢ)` of the two monic cubics. -/
def gridDiscriminant (p q : Fin 3 → R) : R :=
  let e₁ := (p 0 + p 1 + p 2) - (q 0 + q 1 + q 2)
  let e₂ := (p 0 * p 1 + p 0 * p 2 + p 1 * p 2) - (q 0 * q 1 + q 0 * q 2 + q 1 * q 2)
  let e₃ := p 0 * p 1 * p 2 - q 0 * q 1 * q 2
  e₂ ^ 2 - 4 * e₁ * e₃

/-- The coefficient opposite the `i`th cell of the transversal. -/
def lineCoeff (r : (Fin 3 × Fin 3) → R) (σ : Equiv.Perm (Fin 3)) (i : Fin 3) : R :=
  r (i + 1, σ (i + 2)) * r (i + 2, σ (i + 1))

/-- The cell abscissa is four times the product of the other four roots in its row and column. -/
def cellX (r : (Fin 3 × Fin 3) → R) (i j : Fin 3) : R :=
  4 * (r (i + 1, j) * r (i + 2, j)) * (r (i, j + 1) * r (i, j + 2))

/-- The raw cell ordinate in additive coordinates. -/
def cellY (p q : Fin 3 → R) (i j : Fin 3) : R :=
  4 * ((p (i + 1) - p i) * (p (i + 2) - p i) +
    (q j - q (j + 1)) * (q j - q (j + 2)) - (p i - q j) ^ 2)

private theorem perm_orders : ∀ σ : Equiv.Perm (Fin 3),
    (σ 0 = 0 ∧ σ 1 = 1 ∧ σ 2 = 2) ∨ (σ 0 = 0 ∧ σ 1 = 2 ∧ σ 2 = 1) ∨
    (σ 0 = 1 ∧ σ 1 = 0 ∧ σ 2 = 2) ∨ (σ 0 = 1 ∧ σ 1 = 2 ∧ σ 2 = 0) ∨
    (σ 0 = 2 ∧ σ 1 = 0 ∧ σ 2 = 1) ∨ (σ 0 = 2 ∧ σ 1 = 1 ∧ σ 2 = 0) := by
  decide

private theorem gridDiscriminant_perm (p q : Fin 3 → R) (σ : Equiv.Perm (Fin 3)) :
    gridDiscriminant p (q ∘ σ) = gridDiscriminant p q := by
  rcases perm_orders σ with h | h | h | h | h | h <;> obtain ⟨h0, h1, h2⟩ := h <;>
    simp only [gridDiscriminant, Function.comp_apply, h0, h1, h2] <;> ring

theorem line_packet_discriminant (p q : Fin 3 → R) (r : (Fin 3 × Fin 3) → R)
    (hgrid : ∀ i j, r (i, j) ^ 3 = p i - q j) (σ : Equiv.Perm (Fin 3)) :
    packetDiscriminant (lineCoeff r σ 0) (lineCoeff r σ 1) (lineCoeff r σ 2) =
      gridDiscriminant p q := by
  rw [← gridDiscriminant_perm p q σ]
  have h0 : lineCoeff r σ 0 ^ 3 = (p 1 - q (σ 2)) * (p 2 - q (σ 1)) := by
    simp only [lineCoeff, mul_pow, hgrid]
    rfl
  have h1 : lineCoeff r σ 1 ^ 3 = (p 2 - q (σ 0)) * (p 0 - q (σ 2)) := by
    simp only [lineCoeff, mul_pow, hgrid]
    rfl
  have h2 : lineCoeff r σ 2 ^ 3 = (p 0 - q (σ 1)) * (p 1 - q (σ 0)) := by
    simp only [lineCoeff, mul_pow, hgrid]
    rfl
  simp only [packetDiscriminant, h0, h1, h2, gridDiscriminant, Function.comp_apply]
  ring

private theorem perm_other_columns : ∀ (σ : Equiv.Perm (Fin 3)) (i : Fin 3),
    (σ (i + 1) = σ i + 1 ∧ σ (i + 2) = σ i + 2) ∨
    (σ (i + 1) = σ i + 2 ∧ σ (i + 2) = σ i + 1) := by
  decide

theorem line_mark_x (r : (Fin 3 × Fin 3) → R) (σ : Equiv.Perm (Fin 3)) (i : Fin 3) :
    markX (lineCoeff r σ (i + 1)) (lineCoeff r σ (i + 2)) = cellX r i (σ i) := by
  have h11 : ∀ x : Fin 3, x + 1 + 1 = x + 2 := by decide
  have h12 : ∀ x : Fin 3, x + 1 + 2 = x := by decide
  have h21 : ∀ x : Fin 3, x + 2 + 1 = x := by decide
  have h22 : ∀ x : Fin 3, x + 2 + 2 = x + 1 := by decide
  simp only [markX, lineCoeff, cellX, h11, h12, h21, h22]
  rcases perm_other_columns σ i with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> rw [h1, h2] <;> ring

/-- The packet ordinate agrees with the raw cell ordinate on either transversal
through the cell. -/
theorem line_mark_y (p q : Fin 3 → R) (r : (Fin 3 × Fin 3) → R)
    (hgrid : ∀ i j, r (i, j) ^ 3 = p i - q j) (σ : Equiv.Perm (Fin 3)) (i : Fin 3) :
    markY (lineCoeff r σ i) (lineCoeff r σ (i + 1)) (lineCoeff r σ (i + 2)) =
      cellY p q i (σ i) := by
  have h11 : ∀ x : Fin 3, x + 1 + 1 = x + 2 := by decide
  have h12 : ∀ x : Fin 3, x + 1 + 2 = x := by decide
  have h21 : ∀ x : Fin 3, x + 2 + 1 = x := by decide
  have h22 : ∀ x : Fin 3, x + 2 + 2 = x + 1 := by decide
  simp only [markY, lineCoeff, mul_pow, hgrid, h11, h12, h21, h22, cellY]
  rcases perm_other_columns σ i with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> rw [h1, h2] <;> ring

/-- The raw coordinates lie on the common Mordell model. -/
theorem cell_on_mordell (p q : Fin 3 → R) (r : (Fin 3 × Fin 3) → R)
    (hgrid : ∀ i j, r (i, j) ^ 3 = p i - q j) (i j : Fin 3) :
    cellY p q i j ^ 2 = cellX r i j ^ 3 + 16 * gridDiscriminant p q := by
  let σ : Equiv.Perm (Fin 3) := Equiv.swap i j
  have hσ : σ i = j := by simp [σ]
  rw [← hσ, ← line_mark_x r σ i, ← line_mark_y p q r hgrid σ i,
    ← line_packet_discriminant p q r hgrid σ]
  fin_cases i
  · exact mark_on_curve (lineCoeff r σ 0) (lineCoeff r σ 1) (lineCoeff r σ 2)
  · exact (cyclic_marks_on_curve (lineCoeff r σ 0) (lineCoeff r σ 1) (lineCoeff r σ 2)).1
  · exact (cyclic_marks_on_curve (lineCoeff r σ 0) (lineCoeff r σ 1) (lineCoeff r σ 2)).2

end EffectiveHeights
