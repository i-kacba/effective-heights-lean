import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block4609 : checkCenterChunk 4609 64 = true := by decide +kernel

private theorem block4673 : checkCenterChunk 4673 64 = true := by decide +kernel

private theorem block4737 : checkCenterChunk 4737 64 = true := by decide +kernel

private theorem block4801 : checkCenterChunk 4801 64 = true := by decide +kernel

private theorem block4865 : checkCenterChunk 4865 64 = true := by decide +kernel

private theorem block4929 : checkCenterChunk 4929 64 = true := by decide +kernel

private theorem block4993 : checkCenterChunk 4993 64 = true := by decide +kernel

private theorem block5057 : checkCenterChunk 5057 64 = true := by decide +kernel

theorem center_checks_4609_5120 : checkCenterChunk 4609 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block4609 block4673) (check_center_chunk_append block4737 block4801))
    (check_center_chunk_append (check_center_chunk_append block4865 block4929) (check_center_chunk_append block4993 block5057))

#print axioms center_checks_4609_5120

end Squares22
