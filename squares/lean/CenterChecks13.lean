import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block6145 : checkCenterChunk 6145 64 = true := by decide +kernel

private theorem block6209 : checkCenterChunk 6209 64 = true := by decide +kernel

private theorem block6273 : checkCenterChunk 6273 64 = true := by decide +kernel

private theorem block6337 : checkCenterChunk 6337 64 = true := by decide +kernel

private theorem block6401 : checkCenterChunk 6401 64 = true := by decide +kernel

private theorem block6465 : checkCenterChunk 6465 64 = true := by decide +kernel

private theorem block6529 : checkCenterChunk 6529 64 = true := by decide +kernel

private theorem block6593 : checkCenterChunk 6593 64 = true := by decide +kernel

theorem center_checks_6145_6656 : checkCenterChunk 6145 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block6145 block6209) (check_center_chunk_append block6273 block6337))
    (check_center_chunk_append (check_center_chunk_append block6401 block6465) (check_center_chunk_append block6529 block6593))

#print axioms center_checks_6145_6656

end Squares22
