import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block1 : checkCenterChunk 1 128 = true := by decide +kernel

private theorem block129 : checkCenterChunk 129 128 = true := by decide +kernel

private theorem block257 : checkCenterChunk 257 128 = true := by decide +kernel

private theorem block385 : checkCenterChunk 385 128 = true := by decide +kernel

theorem center_checks_1_512 : checkCenterChunk 1 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block1
    block129) block257) block385

#print axioms center_checks_1_512

end Squares22
