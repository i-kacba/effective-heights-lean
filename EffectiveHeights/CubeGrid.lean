import EffectiveHeights.Grid
import EffectiveHeights.CubeCoordinates

namespace EffectiveHeights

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
