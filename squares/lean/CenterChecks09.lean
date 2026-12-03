import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block4097 : checkCenterChunk 4097 64 = true := by decide +kernel

private theorem block4161 : checkCenterChunk 4161 64 = true := by decide +kernel

private theorem block4225 : checkCenterChunk 4225 64 = true := by decide +kernel

private theorem block4289 : checkCenterChunk 4289 64 = true := by decide +kernel

private theorem block4353 : checkCenterChunk 4353 64 = true := by decide +kernel

private theorem block4417 : checkCenterChunk 4417 64 = true := by decide +kernel

private theorem block4481 : checkCenterChunk 4481 64 = true := by decide +kernel

private theorem block4545 : checkCenterChunk 4545 64 = true := by decide +kernel

theorem center_checks_4097_4608 : checkCenterChunk 4097 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block4097 block4161) (check_center_chunk_append block4225 block4289))
    (check_center_chunk_append (check_center_chunk_append block4353 block4417) (check_center_chunk_append block4481 block4545))

#print axioms center_checks_4097_4608

end Squares22
