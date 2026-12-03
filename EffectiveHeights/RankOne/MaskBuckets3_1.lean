import EffectiveHeights.RankOne.MaskBuckets3_1W0
import EffectiveHeights.RankOne.MaskBuckets3_1W2
import EffectiveHeights.RankOne.MaskBuckets3_1W4
import EffectiveHeights.RankOne.MaskBuckets3_1W6

namespace EffectiveHeights.RankOne.Sieve

theorem buckets3_1_cover : BucketsCover ((cases 3).map (fun key => key.2.1)) buckets3_1 := by
  apply bucketsCover_of_windows (by decide)
    (by rw [List.length_map,cases_three_count]; decide) buckets3_1_indices buckets3_1_bits
  intro i
  rcases (show i.val < 2 ∨ (2 ≤ i.val ∧ i.val < 4) ∨ (4 ≤ i.val ∧ i.val < 6) ∨ 6 ≤ i.val
    by omega) with h | h | h | h
  · have hi : i.val-0 < 2 := by omega
    simpa [show 0+(i.val-0) = i.val by omega] using
      buckets3_1_window0 ⟨i.val-0,hi⟩
  · have hi : i.val-2 < 2 := by omega
    simpa [show 2+(i.val-2) = i.val by omega] using
      buckets3_1_window2 ⟨i.val-2,hi⟩
  · have hi : i.val-4 < 2 := by omega
    simpa [show 4+(i.val-4) = i.val by omega] using
      buckets3_1_window4 ⟨i.val-4,hi⟩
  · have hi : i.val-6 < 2 := by omega
    simpa [show 6+(i.val-6) = i.val by omega] using
      buckets3_1_window6 ⟨i.val-6,hi⟩

#print axioms buckets3_1_cover

end EffectiveHeights.RankOne.Sieve
