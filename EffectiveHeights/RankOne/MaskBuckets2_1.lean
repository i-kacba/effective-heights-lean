import EffectiveHeights.RankOne.GroupedMaskData

namespace EffectiveHeights.RankOne.Sieve

set_option maxRecDepth 65536 in
def buckets2_1 : List Bucket := mask_buckets% 2 1

set_option Elab.async false

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
private theorem checked :
    checkedBuckets ((cases 2).map (fun key => key.2.1)) buckets2_1 = true := by
  decide +kernel

theorem buckets2_1_cover : BucketsCover ((cases 2).map (fun key => key.2.1)) buckets2_1 :=
  bucketsCover_of_checked checked

#print axioms buckets2_1_cover

end EffectiveHeights.RankOne.Sieve
