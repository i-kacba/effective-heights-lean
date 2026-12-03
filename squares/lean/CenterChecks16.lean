import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block7681 : checkCenterChunk 7681 64 = true := by decide +kernel

private theorem block7745 : checkCenterChunk 7745 64 = true := by decide +kernel

private theorem block7809 : checkCenterChunk 7809 64 = true := by decide +kernel

private theorem block7873 : checkCenterChunk 7873 64 = true := by decide +kernel

private theorem block7937 : checkCenterChunk 7937 64 = true := by decide +kernel

private theorem block8001 : checkCenterChunk 8001 64 = true := by decide +kernel

private theorem block8065 : checkCenterChunk 8065 64 = true := by decide +kernel

private theorem block8129 : checkCenterChunk 8129 64 = true := by decide +kernel

theorem center_checks_7681_8192 : checkCenterChunk 7681 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block7681 block7745) (check_center_chunk_append block7809 block7873))
    (check_center_chunk_append (check_center_chunk_append block7937 block8001) (check_center_chunk_append block8065 block8129))

#print axioms center_checks_7681_8192

end Squares22
