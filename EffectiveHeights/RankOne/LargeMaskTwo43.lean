import EffectiveHeights.RankOne.LargeMask

namespace EffectiveHeights.RankOne.Sieve

def twoAt43 : PackedStage := packedTwo[7]?.getD (0,#[])

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem order_two_masks_at_43 (r : Fin 43) :
    directMaskRowMatches 2 twoAt43 r.val = true := by
  fin_cases r <;> decide +kernel

#print axioms order_two_masks_at_43

end EffectiveHeights.RankOne.Sieve
