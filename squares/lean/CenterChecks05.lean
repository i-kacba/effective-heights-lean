import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block2049 : checkCenterChunk 2049 128 = true := by decide +kernel

private theorem block2177 : checkCenterChunk 2177 128 = true := by decide +kernel

private theorem block2305 : checkCenterChunk 2305 128 = true := by decide +kernel

private theorem block2433 : checkCenterChunk 2433 128 = true := by decide +kernel

theorem center_checks_2049_2560 : checkCenterChunk 2049 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block2049
    block2177) block2305) block2433

#print axioms center_checks_2049_2560

end Squares22
