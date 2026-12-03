import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block513 : checkCenterChunk 513 128 = true := by decide +kernel

private theorem block641 : checkCenterChunk 641 128 = true := by decide +kernel

private theorem block769 : checkCenterChunk 769 128 = true := by decide +kernel

private theorem block897 : checkCenterChunk 897 128 = true := by decide +kernel

theorem center_checks_513_1024 : checkCenterChunk 513 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block513
    block641) block769) block897

#print axioms center_checks_513_1024

end Squares22
