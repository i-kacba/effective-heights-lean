import EffectiveHeights.RankOne.MaskStage2_6R0
import EffectiveHeights.RankOne.MaskStage2_6R4
import EffectiveHeights.RankOne.MaskStage2_6R8
import EffectiveHeights.RankOne.MaskStage2_6R12
import EffectiveHeights.RankOne.MaskStage2_6R16
import EffectiveHeights.RankOne.MaskStage2_6R20
import EffectiveHeights.RankOne.MaskStage2_6R24
import EffectiveHeights.RankOne.MaskStage2_6R28
import EffectiveHeights.RankOne.MaskStage2_6R32
import EffectiveHeights.RankOne.MaskStage2_6R36
import EffectiveHeights.RankOne.MaskStage2_6R40

namespace EffectiveHeights.RankOne.Sieve

private theorem rows (r : Fin 41) :
    checkGroupedRow 2 (sieveStage 2 6) r.val
      (coords2_6[r.val]?.getD none) buckets2_0 buckets2_1 buckets2_2 = true := by
  rcases (show r.val < 4 ∨ (4 ≤ r.val ∧ r.val < 8) ∨ (8 ≤ r.val ∧ r.val < 12) ∨ (12 ≤ r.val ∧ r.val < 16) ∨ (16 ≤ r.val ∧ r.val < 20) ∨ (20 ≤ r.val ∧ r.val < 24) ∨ (24 ≤ r.val ∧ r.val < 28) ∨ (28 ≤ r.val ∧ r.val < 32) ∨ (32 ≤ r.val ∧ r.val < 36) ∨ (36 ≤ r.val ∧ r.val < 40) ∨ (40 ≤ r.val ∧ r.val < 41)
    by omega) with h | h | h | h | h | h | h | h | h | h | h
  · have hi : r.val-0 < 4 := by omega
    simpa [show 0+(r.val-0) = r.val by omega] using
      maskRows2_6_0 ⟨r.val-0,hi⟩
  · have hi : r.val-4 < 4 := by omega
    simpa [show 4+(r.val-4) = r.val by omega] using
      maskRows2_6_4 ⟨r.val-4,hi⟩
  · have hi : r.val-8 < 4 := by omega
    simpa [show 8+(r.val-8) = r.val by omega] using
      maskRows2_6_8 ⟨r.val-8,hi⟩
  · have hi : r.val-12 < 4 := by omega
    simpa [show 12+(r.val-12) = r.val by omega] using
      maskRows2_6_12 ⟨r.val-12,hi⟩
  · have hi : r.val-16 < 4 := by omega
    simpa [show 16+(r.val-16) = r.val by omega] using
      maskRows2_6_16 ⟨r.val-16,hi⟩
  · have hi : r.val-20 < 4 := by omega
    simpa [show 20+(r.val-20) = r.val by omega] using
      maskRows2_6_20 ⟨r.val-20,hi⟩
  · have hi : r.val-24 < 4 := by omega
    simpa [show 24+(r.val-24) = r.val by omega] using
      maskRows2_6_24 ⟨r.val-24,hi⟩
  · have hi : r.val-28 < 4 := by omega
    simpa [show 28+(r.val-28) = r.val by omega] using
      maskRows2_6_28 ⟨r.val-28,hi⟩
  · have hi : r.val-32 < 4 := by omega
    simpa [show 32+(r.val-32) = r.val by omega] using
      maskRows2_6_32 ⟨r.val-32,hi⟩
  · have hi : r.val-36 < 4 := by omega
    simpa [show 36+(r.val-36) = r.val by omega] using
      maskRows2_6_36 ⟨r.val-36,hi⟩
  · have hi : r.val-40 < 1 := by omega
    simpa [show 40+(r.val-40) = r.val by omega] using
      maskRows2_6_40 ⟨r.val-40,hi⟩

theorem maskStage2_6 : StageMaskChecked 2 (sieveStage 2 6) :=
  stageMaskChecked_of_rows (p := 41) (by decide +kernel) fun r =>
    checkGroupedRow_sound (by decide +kernel) (by decide +kernel) buckets2_0_cover buckets2_1_cover
      buckets2_2_cover (rows r)

#print axioms maskStage2_6

end EffectiveHeights.RankOne.Sieve
