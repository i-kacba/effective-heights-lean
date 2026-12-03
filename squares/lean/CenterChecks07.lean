import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block3073 : checkCenterChunk 3073 128 = true := by decide +kernel

private theorem block3201 : checkCenterChunk 3201 128 = true := by decide +kernel

private theorem block3329 : checkCenterChunk 3329 128 = true := by decide +kernel

private theorem block3457 : checkCenterChunk 3457 128 = true := by decide +kernel

theorem center_checks_3073_3584 : checkCenterChunk 3073 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block3073
    block3201) block3329) block3457

#print axioms center_checks_3073_3584

end Squares22
