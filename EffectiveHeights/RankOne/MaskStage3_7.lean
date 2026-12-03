import EffectiveHeights.RankOne.MaskStage3_7R0
import EffectiveHeights.RankOne.MaskStage3_7R4
import EffectiveHeights.RankOne.MaskStage3_7R8
import EffectiveHeights.RankOne.MaskStage3_7R12
import EffectiveHeights.RankOne.MaskStage3_7R16
import EffectiveHeights.RankOne.MaskStage3_7R20
import EffectiveHeights.RankOne.MaskStage3_7R24
import EffectiveHeights.RankOne.MaskStage3_7R28
import EffectiveHeights.RankOne.MaskStage3_7R32
import EffectiveHeights.RankOne.MaskStage3_7R36
import EffectiveHeights.RankOne.MaskStage3_7R40

namespace EffectiveHeights.RankOne.Sieve

private theorem rows (r : Fin 43) :
    checkGroupedRow 3 (sieveStage 3 7) r.val
      (coords3_7[r.val]?.getD none) buckets3_0 buckets3_1 buckets3_2 = true := by
  rcases (show r.val < 4 ∨ (4 ≤ r.val ∧ r.val < 8) ∨ (8 ≤ r.val ∧ r.val < 12) ∨ (12 ≤ r.val ∧ r.val < 16) ∨ (16 ≤ r.val ∧ r.val < 20) ∨ (20 ≤ r.val ∧ r.val < 24) ∨ (24 ≤ r.val ∧ r.val < 28) ∨ (28 ≤ r.val ∧ r.val < 32) ∨ (32 ≤ r.val ∧ r.val < 36) ∨ (36 ≤ r.val ∧ r.val < 40) ∨ (40 ≤ r.val ∧ r.val < 43)
    by omega) with h | h | h | h | h | h | h | h | h | h | h
  · have hi : r.val-0 < 4 := by omega
    simpa [show 0+(r.val-0) = r.val by omega] using
      maskRows3_7_0 ⟨r.val-0,hi⟩
  · have hi : r.val-4 < 4 := by omega
    simpa [show 4+(r.val-4) = r.val by omega] using
      maskRows3_7_4 ⟨r.val-4,hi⟩
  · have hi : r.val-8 < 4 := by omega
    simpa [show 8+(r.val-8) = r.val by omega] using
      maskRows3_7_8 ⟨r.val-8,hi⟩
  · have hi : r.val-12 < 4 := by omega
    simpa [show 12+(r.val-12) = r.val by omega] using
      maskRows3_7_12 ⟨r.val-12,hi⟩
  · have hi : r.val-16 < 4 := by omega
    simpa [show 16+(r.val-16) = r.val by omega] using
      maskRows3_7_16 ⟨r.val-16,hi⟩
  · have hi : r.val-20 < 4 := by omega
    simpa [show 20+(r.val-20) = r.val by omega] using
      maskRows3_7_20 ⟨r.val-20,hi⟩
  · have hi : r.val-24 < 4 := by omega
    simpa [show 24+(r.val-24) = r.val by omega] using
      maskRows3_7_24 ⟨r.val-24,hi⟩
  · have hi : r.val-28 < 4 := by omega
    simpa [show 28+(r.val-28) = r.val by omega] using
      maskRows3_7_28 ⟨r.val-28,hi⟩
  · have hi : r.val-32 < 4 := by omega
    simpa [show 32+(r.val-32) = r.val by omega] using
      maskRows3_7_32 ⟨r.val-32,hi⟩
  · have hi : r.val-36 < 4 := by omega
    simpa [show 36+(r.val-36) = r.val by omega] using
      maskRows3_7_36 ⟨r.val-36,hi⟩
  · have hi : r.val-40 < 3 := by omega
    simpa [show 40+(r.val-40) = r.val by omega] using
      maskRows3_7_40 ⟨r.val-40,hi⟩

theorem maskStage3_7 : StageMaskChecked 3 (sieveStage 3 7) :=
  stageMaskChecked_of_rows (p := 43) (by decide +kernel) fun r =>
    checkGroupedRow_sound (by decide +kernel) (by decide +kernel) buckets3_0_cover buckets3_1_cover
      buckets3_2_cover (rows r)

#print axioms maskStage3_7

end EffectiveHeights.RankOne.Sieve
