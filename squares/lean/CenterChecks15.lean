import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block7169 : checkCenterChunk 7169 64 = true := by decide +kernel

private theorem block7233 : checkCenterChunk 7233 64 = true := by decide +kernel

private theorem block7297 : checkCenterChunk 7297 64 = true := by decide +kernel

private theorem block7361 : checkCenterChunk 7361 64 = true := by decide +kernel

private theorem block7425 : checkCenterChunk 7425 64 = true := by decide +kernel

private theorem block7489 : checkCenterChunk 7489 64 = true := by decide +kernel

private theorem block7553 : checkCenterChunk 7553 64 = true := by decide +kernel

private theorem block7617 : checkCenterChunk 7617 64 = true := by decide +kernel

theorem center_checks_7169_7680 : checkCenterChunk 7169 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block7169 block7233) (check_center_chunk_append block7297 block7361))
    (check_center_chunk_append (check_center_chunk_append block7425 block7489) (check_center_chunk_append block7553 block7617))

#print axioms center_checks_7169_7680

end Squares22
