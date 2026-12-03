import EffectiveHeights.RankOne.MaskStage3_8R0
import EffectiveHeights.RankOne.MaskStage3_8R4
import EffectiveHeights.RankOne.MaskStage3_8R8
import EffectiveHeights.RankOne.MaskStage3_8R12
import EffectiveHeights.RankOne.MaskStage3_8R16
import EffectiveHeights.RankOne.MaskStage3_8R20
import EffectiveHeights.RankOne.MaskStage3_8R24
import EffectiveHeights.RankOne.MaskStage3_8R28
import EffectiveHeights.RankOne.MaskStage3_8R32
import EffectiveHeights.RankOne.MaskStage3_8R36
import EffectiveHeights.RankOne.MaskStage3_8R40
import EffectiveHeights.RankOne.MaskStage3_8R44

namespace EffectiveHeights.RankOne.Sieve

private theorem rows (r : Fin 47) :
    checkGroupedRow 3 (sieveStage 3 8) r.val
      (coords3_8[r.val]?.getD none) buckets3_0 buckets3_1 buckets3_2 = true := by
  rcases (show r.val < 4 ∨ (4 ≤ r.val ∧ r.val < 8) ∨ (8 ≤ r.val ∧ r.val < 12) ∨ (12 ≤ r.val ∧ r.val < 16) ∨ (16 ≤ r.val ∧ r.val < 20) ∨ (20 ≤ r.val ∧ r.val < 24) ∨ (24 ≤ r.val ∧ r.val < 28) ∨ (28 ≤ r.val ∧ r.val < 32) ∨ (32 ≤ r.val ∧ r.val < 36) ∨ (36 ≤ r.val ∧ r.val < 40) ∨ (40 ≤ r.val ∧ r.val < 44) ∨ (44 ≤ r.val ∧ r.val < 47)
    by omega) with h | h | h | h | h | h | h | h | h | h | h | h
  · have hi : r.val-0 < 4 := by omega
    simpa [show 0+(r.val-0) = r.val by omega] using
      maskRows3_8_0 ⟨r.val-0,hi⟩
  · have hi : r.val-4 < 4 := by omega
    simpa [show 4+(r.val-4) = r.val by omega] using
      maskRows3_8_4 ⟨r.val-4,hi⟩
  · have hi : r.val-8 < 4 := by omega
    simpa [show 8+(r.val-8) = r.val by omega] using
      maskRows3_8_8 ⟨r.val-8,hi⟩
  · have hi : r.val-12 < 4 := by omega
    simpa [show 12+(r.val-12) = r.val by omega] using
      maskRows3_8_12 ⟨r.val-12,hi⟩
  · have hi : r.val-16 < 4 := by omega
    simpa [show 16+(r.val-16) = r.val by omega] using
      maskRows3_8_16 ⟨r.val-16,hi⟩
  · have hi : r.val-20 < 4 := by omega
    simpa [show 20+(r.val-20) = r.val by omega] using
      maskRows3_8_20 ⟨r.val-20,hi⟩
  · have hi : r.val-24 < 4 := by omega
    simpa [show 24+(r.val-24) = r.val by omega] using
      maskRows3_8_24 ⟨r.val-24,hi⟩
  · have hi : r.val-28 < 4 := by omega
    simpa [show 28+(r.val-28) = r.val by omega] using
      maskRows3_8_28 ⟨r.val-28,hi⟩
  · have hi : r.val-32 < 4 := by omega
    simpa [show 32+(r.val-32) = r.val by omega] using
      maskRows3_8_32 ⟨r.val-32,hi⟩
  · have hi : r.val-36 < 4 := by omega
    simpa [show 36+(r.val-36) = r.val by omega] using
      maskRows3_8_36 ⟨r.val-36,hi⟩
  · have hi : r.val-40 < 4 := by omega
    simpa [show 40+(r.val-40) = r.val by omega] using
      maskRows3_8_40 ⟨r.val-40,hi⟩
  · have hi : r.val-44 < 3 := by omega
    simpa [show 44+(r.val-44) = r.val by omega] using
      maskRows3_8_44 ⟨r.val-44,hi⟩

theorem maskStage3_8 : StageMaskChecked 3 (sieveStage 3 8) :=
  stageMaskChecked_of_rows (p := 47) (by decide +kernel) fun r =>
    checkGroupedRow_sound (by decide +kernel) (by decide +kernel) buckets3_0_cover buckets3_1_cover
      buckets3_2_cover (rows r)

#print axioms maskStage3_8

end EffectiveHeights.RankOne.Sieve
