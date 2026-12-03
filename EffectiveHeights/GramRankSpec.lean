import EffectiveHeights.GramRank
import EffectiveHeights.GramSpec

namespace EffectiveHeights.GramSpec

private theorem off_axis_pair_transversal :
    ∀ i j : Cell, ¬ sameAxis i j → ∃ (σ : Transversal) (k : Fin 3),
      Sym2.mk (mark σ (k + 1)) (mark σ (k + 2)) = Sym2.mk i j := by
  unfold sameAxis
  decide

/-- Transfer the shared Gram hypotheses to the seven-cell rank test. The supplied
words identify the nonidentity sums and differences for the selected axial pairs. -/
theorem GramHypotheses.seven_cell_rank_four {n : ℕ} {d : GramData n} (h : GramHypotheses d)
    (cells : Fin 7 ↪ Cell) (C : Matrix (Fin 7) (Fin 7) ℝ) (hC : C.PosSemidef)
    (hdiag : ∀ i, C i i = 1) (axis : Finset (Fin 7 × Fin 7)) (hcard : axis.card = 20)
    (haxis : ∀ p : Fin 7 × Fin 7, p ∈ axis ↔ p.1 ≠ p.2 ∧ sameAxis (cells p.1) (cells p.2))
    (hCoff : ∀ i j, i ≠ j → C i j = d.pairing (Sym2.mk (cells i) (cells j)) /
      Real.sqrt (d.height (cells i) * d.height (cells j)))
    (hwords : ∀ p ∈ axis, ∃ (u v : Cell → ℤ), d.nonidentity u ∧ d.nonidentity v ∧
      d.combinationHeight u = d.height (cells p.1) + d.height (cells p.2) +
        2 * d.pairing (Sym2.mk (cells p.1) (cells p.2)) ∧
      d.combinationHeight v = d.height (cells p.1) + d.height (cells p.2) -
        2 * d.pairing (Sym2.mk (cells p.1) (cells p.2)))
    (X : ℝ) (hK : 14 ≤ d.commonDepth) (hX : X ≤ d.commonDepth / 20)
    (hexcess : ∀ i, d.excess i ≤ X) (hfg : 19 * d.commonDepth / 20 ≤ d.formalDepth) :
    3 < C.rank := by
  have hL : 0 < d.commonDepth - 0.522 := by linarith
  have lower (i : Cell) : d.commonDepth - 0.522 ≤ d.height i := by
    linarith [h.height_lower i]
  have upper (i : Cell) : d.height i ≤ d.commonDepth + X + 0.367 := by
    linarith [(h.diagonal i).2, hexcess i]
  have floor (a) (ha : d.nonidentity a) : d.formalDepth - 0.354 ≤ d.combinationHeight a := by
    have hf := h.formalFloor a ha
    by_cases hd : 0 < d.discriminant
    · simpa [hd] using hf
    · rw [ite_eq_right hd] at hf
      linarith [Real.log_le_sub_one_of_pos (show (0 : ℝ) < 2 by norm_num)]
  have normalize (i j) (hij : i ≠ j) (cap : ℝ)
      (hp : |d.pairing (Sym2.mk (cells i) (cells j))| ≤ cap) :
      |C i j| ≤ cap / (d.commonDepth - 0.522) := by
    have hs : d.commonDepth - 0.522 ≤ Real.sqrt (d.height (cells i) * d.height (cells j)) := by
      apply Real.le_sqrt_of_sq_le
      rw [pow_two]
      exact mul_le_mul (lower _) (lower _) hL.le (hL.le.trans (lower _))
    rw [hCoff i j hij, abs_div, abs_of_nonneg (Real.sqrt_nonneg _)]
    exact (div_le_div_of_nonneg_left (abs_nonneg _) hL hs).trans (div_le_div_of_nonneg_right hp hL.le)
  have bounds : SevenCellGramBounds C axis d.commonDepth X d.formalDepth := by
    constructor
    · intro p hp
      obtain ⟨u, v, hu, hv, heq₁, heq₂⟩ := hwords p hp
      have h₁ := floor u hu
      have h₂ := floor v hv
      rw [heq₁] at h₁
      rw [heq₂] at h₂
      apply normalize _ _ ((haxis p).mp hp).1
      exact abs_le.mpr ⟨by linarith [upper (cells p.1), upper (cells p.2)],
        by linarith [upper (cells p.1), upper (cells p.2)]⟩
    · intro p hne hn
      have hoff : ¬ sameAxis (cells p.1) (cells p.2) := fun hax => hn ((haxis p).mpr ⟨hne, hax⟩)
      obtain ⟨σ, k, hk⟩ := off_axis_pair_transversal _ _ hoff
      apply normalize _ _ hne
      rw [← hk]
      have hpair := h.transversal_pairing_abs σ k
      unfold GramData.transversalPairing at hpair
      linarith [hexcess (mark σ k)]
  exact EffectiveHeights.seven_cell_rank_four C hC hdiag axis hcard
    (fun p hp => ((haxis p).mp hp).1) hK hX hfg bounds

end EffectiveHeights.GramSpec
