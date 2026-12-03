import EffectiveHeights.RankOne.RankOneHeights
import EffectiveHeights.RankOne.RankOneOrbit
import EffectiveHeights.RankOne.PurePacket
import EffectiveHeights.RankOne.SmallVerifiedRanges
import EffectiveHeights.RankOne.LargeShifted
import EffectiveHeights.RankOne.MordellTorsionFamily
import EffectiveHeights.RankOne.MordellOne

namespace EffectiveHeights.RankOne

/-- The torsion alternatives for the three offsets of a cyclic presentation. -/
def MordellTorsionFamily : Prop :=
  ∀ (L : Line) (P : CyclicPresentation L), OffsetFamily L P

theorem mordellTorsionFamily_proved : MordellTorsionFamily :=
  mordellTorsionFamily_of_one mordell_one_abscissa

theorem rankOne_scalene (deep : RankOneDeepInputs)
    (L : Line) (P : CyclicPresentation L) : Exceptional L := by
  rcases presentation_in_certificate deep P with ⟨hab,hac⟩ | hw
  · rcases mordellTorsionFamily_proved L P with hz | ⟨e,he,hT⟩ | ⟨m,hm,hT⟩
    · exact (P.no_equal_two_offsets hab hac 0 (fun i => Or.inl (hz i))).elim
    · exact (P.no_equal_two_offsets hab hac _ hT).elim
    · exact (no_equalFlexOrbit (P.equalFlexOrbit_of_offsets hab hac m hm hT)).elim
  · by_cases ht : ∀ i, P.offset i = 0
    · exact exceptional_of_ordinates (pureWords_proved L P hw ht)
    · have hshift : ∃ i, P.offset i ≠ 0 := not_forall.mp ht
      have hfam := mordellTorsionFamily_proved L P
      by_cases hi : wordIndex P.word ≤ 6
      · exact (SmallShifted.smallShifted_proved P hw hi hshift hfam).elim
      · exact (largeShifted_proved deep P hw
          (by omega) hshift hfam).elim

theorem rankOne_scalene_line (deep : RankOneDeepInputs)
    (L : Line) (nontorsion : ∀ i, ¬ IsTorsion (L.point i)) (h : CyclicSpan L) : Exceptional L := by
  obtain ⟨P⟩ := cyclicSpan_presentation h nontorsion
  exact rankOne_scalene deep L P

end EffectiveHeights.RankOne
