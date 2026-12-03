import EffectiveHeights.RankOne.RankOneHeights
import EffectiveHeights.RankOne.LargeReduction
import EffectiveHeights.RankOne.LargeMaskChecks

namespace EffectiveHeights.RankOne

private theorem normalized_height_lt (deep : RankOneDeepInputs) {order : ℕ} {L : Line}
    {P : CyclicPresentation L} (N : SmallShifted.ShiftedNormalization order P)
    (hcap : deep.height L.k P.generator ≤ 385382/1000000) :
    rationalHeight (SmallShifted.parameterValue order N.q) < 729 := by
  have H := deep.naiveComparison L.k L.k_ne_zero P.generator P.generator_nontorsion
  rw [N.param_eq] at H
  exact_mod_cast H.trans_lt (packet_height_exp_cap hcap)

theorem largeShifted_proved (deep : RankOneDeepInputs)
    {L : Line} (P : CyclicPresentation L)
    (hw : P.word ∈ certifiedWords) (hlarge : 7 ≤ wordIndex P.word)
    (hshift : ∃ i, P.offset i ≠ 0) (hfam : OffsetFamily L P) : False := by
  have hcap := presentation_height_cap deep P hw hlarge
  rcases hfam with hz | htwo | hthree
  · obtain ⟨i,hi⟩ := hshift
    exact hi (hz i)
  · obtain ⟨N⟩ := SmallShifted.normalize_two P hshift htwo
    have hbox := order_two_height_box (q := N.q)
      (by simpa [SmallShifted.parameterValue] using normalized_height_lt deep N hcap)
    exact Sieve.large_two_by_sieve Sieve.order_two_masks_proved N hw hlarge
      (Sieve.parameter_mem (Or.inl rfl) N (by exact hbox))
  · obtain ⟨N⟩ := SmallShifted.normalize_three P hshift hthree
    have hbox := order_three_height_box (q := N.q)
      (by simpa [SmallShifted.parameterValue] using normalized_height_lt deep N hcap)
    exact Sieve.large_three_by_sieve Sieve.order_three_masks_proved N hw hlarge
      (Sieve.parameter_mem (Or.inr rfl) N (by exact hbox))

#print axioms largeShifted_proved

end EffectiveHeights.RankOne
