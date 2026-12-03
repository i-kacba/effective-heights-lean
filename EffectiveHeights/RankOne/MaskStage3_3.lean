import EffectiveHeights.RankOne.MaskStage3_3R0
import EffectiveHeights.RankOne.MaskStage3_3R4
import EffectiveHeights.RankOne.MaskStage3_3R8
import EffectiveHeights.RankOne.MaskStage3_3R12
import EffectiveHeights.RankOne.MaskStage3_3R16
import EffectiveHeights.RankOne.MaskStage3_3R20
import EffectiveHeights.RankOne.MaskStage3_3R24
import EffectiveHeights.RankOne.MaskStage3_3R28

namespace EffectiveHeights.RankOne.Sieve

private theorem rows (r : Fin 29) :
    checkGroupedRow 3 (sieveStage 3 3) r.val
      (coords3_3[r.val]?.getD none) buckets3_0 buckets3_1 buckets3_2 = true := by
  rcases (show r.val < 4 ∨ (4 ≤ r.val ∧ r.val < 8) ∨ (8 ≤ r.val ∧ r.val < 12) ∨ (12 ≤ r.val ∧ r.val < 16) ∨ (16 ≤ r.val ∧ r.val < 20) ∨ (20 ≤ r.val ∧ r.val < 24) ∨ (24 ≤ r.val ∧ r.val < 28) ∨ (28 ≤ r.val ∧ r.val < 29)
    by omega) with h | h | h | h | h | h | h | h
  · have hi : r.val-0 < 4 := by omega
    simpa [show 0+(r.val-0) = r.val by omega] using
      maskRows3_3_0 ⟨r.val-0,hi⟩
  · have hi : r.val-4 < 4 := by omega
    simpa [show 4+(r.val-4) = r.val by omega] using
      maskRows3_3_4 ⟨r.val-4,hi⟩
  · have hi : r.val-8 < 4 := by omega
    simpa [show 8+(r.val-8) = r.val by omega] using
      maskRows3_3_8 ⟨r.val-8,hi⟩
  · have hi : r.val-12 < 4 := by omega
    simpa [show 12+(r.val-12) = r.val by omega] using
      maskRows3_3_12 ⟨r.val-12,hi⟩
  · have hi : r.val-16 < 4 := by omega
    simpa [show 16+(r.val-16) = r.val by omega] using
      maskRows3_3_16 ⟨r.val-16,hi⟩
  · have hi : r.val-20 < 4 := by omega
    simpa [show 20+(r.val-20) = r.val by omega] using
      maskRows3_3_20 ⟨r.val-20,hi⟩
  · have hi : r.val-24 < 4 := by omega
    simpa [show 24+(r.val-24) = r.val by omega] using
      maskRows3_3_24 ⟨r.val-24,hi⟩
  · have hi : r.val-28 < 1 := by omega
    simpa [show 28+(r.val-28) = r.val by omega] using
      maskRows3_3_28 ⟨r.val-28,hi⟩

theorem maskStage3_3 : StageMaskChecked 3 (sieveStage 3 3) :=
  stageMaskChecked_of_rows (p := 29) (by decide +kernel) fun r =>
    checkGroupedRow_sound (by decide +kernel) (by decide +kernel) buckets3_0_cover buckets3_1_cover
      buckets3_2_cover (rows r)

#print axioms maskStage3_3

end EffectiveHeights.RankOne.Sieve
