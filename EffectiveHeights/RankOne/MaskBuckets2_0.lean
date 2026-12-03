import EffectiveHeights.RankOne.GroupedMaskData

namespace EffectiveHeights.RankOne.Sieve

set_option maxRecDepth 65536 in
def buckets2_0 : List Bucket := mask_buckets% 2 0

set_option Elab.async false

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
private theorem checked :
    checkedBuckets ((cases 2).map Prod.fst) buckets2_0 = true := by
  decide +kernel

theorem buckets2_0_cover : BucketsCover ((cases 2).map Prod.fst) buckets2_0 :=
  bucketsCover_of_checked checked

#print axioms buckets2_0_cover

end EffectiveHeights.RankOne.Sieve
