import EffectiveHeights.RankOne.MaskStage3_4Data

namespace EffectiveHeights.RankOne.Sieve

set_option Elab.async false
set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem maskRows3_4_12 (i : Fin 4) :
    checkGroupedRow 3 (sieveStage 3 4) (12+i.val)
      (coords3_4[(12+i.val)]?.getD none) buckets3_0 buckets3_1 buckets3_2 = true := by
  fin_cases i <;> decide +kernel

end EffectiveHeights.RankOne.Sieve
