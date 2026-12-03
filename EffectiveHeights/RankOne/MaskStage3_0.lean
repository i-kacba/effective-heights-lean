import EffectiveHeights.RankOne.MaskBuckets3_0
import EffectiveHeights.RankOne.MaskBuckets3_1
import EffectiveHeights.RankOne.MaskBuckets3_2

namespace EffectiveHeights.RankOne.Sieve

set_option Elab.async false

private def coords : Array Ordinates := grouped_coords% 3 0

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
private theorem rows (r : Fin 17) :
    checkGroupedRow 3 (sieveStage 3 0) r.val (coords[r.val]?.getD none)
      buckets3_0 buckets3_1 buckets3_2 = true := by
  fin_cases r <;> decide +kernel

theorem maskStage3_0 : StageMaskChecked 3 (sieveStage 3 0) :=
  stageMaskChecked_of_rows (p := 17) (by decide +kernel) fun r =>
    checkGroupedRow_sound (by decide +kernel) (by decide +kernel) buckets3_0_cover buckets3_1_cover
      buckets3_2_cover (rows r)

#print axioms maskStage3_0

end EffectiveHeights.RankOne.Sieve
