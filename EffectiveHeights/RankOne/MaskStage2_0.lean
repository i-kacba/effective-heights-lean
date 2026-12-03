import EffectiveHeights.RankOne.MaskBuckets2_0
import EffectiveHeights.RankOne.MaskBuckets2_1
import EffectiveHeights.RankOne.MaskBuckets2_2

namespace EffectiveHeights.RankOne.Sieve

set_option Elab.async false

private def coords : Array Ordinates := grouped_coords% 2 0

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
private theorem rows (r : Fin 17) :
    checkGroupedRow 2 (sieveStage 2 0) r.val (coords[r.val]?.getD none)
      buckets2_0 buckets2_1 buckets2_2 = true := by
  fin_cases r <;> decide +kernel

theorem maskStage2_0 : StageMaskChecked 2 (sieveStage 2 0) :=
  stageMaskChecked_of_rows (p := 17) (by decide +kernel) fun r =>
    checkGroupedRow_sound (by decide +kernel) (by decide +kernel) buckets2_0_cover buckets2_1_cover
      buckets2_2_cover (rows r)

#print axioms maskStage2_0

end EffectiveHeights.RankOne.Sieve
