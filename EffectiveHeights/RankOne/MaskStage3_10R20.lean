import EffectiveHeights.RankOne.MaskStage3_10Data

namespace EffectiveHeights.RankOne.Sieve

set_option Elab.async false
set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem maskRows3_10_20 (i : Fin 4) :
    checkGroupedRow 3 (sieveStage 3 10) (20+i.val)
      (coords3_10[(20+i.val)]?.getD none) buckets3_0 buckets3_1 buckets3_2 = true := by
  fin_cases i <;> decide +kernel

end EffectiveHeights.RankOne.Sieve
