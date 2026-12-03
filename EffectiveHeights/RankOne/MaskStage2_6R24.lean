import EffectiveHeights.RankOne.MaskStage2_6Data

namespace EffectiveHeights.RankOne.Sieve

set_option Elab.async false
set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem maskRows2_6_24 (i : Fin 4) :
    checkGroupedRow 2 (sieveStage 2 6) (24+i.val)
      (coords2_6[(24+i.val)]?.getD none) buckets2_0 buckets2_1 buckets2_2 = true := by
  fin_cases i <;> decide +kernel

end EffectiveHeights.RankOne.Sieve
