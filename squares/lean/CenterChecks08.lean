import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block3585 : checkCenterChunk 3585 128 = true := by decide +kernel

private theorem block3713 : checkCenterChunk 3713 128 = true := by decide +kernel

private theorem block3841 : checkCenterChunk 3841 128 = true := by decide +kernel

private theorem block3969 : checkCenterChunk 3969 128 = true := by decide +kernel

theorem center_checks_3585_4096 : checkCenterChunk 3585 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block3585
    block3713) block3841) block3969

#print axioms center_checks_3585_4096

end Squares22
