import EffectiveHeights.RankOne.GroupedMaskData

namespace EffectiveHeights.RankOne.Sieve

set_option maxRecDepth 65536 in
def buckets3_0 : List Bucket := mask_buckets% 3 0

set_option Elab.async false

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem buckets3_0_indices : bucketIndicesBounded buckets3_0 (8*(38*26)) = true := by
  decide +kernel

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem buckets3_0_bits : bucketBitsMatch buckets3_0 = true := by
  decide +kernel

end EffectiveHeights.RankOne.Sieve
