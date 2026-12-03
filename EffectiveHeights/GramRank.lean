import Mathlib.Analysis.Matrix.Spectrum
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace EffectiveHeights

open Matrix

/-- Cauchy–Schwarz on the nonzero eigenvalues of a real symmetric matrix. -/
theorem trace_rank_bound {ι : Type*} [Fintype ι] [DecidableEq ι] (C : Matrix ι ι ℝ)
    (hC : C.IsHermitian) : C.trace ^ 2 ≤ (C.rank : ℝ) * (C * C).trace := by
  classical
  let s := Finset.univ.filter fun i => hC.eigenvalues i ≠ 0
  have hcard : C.rank = s.card := by
    rw [hC.rank_eq_card_non_zero_eigs, Fintype.card_subtype]
  have htrace : C.trace = ∑ i ∈ s, hC.eigenvalues i := by
    rw [hC.trace_eq_sum_eigenvalues]
    simp only [s, Finset.sum_filter, ite_not]
    exact Finset.sum_congr rfl fun i _ => by split <;> simp_all
  have htrace₂ : (C * C).trace = ∑ i ∈ s, hC.eigenvalues i ^ 2 := by
    calc
      _ = (diagonal (fun i => hC.eigenvalues i ^ 2)).trace := by
        conv_lhs => rw [hC.spectral_theorem]
        rw [← map_mul, Unitary.conjStarAlgAut_apply, trace_mul_cycle, Unitary.coe_star_mul_self, one_mul]
        congr 1
        simp [diagonal_mul_diagonal, pow_two]
      _ = _ := by
        simp only [trace_diagonal, s, Finset.sum_filter, ite_not]
        exact Finset.sum_congr rfl fun i _ => by split <;> simp_all
  rw [htrace, htrace₂, hcard]
  simpa using Finset.sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) hC.eigenvalues

private theorem trace_sq_entries {ι : Type*} [Fintype ι] (C : Matrix ι ι ℝ)
    (hC : C.IsHermitian) : (C * C).trace = ∑ p : ι × ι, (C p.1 p.2) ^ 2 := by
  rw [Fintype.sum_prod_type]
  simp only [trace, diag, Matrix.mul_apply]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  have h := hC.apply i j
  rw [show C j i = C i j from h, pow_two]

/-- The two normalized correlation bounds at the rank-four threshold. -/
structure SevenCellGramBounds (C : Matrix (Fin 7) (Fin 7) ℝ) (axis : Finset (Fin 7 × Fin 7))
    (K X Kfg : ℝ) : Prop where
  sameAxis : ∀ p ∈ axis, |C p.1 p.2| ≤ (K + X + 0.367 - (Kfg - 0.354) / 2) / (K - 0.522)
  other : ∀ p : Fin 7 × Fin 7, p.1 ≠ p.2 → p ∉ axis →
    |C p.1 p.2| ≤ (X + 2.255) / (K - 0.522)

/-- The rank-four test for a seven-cell correlation matrix with ten axial pairs
and eleven other pairs, counted here as ordered pairs. -/
theorem seven_cell_rank_four (C : Matrix (Fin 7) (Fin 7) ℝ) (hC : C.PosSemidef)
    (hdiag : ∀ i, C i i = 1) (axis : Finset (Fin 7 × Fin 7)) (hcard : axis.card = 20)
    (hoff : ∀ p ∈ axis, p.1 ≠ p.2) {K X Kfg : ℝ}
    (hK : 14 ≤ K) (hX : X ≤ K / 20) (hfg : 19 * K / 20 ≤ Kfg)
    (hGram : SevenCellGramBounds C axis K X Kfg) : 4 ≤ C.rank := by
  let off := (Finset.univ : Finset (Fin 7 × Fin 7)).filter fun p => p.1 ≠ p.2
  let d := (Finset.univ : Finset (Fin 7 × Fin 7)) \ off
  let w (p : Fin 7 × Fin 7) := (C p.1 p.2) ^ 2
  have hsubset : axis ⊆ off := fun p hp => Finset.mem_filter.mpr ⟨Finset.mem_univ _, hoff p hp⟩
  have hden : 0 < K - 0.522 := by linarith
  have hA (p) (hp : p ∈ axis) : w p ≤ (0.638 : ℝ) ^ 2 := by
    have h := (hGram.sameAxis p hp).trans (show _ ≤ (0.638 : ℝ) from (div_le_iff₀ hden).2 (by linarith))
    simpa [w, sq_abs] using pow_le_pow_left₀ (abs_nonneg _) h 2
  have hB (p) (hp : p ∈ off \ axis) : w p ≤ (0.22 : ℝ) ^ 2 := by
    obtain ⟨ho, hn⟩ := Finset.mem_sdiff.mp hp
    have h := (hGram.other p (Finset.mem_filter.mp ho).2 hn).trans
      (show _ ≤ (0.22 : ℝ) from (div_le_iff₀ hden).2 (by linarith))
    simpa [w, sq_abs] using pow_le_pow_left₀ (abs_nonneg _) h 2
  have hdcard : d.card = 7 := by decide
  have hoffcard : off.card = 42 := by decide
  have hrestcard : (off \ axis).card = 22 := by rw [Finset.card_sdiff_of_subset hsubset, hoffcard, hcard]
  have hdsum : ∑ p ∈ d, w p = 7 := by
    have heq : ∀ p ∈ d, w p = 1 := by
      intro p hp
      have h : p.1 = p.2 := by simpa [d, off] using hp
      simp [w, h, hdiag]
    simp [Finset.sum_congr rfl heq, hdcard]
  have hAsum : ∑ p ∈ axis, w p ≤ 20 * (0.638 : ℝ) ^ 2 := by
    calc
      _ ≤ ∑ _p ∈ axis, (0.638 : ℝ) ^ 2 := Finset.sum_le_sum hA
      _ = _ := by simp [hcard]
  have hBsum : ∑ p ∈ off \ axis, w p ≤ 22 * (0.22 : ℝ) ^ 2 := by
    calc
      _ ≤ ∑ _p ∈ off \ axis, (0.22 : ℝ) ^ 2 := Finset.sum_le_sum hB
      _ = _ := by simp [hrestcard]
  have htotal : (∑ p ∈ d, w p) + ((∑ p ∈ off \ axis, w p) + ∑ p ∈ axis, w p) = (∑ p, w p) := by
    rw [Finset.sum_sdiff hsubset, Finset.sum_sdiff (Finset.subset_univ off)]
  have htrace : C.trace = 7 := by simp [trace, diag, hdiag]
  have hlim : (C * C).trace ≤ 7 + 20 * (0.638 : ℝ) ^ 2 + 22 * (0.22 : ℝ) ^ 2 := by
    rw [trace_sq_entries C hC.1, ← htotal]
    linarith only [hdsum, hAsum, hBsum]
  have hnonneg : 0 ≤ (C * C).trace := by
    rw [trace_sq_entries C hC.1]
    exact Finset.sum_nonneg fun _ _ => sq_nonneg _
  by_contra! h
  have hr : (C.rank : ℝ) ≤ 3 := by exact_mod_cast (show C.rank ≤ 3 by omega)
  have ht := (trace_rank_bound C hC.1).trans (mul_le_mul_of_nonneg_right hr hnonneg)
  rw [htrace] at ht
  linarith only [hlim, ht]

end EffectiveHeights
