import EffectiveHeights.RankOne.LargeMask

namespace EffectiveHeights.RankOne.Sieve

def twoAt19 : PackedStage := packedTwo[1]?.getD (0,#[])

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
/-- All saved order-two masks at 19, checked against the direct signed test. -/
theorem order_two_masks_at_19 (r : Fin 19) :
    directMaskRowMatches 2 twoAt19 r.val = true := by
  fin_cases r <;> decide +kernel

#print axioms order_two_masks_at_19

end EffectiveHeights.RankOne.Sieve
