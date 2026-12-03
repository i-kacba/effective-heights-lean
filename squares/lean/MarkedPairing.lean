module

public import AssemblyRankTwoMetric
public import GramCriterion
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Group.Finset.Lemmas
import Mathlib.LinearAlgebra.FreeModule.PID
import Mathlib.LinearAlgebra.Dimension.Free
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Ring

@[expose] public noncomputable section

namespace EffectiveHeights.Squares22

structure MarkedPairing (B : Board) where
  pair : MarkedLattice B →+ MarkedLattice B →+ ℝ
  symmetric : ∀ P Q, pair P Q = pair Q P

def MarkedPairing.height {B : Board} (H : MarkedPairing B) (P : MarkedLattice B) : ℝ :=
  H.pair P P

def MarkedPairing.gram {B : Board} (H : MarkedPairing B) (L : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  fun i j => H.pair (B.markInLattice i) (B.markInLattice j) / L

theorem marked_finite (B : Board) : Module.Finite ℤ (MarkedLattice B) := by
  change Module.Finite ℤ (AddSubgroup.closure (Set.range B.mark)).toIntSubmodule
  rw [AddSubgroup.toIntSubmodule_closure]
  exact Module.Finite.span_of_finite ℤ (Set.finite_range B.mark)

theorem MarkedPairing.height_zsmul {B : Board} (H : MarkedPairing B) (n : ℤ)
    (P : MarkedLattice B) : H.height (n • P) = (n:ℝ)^2*H.height P := by
  simp [MarkedPairing.height, map_zsmul, zsmul_eq_mul]
  ring

theorem MarkedPairing.torsionFree_of_floor {B : Board} (H : MarkedPairing B) {μ : ℝ}
    (hμ : 0 < μ) (hlo : ∀ P ≠ 0, μ ≤ H.height P) : Module.IsTorsionFree ℤ (MarkedLattice B) := by
  apply Module.IsTorsionFree.of_smul_eq_zero
  intro n P hnP
  by_contra! h
  have hpos : 0 < (n : ℝ)^2 * H.height P :=
    mul_pos (sq_pos_of_ne_zero (by exact_mod_cast h.1)) (hμ.trans_le (hlo P h.2))
  rw [← H.height_zsmul, hnP] at hpos
  simp [MarkedPairing.height] at hpos

/-- In a finitely generated marked group of rank at most two, the three
marks furnish a nontrivial integral null vector of the scaled Gram form. -/
theorem MarkedPairing.gram_not_positive_of_rank_le_two {B : Board}
    (H : MarkedPairing B) (L : ℝ) (hr : B.axisRank ≤ 2) : ¬ gramPositive (H.gram L) := by
  let _ := marked_finite B
  have hdep : ¬ LinearIndependent ℤ B.markInLattice := by
    intro hind
    have h := hind.fintype_card_le_finrank
    change 3 ≤ B.axisRank at h
    omega
  obtain ⟨r,hrel,⟨j,hj⟩⟩ := Fintype.not_linearIndependent_iff.mp hdep
  let z (i : Fin 3) : ℝ := r i
  have hz : z ≠ 0 := by
    intro he
    have he' : (r j : ℝ) = 0 := congrFun he j
    exact hj (by exact_mod_cast he')
  have henergy : H.height (∑ i, r i • B.markInLattice i) = 0 := by
    rw [hrel]
    simp [MarkedPairing.height]
  have heq : gramValue (H.gram L) z = H.height (∑ i, r i • B.markInLattice i) / L := by
    unfold gramValue MarkedPairing.gram MarkedPairing.height
    simp only [map_sum, map_zsmul, AddMonoidHom.finsetSum_apply, AddMonoidHom.zsmul_apply, zsmul_eq_mul]
    simp only [Finset.mul_sum, Finset.sum_div]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    dsimp [z]
    rw [H.symmetric (B.markInLattice j) (B.markInLattice i)]
    ring
  intro hpos
  have h := hpos z hz
  rw [heq,henergy,zero_div] at h
  exact (lt_irrefl _ h)

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.marked_finite
#print axioms EffectiveHeights.Squares22.MarkedPairing.torsionFree_of_floor
#print axioms EffectiveHeights.Squares22.MarkedPairing.gram_not_positive_of_rank_le_two
