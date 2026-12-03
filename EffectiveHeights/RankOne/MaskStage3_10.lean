import EffectiveHeights.RankOne.MaskStage3_10R0
import EffectiveHeights.RankOne.MaskStage3_10R4
import EffectiveHeights.RankOne.MaskStage3_10R8
import EffectiveHeights.RankOne.MaskStage3_10R12
import EffectiveHeights.RankOne.MaskStage3_10R16
import EffectiveHeights.RankOne.MaskStage3_10R20
import EffectiveHeights.RankOne.MaskStage3_10R24
import EffectiveHeights.RankOne.MaskStage3_10R28
import EffectiveHeights.RankOne.MaskStage3_10R32
import EffectiveHeights.RankOne.MaskStage3_10R36
import EffectiveHeights.RankOne.MaskStage3_10R40
import EffectiveHeights.RankOne.MaskStage3_10R44
import EffectiveHeights.RankOne.MaskStage3_10R48
import EffectiveHeights.RankOne.MaskStage3_10R52
import EffectiveHeights.RankOne.MaskStage3_10R56

namespace EffectiveHeights.RankOne.Sieve

private theorem rows (r : Fin 59) :
    checkGroupedRow 3 (sieveStage 3 10) r.val
      (coords3_10[r.val]?.getD none) buckets3_0 buckets3_1 buckets3_2 = true := by
  rcases (show r.val < 4 ∨ (4 ≤ r.val ∧ r.val < 8) ∨ (8 ≤ r.val ∧ r.val < 12) ∨ (12 ≤ r.val ∧ r.val < 16) ∨ (16 ≤ r.val ∧ r.val < 20) ∨ (20 ≤ r.val ∧ r.val < 24) ∨ (24 ≤ r.val ∧ r.val < 28) ∨ (28 ≤ r.val ∧ r.val < 32) ∨ (32 ≤ r.val ∧ r.val < 36) ∨ (36 ≤ r.val ∧ r.val < 40) ∨ (40 ≤ r.val ∧ r.val < 44) ∨ (44 ≤ r.val ∧ r.val < 48) ∨ (48 ≤ r.val ∧ r.val < 52) ∨ (52 ≤ r.val ∧ r.val < 56) ∨ (56 ≤ r.val ∧ r.val < 59)
    by omega) with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
  · have hi : r.val-0 < 4 := by omega
    simpa [show 0+(r.val-0) = r.val by omega] using
      maskRows3_10_0 ⟨r.val-0,hi⟩
  · have hi : r.val-4 < 4 := by omega
    simpa [show 4+(r.val-4) = r.val by omega] using
      maskRows3_10_4 ⟨r.val-4,hi⟩
  · have hi : r.val-8 < 4 := by omega
    simpa [show 8+(r.val-8) = r.val by omega] using
      maskRows3_10_8 ⟨r.val-8,hi⟩
  · have hi : r.val-12 < 4 := by omega
    simpa [show 12+(r.val-12) = r.val by omega] using
      maskRows3_10_12 ⟨r.val-12,hi⟩
  · have hi : r.val-16 < 4 := by omega
    simpa [show 16+(r.val-16) = r.val by omega] using
      maskRows3_10_16 ⟨r.val-16,hi⟩
  · have hi : r.val-20 < 4 := by omega
    simpa [show 20+(r.val-20) = r.val by omega] using
      maskRows3_10_20 ⟨r.val-20,hi⟩
  · have hi : r.val-24 < 4 := by omega
    simpa [show 24+(r.val-24) = r.val by omega] using
      maskRows3_10_24 ⟨r.val-24,hi⟩
  · have hi : r.val-28 < 4 := by omega
    simpa [show 28+(r.val-28) = r.val by omega] using
      maskRows3_10_28 ⟨r.val-28,hi⟩
  · have hi : r.val-32 < 4 := by omega
    simpa [show 32+(r.val-32) = r.val by omega] using
      maskRows3_10_32 ⟨r.val-32,hi⟩
  · have hi : r.val-36 < 4 := by omega
    simpa [show 36+(r.val-36) = r.val by omega] using
      maskRows3_10_36 ⟨r.val-36,hi⟩
  · have hi : r.val-40 < 4 := by omega
    simpa [show 40+(r.val-40) = r.val by omega] using
      maskRows3_10_40 ⟨r.val-40,hi⟩
  · have hi : r.val-44 < 4 := by omega
    simpa [show 44+(r.val-44) = r.val by omega] using
      maskRows3_10_44 ⟨r.val-44,hi⟩
  · have hi : r.val-48 < 4 := by omega
    simpa [show 48+(r.val-48) = r.val by omega] using
      maskRows3_10_48 ⟨r.val-48,hi⟩
  · have hi : r.val-52 < 4 := by omega
    simpa [show 52+(r.val-52) = r.val by omega] using
      maskRows3_10_52 ⟨r.val-52,hi⟩
  · have hi : r.val-56 < 3 := by omega
    simpa [show 56+(r.val-56) = r.val by omega] using
      maskRows3_10_56 ⟨r.val-56,hi⟩

theorem maskStage3_10 : StageMaskChecked 3 (sieveStage 3 10) :=
  stageMaskChecked_of_rows (p := 59) (by decide +kernel) fun r =>
    checkGroupedRow_sound (by decide +kernel) (by decide +kernel) buckets3_0_cover buckets3_1_cover
      buckets3_2_cover (rows r)

#print axioms maskStage3_10

end EffectiveHeights.RankOne.Sieve
