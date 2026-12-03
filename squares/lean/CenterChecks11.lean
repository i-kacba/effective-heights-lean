import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block5121 : checkCenterChunk 5121 64 = true := by decide +kernel

private theorem block5185 : checkCenterChunk 5185 64 = true := by decide +kernel

private theorem block5249 : checkCenterChunk 5249 64 = true := by decide +kernel

private theorem block5313 : checkCenterChunk 5313 64 = true := by decide +kernel

private theorem block5377 : checkCenterChunk 5377 64 = true := by decide +kernel

private theorem block5441 : checkCenterChunk 5441 64 = true := by decide +kernel

private theorem block5505 : checkCenterChunk 5505 64 = true := by decide +kernel

private theorem block5569 : checkCenterChunk 5569 64 = true := by decide +kernel

theorem center_checks_5121_5632 : checkCenterChunk 5121 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block5121 block5185) (check_center_chunk_append block5249 block5313))
    (check_center_chunk_append (check_center_chunk_append block5377 block5441) (check_center_chunk_append block5505 block5569))

#print axioms center_checks_5121_5632

end Squares22
