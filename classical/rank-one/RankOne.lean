import RankOneHeights
import RankOneOrbit
import PurePacket
import SmallVerifiedRanges
import LargeReduction
import LargeMaskChecks

namespace EffectiveHeights.RankOne

/-- The outstanding torsion and residue inputs. -/
structure RankOneElementaryUnproved where
  unprovedMordellTorsionFamily : ∀ (L : Line) (P : CyclicPresentation L), OffsetFamily L P
  unprovedShiftedOrdinateSpecialization : Sieve.UnprovedShiftedOrdinateSpecialization
  unprovedLargeMaskChecks : Sieve.UnprovedRemainingMaskChecks

private theorem normalized_height_lt (deep : RankOneDeepInputs) {order : ℕ} {L : Line}
    {P : CyclicPresentation L} (N : SmallShifted.ShiftedNormalization order P)
    (hcap : deep.height L.k P.generator ≤ 385382/1000000) :
    rationalHeight (SmallShifted.parameterValue order N.q) < 729 := by
  have H := deep.naiveComparison L.k L.k_ne_zero P.generator P.generator_nontorsion
  rw [N.param_eq] at H
  exact_mod_cast H.trans_lt (packet_height_exp_cap hcap)

theorem rankOne_scalene (deep : RankOneDeepInputs) (elimination : RankOneElementaryUnproved)
    (L : Line) (P : CyclicPresentation L) : Exceptional L := by
  rcases presentation_in_certificate deep P with ⟨hab,hac⟩ | hw
  · rcases elimination.unprovedMordellTorsionFamily L P with hz | ⟨e,he,hT⟩ | ⟨m,hm,hT⟩
    · exact (P.no_equal_two_offsets hab hac 0 (fun i => Or.inl (hz i))).elim
    · exact (P.no_equal_two_offsets hab hac _ hT).elim
    · exact (no_equalFlexOrbit (P.equalFlexOrbit_of_offsets hab hac m hm hT)).elim
  · by_cases ht : ∀ i, P.offset i = 0
    · exact exceptional_of_ordinates (pureWords_proved L P hw ht)
    · have hshift : ∃ i, P.offset i ≠ 0 := not_forall.mp ht
      have hfam := elimination.unprovedMordellTorsionFamily L P
      by_cases hi : wordIndex P.word ≤ 6
      · exact (SmallShifted.smallShifted_proved P hw hi hshift hfam).elim
      · have hlarge : 7 ≤ wordIndex P.word := by omega
        have hcap := presentation_height_cap deep P hw hlarge
        have hchecks := Sieve.mask_checks_of_remaining elimination.unprovedLargeMaskChecks
        rcases hfam with hz | htwo | hthree
        · exact (ht hz).elim
        · obtain ⟨N⟩ := SmallShifted.normalize_two P hshift htwo
          have hbox := order_two_height_box (q := N.q)
            (by simpa [SmallShifted.parameterValue] using normalized_height_lt deep N hcap)
          exact (Sieve.large_two_by_sieve elimination.unprovedShiftedOrdinateSpecialization
            hchecks.1 N hw hlarge
            (Sieve.parameter_mem (Or.inl rfl) N (by exact hbox))).elim
        · obtain ⟨N⟩ := SmallShifted.normalize_three P hshift hthree
          have hbox := order_three_height_box (q := N.q)
            (by simpa [SmallShifted.parameterValue] using normalized_height_lt deep N hcap)
          exact (Sieve.large_three_by_sieve elimination.unprovedShiftedOrdinateSpecialization
            hchecks.2 N hw hlarge
            (Sieve.parameter_mem (Or.inr rfl) N (by exact hbox))).elim

theorem rankOne_scalene_line (deep : RankOneDeepInputs) (elimination : RankOneElementaryUnproved)
    (L : Line) (nontorsion : ∀ i, ¬ IsTorsion (L.point i)) (h : CyclicSpan L) : Exceptional L := by
  obtain ⟨P⟩ := cyclicSpan_presentation h nontorsion
  exact rankOne_scalene deep elimination L P

#print axioms rankOne_scalene
#print axioms rankOne_scalene_line

end EffectiveHeights.RankOne
