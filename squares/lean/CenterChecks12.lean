import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block5633 : checkCenterChunk 5633 64 = true := by decide +kernel

private theorem block5697 : checkCenterChunk 5697 64 = true := by decide +kernel

private theorem block5761 : checkCenterChunk 5761 64 = true := by decide +kernel

private theorem block5825 : checkCenterChunk 5825 64 = true := by decide +kernel

private theorem block5889 : checkCenterChunk 5889 64 = true := by decide +kernel

private theorem block5953 : checkCenterChunk 5953 64 = true := by decide +kernel

private theorem block6017 : checkCenterChunk 6017 64 = true := by decide +kernel

private theorem block6081 : checkCenterChunk 6081 64 = true := by decide +kernel

theorem center_checks_5633_6144 : checkCenterChunk 5633 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block5633 block5697) (check_center_chunk_append block5761 block5825))
    (check_center_chunk_append (check_center_chunk_append block5889 block5953) (check_center_chunk_append block6017 block6081))

#print axioms center_checks_5633_6144

end Squares22
