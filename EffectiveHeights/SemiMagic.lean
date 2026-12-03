import EffectiveHeights.CubeGrid
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

namespace EffectiveHeights

/-- Additive coordinates `Pᵢ - Qⱼ`. -/
def IsAdditiveGrid {R : Type*} [Sub R] (A : Cell → R) : Prop :=
  ∃ P Q : Fin 3 → R, ∀ i j, A (i, j) = P i - Q j

/-- Ordinary rows and columns have the same common sum. -/
def IsSemiMagicGrid {R : Type*} [AddCommMonoid R] (B : Cell → R) : Prop :=
  ∃ S : R, (∀ i, ∑ j : Fin 3, B (i, j) = S) ∧ (∀ j, ∑ i : Fin 3, B (i, j) = S)

def semiMagicToAdditive (B : Cell → ℚ) : Cell → ℚ :=
  fun p => B (2 * (p.1 + p.2), 2 * (p.1 - p.2))

def additiveToSemiMagic (A : Cell → ℚ) : Cell → ℚ :=
  fun p => A (p.1 + p.2, p.1 - p.2)

/-- Both reindexings are inverse, with indices computed modulo three. -/
theorem grid_reindex_inverses :
    Function.LeftInverse semiMagicToAdditive additiveToSemiMagic ∧
      Function.RightInverse semiMagicToAdditive additiveToSemiMagic := by
  have h₁ : ∀ p : Cell,
      (2 * (p.1 + p.2) + 2 * (p.1 - p.2), 2 * (p.1 + p.2) - 2 * (p.1 - p.2)) = p := by decide
  have h₂ : ∀ p : Cell,
      (2 * ((p.1 + p.2) + (p.1 - p.2)), 2 * ((p.1 + p.2) - (p.1 - p.2))) = p := by decide
  constructor <;> intro f <;> funext p
  · exact congrArg f (h₁ p)
  · exact congrArg f (h₂ p)

/-- The rows and columns in semi-magic order become the six transversals. -/
theorem semi_magic_iff_additive (B : Cell → ℚ) :
    IsSemiMagicGrid B ↔ IsAdditiveGrid (semiMagicToAdditive B) := by
  constructor
  · rintro ⟨S, hr, hc⟩
    let A := semiMagicToAdditive B
    refine ⟨(fun i => A (i, 0)), (fun j => A (0, 0) - A (0, j)), ?_⟩
    have r₁ := (hr 1).trans (hr 0).symm
    have r₂ := (hr 2).trans (hr 0).symm
    have c₁ := (hc 1).trans (hc 0).symm
    have c₂ := (hc 2).trans (hc 0).symm
    simp only [Fin.sum_univ_three] at r₁ r₂ c₁ c₂
    intro i j
    fin_cases i <;> fin_cases j
    · change B (0, 0) = B (0, 0) - (B (0, 0) - B (0, 0))
      ring
    · change B (2, 1) = B (0, 0) - (B (0, 0) - B (2, 1))
      ring
    · change B (1, 2) = B (0, 0) - (B (0, 0) - B (1, 2))
      ring
    · change B (2, 2) = B (2, 2) - (B (0, 0) - B (0, 0))
      ring
    · change B (1, 0) = B (2, 2) - (B (0, 0) - B (2, 1))
      linear_combination (r₁ - 2 * r₂ - c₁ - c₂) / 3
    · change B (0, 1) = B (2, 2) - (B (0, 0) - B (1, 2))
      linear_combination (-r₁ - r₂ + c₁ - 2 * c₂) / 3
    · change B (1, 1) = B (1, 1) - (B (0, 0) - B (0, 0))
      ring
    · change B (0, 2) = B (1, 1) - (B (0, 0) - B (2, 1))
      linear_combination (-r₁ - r₂ - 2 * c₁ + c₂) / 3
    · change B (2, 0) = B (1, 1) - (B (0, 0) - B (1, 2))
      linear_combination (-2 * r₁ + r₂ - c₁ - c₂) / 3
  · rintro ⟨P, Q, h⟩
    have hb (i j : Fin 3) : B (i, j) = P (i + j) - Q (i - j) := by
      have h' := h (i + j) (i - j)
      exact (congrFun (grid_reindex_inverses.2 B) (i, j)).symm.trans h'
    have h₁ : ∀ i : Fin 3, Function.Bijective (fun j => i + j) := by
      unfold Function.Bijective Function.Injective Function.Surjective
      decide
    have h₂ : ∀ i : Fin 3, Function.Bijective (fun j => i - j) := by
      unfold Function.Bijective Function.Injective Function.Surjective
      decide
    have h₃ : ∀ j : Fin 3, Function.Bijective (fun i => i + j) := by
      unfold Function.Bijective Function.Injective Function.Surjective
      decide
    have h₄ : ∀ j : Fin 3, Function.Bijective (fun i => i - j) := by
      unfold Function.Bijective Function.Injective Function.Surjective
      decide
    refine ⟨(∑ i : Fin 3, P i) - (∑ j : Fin 3, Q j), ?_, ?_⟩
    · intro i
      simp_rw [hb, Finset.sum_sub_distrib]
      rw [(h₁ i).sum_comp, (h₂ i).sum_comp]
    · intro j
      simp_rw [hb, Finset.sum_sub_distrib]
      rw [(h₃ j).sum_comp, (h₄ j).sum_comp]

/-- All six transversals of the additive grid occur among the rows and columns
of the reindexed square, and each row and column gives a transversal. -/
theorem semi_magic_transversals :
    (∀ i : Fin 3, ∃ σ : Equiv.Perm (Fin 3), ∀ j, σ (i + j) = i - j) ∧
    (∀ j : Fin 3, ∃ σ : Equiv.Perm (Fin 3), ∀ i, σ (i + j) = i - j) ∧
    ∀ σ : Equiv.Perm (Fin 3),
      (∃ i : Fin 3, ∀ j, σ (i + j) = i - j) ∨ (∃ j : Fin 3, ∀ i, σ (i + j) = i - j) := by
  decide

end EffectiveHeights
