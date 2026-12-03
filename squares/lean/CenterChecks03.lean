import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block1025 : checkCenterChunk 1025 128 = true := by decide +kernel

private theorem block1153 : checkCenterChunk 1153 128 = true := by decide +kernel

private theorem block1281 : checkCenterChunk 1281 128 = true := by decide +kernel

private theorem block1409 : checkCenterChunk 1409 128 = true := by decide +kernel

theorem center_checks_1025_1536 : checkCenterChunk 1025 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block1025
    block1153) block1281) block1409

#print axioms center_checks_1025_1536

end Squares22
