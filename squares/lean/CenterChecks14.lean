import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block6657 : checkCenterChunk 6657 64 = true := by decide +kernel

private theorem block6721 : checkCenterChunk 6721 64 = true := by decide +kernel

private theorem block6785 : checkCenterChunk 6785 64 = true := by decide +kernel

private theorem block6849 : checkCenterChunk 6849 64 = true := by decide +kernel

private theorem block6913 : checkCenterChunk 6913 64 = true := by decide +kernel

private theorem block6977 : checkCenterChunk 6977 64 = true := by decide +kernel

private theorem block7041 : checkCenterChunk 7041 64 = true := by decide +kernel

private theorem block7105 : checkCenterChunk 7105 64 = true := by decide +kernel

theorem center_checks_6657_7168 : checkCenterChunk 6657 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block6657 block6721) (check_center_chunk_append block6785 block6849))
    (check_center_chunk_append (check_center_chunk_append block6913 block6977) (check_center_chunk_append block7041 block7105))

#print axioms center_checks_6657_7168

end Squares22
