import EffectiveHeights.RankOne.GroupedMaskData

namespace EffectiveHeights.RankOne.Sieve

set_option maxRecDepth 65536 in
def buckets3_1 : List Bucket := mask_buckets% 3 1

set_option Elab.async false

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem buckets3_1_indices : bucketIndicesBounded buckets3_1 (8*(38*26)) = true := by
  decide +kernel

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem buckets3_1_bits : bucketBitsMatch buckets3_1 = true := by
  decide +kernel

end EffectiveHeights.RankOne.Sieve
