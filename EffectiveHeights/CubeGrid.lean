import EffectiveHeights.Grid

/-! The additive cube grid and packet coordinates are from the same owner's earlier
attack on semi-magic squares of cubes. -/

namespace EffectiveHeights

variable {R : Type*} [CommRing R]

/-- The discriminant of the difference `∏ (T - qⱼ) - ∏ (T - pᵢ)` of the two monic cubics. -/
def gridDiscriminant (p q : Fin 3 → R) : R :=
  let e₁ := (p 0 + p 1 + p 2) - (q 0 + q 1 + q 2)
  let e₂ := (p 0 * p 1 + p 0 * p 2 + p 1 * p 2) - (q 0 * q 1 + q 0 * q 2 + q 1 * q 2)
  let e₃ := p 0 * p 1 * p 2 - q 0 * q 1 * q 2
  e₂ ^ 2 - 4 * e₁ * e₃

/-- The coefficient opposite the `i`th cell of the transversal. -/
def lineCoeff (r : Cell → R) (σ : Equiv.Perm (Fin 3)) (i : Fin 3) : R :=
  r (i + 1, σ (i + 2)) * r (i + 2, σ (i + 1))

/-- The cell abscissa is four times the product of the other four roots in its row and column. -/
def cellX (r : Cell → R) (i j : Fin 3) : R :=
  4 * (r (i + 1, j) * r (i + 2, j)) * (r (i, j + 1) * r (i, j + 2))

private theorem perm_orders : ∀ σ : Equiv.Perm (Fin 3),
    (σ 0 = 0 ∧ σ 1 = 1 ∧ σ 2 = 2) ∨ (σ 0 = 0 ∧ σ 1 = 2 ∧ σ 2 = 1) ∨
    (σ 0 = 1 ∧ σ 1 = 0 ∧ σ 2 = 2) ∨ (σ 0 = 1 ∧ σ 1 = 2 ∧ σ 2 = 0) ∨
    (σ 0 = 2 ∧ σ 1 = 0 ∧ σ 2 = 1) ∨ (σ 0 = 2 ∧ σ 1 = 1 ∧ σ 2 = 0) := by
  decide

private theorem gridDiscriminant_perm (p q : Fin 3 → R) (σ : Equiv.Perm (Fin 3)) :
    gridDiscriminant p (q ∘ σ) = gridDiscriminant p q := by
  rcases perm_orders σ with h | h | h | h | h | h <;> obtain ⟨h0, h1, h2⟩ := h <;>
    simp only [gridDiscriminant, Function.comp_apply, h0, h1, h2] <;> ring

theorem line_packet_discriminant (p q : Fin 3 → R) (r : Cell → R)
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

theorem line_mark_x (r : Cell → R) (σ : Equiv.Perm (Fin 3)) (i : Fin 3) :
    markX (lineCoeff r σ (i + 1)) (lineCoeff r σ (i + 2)) = cellX r i (σ i) := by
  have h11 : ∀ x : Fin 3, x + 1 + 1 = x + 2 := by decide
  have h12 : ∀ x : Fin 3, x + 1 + 2 = x := by decide
  have h21 : ∀ x : Fin 3, x + 2 + 1 = x := by decide
  have h22 : ∀ x : Fin 3, x + 2 + 2 = x + 1 := by decide
  simp only [markX, lineCoeff, cellX, h11, h12, h21, h22]
  rcases perm_other_columns σ i with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> rw [h1, h2] <;> ring

variable {K Γ₀ : Type*} [Field K] [LinearOrderedCommGroupWithZero Γ₀]

/-- All six transversals have a repeated minimum in the common cell depths. -/
theorem cube_grid_repeated_minima (v : Valuation K Γ₀) (p q : Fin 3 → K) (r : Cell → K)
    (hgrid : ∀ i j, r (i, j) ^ 3 = p i - q j) (hB : 16 * gridDiscriminant p q ≠ 0) :
    let d (c : Cell) := localDepth v (16 * gridDiscriminant p q) (cellX r c.1 c.2)
    ∀ σ : Equiv.Perm (Fin 3), RepeatedMinimum (d (0, σ 0)) (d (1, σ 1)) (d (2, σ 2)) := by
  dsimp only
  intro σ
  have hD := line_packet_discriminant p q r hgrid σ
  have hx0 : markX (lineCoeff r σ 1) (lineCoeff r σ 2) = cellX r 0 (σ 0) := line_mark_x r σ 0
  have hx1 : markX (lineCoeff r σ 2) (lineCoeff r σ 0) = cellX r 1 (σ 1) := line_mark_x r σ 1
  have hx2 : markX (lineCoeff r σ 0) (lineCoeff r σ 1) = cellX r 2 (σ 2) := line_mark_x r σ 2
  have h := packet_depth_repeated_minimum v (lineCoeff r σ 0) (lineCoeff r σ 1) (lineCoeff r σ 2)
  rw [hD, hx0, hx1, hx2] at h
  exact h hB

/-- The additive cube grid has a classified depth support above every attained
threshold, including the global minimum. -/
theorem cube_grid_depth_support (v : Valuation K Γ₀) (p q : Fin 3 → K) (r : Cell → K)
    (hgrid : ∀ i j, r (i, j) ^ 3 = p i - q j)
    (hB : 16 * gridDiscriminant p q ≠ 0) (m : Γ₀)
    (hattained : ∃ c : Cell, localDepth v (16 * gridDiscriminant p q) (cellX r c.1 c.2) = m) :
    GridSupportShape (Finset.univ.filter fun c : Cell =>
      m < localDepth v (16 * gridDiscriminant p q) (cellX r c.1 c.2)) :=
  grid_depth_support _ m hattained (cube_grid_repeated_minima v p q r hgrid hB)

end EffectiveHeights
