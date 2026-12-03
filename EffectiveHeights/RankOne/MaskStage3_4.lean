import EffectiveHeights.RankOne.MaskStage3_4R0
import EffectiveHeights.RankOne.MaskStage3_4R4
import EffectiveHeights.RankOne.MaskStage3_4R8
import EffectiveHeights.RankOne.MaskStage3_4R12
import EffectiveHeights.RankOne.MaskStage3_4R16
import EffectiveHeights.RankOne.MaskStage3_4R20
import EffectiveHeights.RankOne.MaskStage3_4R24
import EffectiveHeights.RankOne.MaskStage3_4R28

namespace EffectiveHeights.RankOne.Sieve

private theorem rows (r : Fin 31) :
    checkGroupedRow 3 (sieveStage 3 4) r.val
      (coords3_4[r.val]?.getD none) buckets3_0 buckets3_1 buckets3_2 = true := by
  rcases (show r.val < 4 ∨ (4 ≤ r.val ∧ r.val < 8) ∨ (8 ≤ r.val ∧ r.val < 12) ∨ (12 ≤ r.val ∧ r.val < 16) ∨ (16 ≤ r.val ∧ r.val < 20) ∨ (20 ≤ r.val ∧ r.val < 24) ∨ (24 ≤ r.val ∧ r.val < 28) ∨ (28 ≤ r.val ∧ r.val < 31)
    by omega) with h | h | h | h | h | h | h | h
  · have hi : r.val-0 < 4 := by omega
    simpa [show 0+(r.val-0) = r.val by omega] using
      maskRows3_4_0 ⟨r.val-0,hi⟩
  · have hi : r.val-4 < 4 := by omega
    simpa [show 4+(r.val-4) = r.val by omega] using
      maskRows3_4_4 ⟨r.val-4,hi⟩
  · have hi : r.val-8 < 4 := by omega
    simpa [show 8+(r.val-8) = r.val by omega] using
      maskRows3_4_8 ⟨r.val-8,hi⟩
  · have hi : r.val-12 < 4 := by omega
    simpa [show 12+(r.val-12) = r.val by omega] using
      maskRows3_4_12 ⟨r.val-12,hi⟩
  · have hi : r.val-16 < 4 := by omega
    simpa [show 16+(r.val-16) = r.val by omega] using
      maskRows3_4_16 ⟨r.val-16,hi⟩
  · have hi : r.val-20 < 4 := by omega
    simpa [show 20+(r.val-20) = r.val by omega] using
      maskRows3_4_20 ⟨r.val-20,hi⟩
  · have hi : r.val-24 < 4 := by omega
    simpa [show 24+(r.val-24) = r.val by omega] using
      maskRows3_4_24 ⟨r.val-24,hi⟩
  · have hi : r.val-28 < 3 := by omega
    simpa [show 28+(r.val-28) = r.val by omega] using
      maskRows3_4_28 ⟨r.val-28,hi⟩

theorem maskStage3_4 : StageMaskChecked 3 (sieveStage 3 4) :=
  stageMaskChecked_of_rows (p := 31) (by decide +kernel) fun r =>
    checkGroupedRow_sound (by decide +kernel) (by decide +kernel) buckets3_0_cover buckets3_1_cover
      buckets3_2_cover (rows r)

#print axioms maskStage3_4

end EffectiveHeights.RankOne.Sieve
