import EffectiveHeights.RankOne.MaskBuckets3_1Data
import EffectiveHeights.RankOne.GroupedMaskWindows

namespace EffectiveHeights.RankOne.Sieve

set_option Elab.async false
set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem buckets3_1_window4 (i : Fin 2) :
    bucketWindowMatches ((cases 3).map (fun key => key.2.1)) buckets3_1
      ((4+i.val)*(38*26)) (38*26) = true := by
  rw [← Nat.mul_assoc, ← checkWordWindow_eq]
  fin_cases i <;> decide +kernel

end EffectiveHeights.RankOne.Sieve
