import EffectiveHeights.RankOne.MaskStage3_11R0
import EffectiveHeights.RankOne.MaskStage3_11R4
import EffectiveHeights.RankOne.MaskStage3_11R8
import EffectiveHeights.RankOne.MaskStage3_11R12
import EffectiveHeights.RankOne.MaskStage3_11R16
import EffectiveHeights.RankOne.MaskStage3_11R20
import EffectiveHeights.RankOne.MaskStage3_11R24
import EffectiveHeights.RankOne.MaskStage3_11R28
import EffectiveHeights.RankOne.MaskStage3_11R32
import EffectiveHeights.RankOne.MaskStage3_11R36
import EffectiveHeights.RankOne.MaskStage3_11R40
import EffectiveHeights.RankOne.MaskStage3_11R44
import EffectiveHeights.RankOne.MaskStage3_11R48
import EffectiveHeights.RankOne.MaskStage3_11R52
import EffectiveHeights.RankOne.MaskStage3_11R56
import EffectiveHeights.RankOne.MaskStage3_11R60

namespace EffectiveHeights.RankOne.Sieve

private theorem rows (r : Fin 61) :
    checkGroupedRow 3 (sieveStage 3 11) r.val
      (coords3_11[r.val]?.getD none) buckets3_0 buckets3_1 buckets3_2 = true := by
  rcases (show r.val < 4 ∨ (4 ≤ r.val ∧ r.val < 8) ∨ (8 ≤ r.val ∧ r.val < 12) ∨ (12 ≤ r.val ∧ r.val < 16) ∨ (16 ≤ r.val ∧ r.val < 20) ∨ (20 ≤ r.val ∧ r.val < 24) ∨ (24 ≤ r.val ∧ r.val < 28) ∨ (28 ≤ r.val ∧ r.val < 32) ∨ (32 ≤ r.val ∧ r.val < 36) ∨ (36 ≤ r.val ∧ r.val < 40) ∨ (40 ≤ r.val ∧ r.val < 44) ∨ (44 ≤ r.val ∧ r.val < 48) ∨ (48 ≤ r.val ∧ r.val < 52) ∨ (52 ≤ r.val ∧ r.val < 56) ∨ (56 ≤ r.val ∧ r.val < 60) ∨ (60 ≤ r.val ∧ r.val < 61)
    by omega) with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
  · have hi : r.val-0 < 4 := by omega
    simpa [show 0+(r.val-0) = r.val by omega] using
      maskRows3_11_0 ⟨r.val-0,hi⟩
  · have hi : r.val-4 < 4 := by omega
    simpa [show 4+(r.val-4) = r.val by omega] using
      maskRows3_11_4 ⟨r.val-4,hi⟩
  · have hi : r.val-8 < 4 := by omega
    simpa [show 8+(r.val-8) = r.val by omega] using
      maskRows3_11_8 ⟨r.val-8,hi⟩
  · have hi : r.val-12 < 4 := by omega
    simpa [show 12+(r.val-12) = r.val by omega] using
      maskRows3_11_12 ⟨r.val-12,hi⟩
  · have hi : r.val-16 < 4 := by omega
    simpa [show 16+(r.val-16) = r.val by omega] using
      maskRows3_11_16 ⟨r.val-16,hi⟩
  · have hi : r.val-20 < 4 := by omega
    simpa [show 20+(r.val-20) = r.val by omega] using
      maskRows3_11_20 ⟨r.val-20,hi⟩
  · have hi : r.val-24 < 4 := by omega
    simpa [show 24+(r.val-24) = r.val by omega] using
      maskRows3_11_24 ⟨r.val-24,hi⟩
  · have hi : r.val-28 < 4 := by omega
    simpa [show 28+(r.val-28) = r.val by omega] using
      maskRows3_11_28 ⟨r.val-28,hi⟩
  · have hi : r.val-32 < 4 := by omega
    simpa [show 32+(r.val-32) = r.val by omega] using
      maskRows3_11_32 ⟨r.val-32,hi⟩
  · have hi : r.val-36 < 4 := by omega
    simpa [show 36+(r.val-36) = r.val by omega] using
      maskRows3_11_36 ⟨r.val-36,hi⟩
  · have hi : r.val-40 < 4 := by omega
    simpa [show 40+(r.val-40) = r.val by omega] using
      maskRows3_11_40 ⟨r.val-40,hi⟩
  · have hi : r.val-44 < 4 := by omega
    simpa [show 44+(r.val-44) = r.val by omega] using
      maskRows3_11_44 ⟨r.val-44,hi⟩
  · have hi : r.val-48 < 4 := by omega
    simpa [show 48+(r.val-48) = r.val by omega] using
      maskRows3_11_48 ⟨r.val-48,hi⟩
  · have hi : r.val-52 < 4 := by omega
    simpa [show 52+(r.val-52) = r.val by omega] using
      maskRows3_11_52 ⟨r.val-52,hi⟩
  · have hi : r.val-56 < 4 := by omega
    simpa [show 56+(r.val-56) = r.val by omega] using
      maskRows3_11_56 ⟨r.val-56,hi⟩
  · have hi : r.val-60 < 1 := by omega
    simpa [show 60+(r.val-60) = r.val by omega] using
      maskRows3_11_60 ⟨r.val-60,hi⟩

theorem maskStage3_11 : StageMaskChecked 3 (sieveStage 3 11) :=
  stageMaskChecked_of_rows (p := 61) (by decide +kernel) fun r =>
    checkGroupedRow_sound (by decide +kernel) (by decide +kernel) buckets3_0_cover buckets3_1_cover
      buckets3_2_cover (rows r)

#print axioms maskStage3_11

end EffectiveHeights.RankOne.Sieve
