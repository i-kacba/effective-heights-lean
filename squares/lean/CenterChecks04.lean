import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block1537 : checkCenterChunk 1537 128 = true := by decide +kernel

private theorem block1665 : checkCenterChunk 1665 128 = true := by decide +kernel

private theorem block1793 : checkCenterChunk 1793 128 = true := by decide +kernel

private theorem block1921 : checkCenterChunk 1921 128 = true := by decide +kernel

theorem center_checks_1537_2048 : checkCenterChunk 1537 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block1537
    block1665) block1793) block1921

#print axioms center_checks_1537_2048

end Squares22
