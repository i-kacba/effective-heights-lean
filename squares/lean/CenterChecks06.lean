import CenterSearch

namespace Squares22

set_option maxHeartbeats 0
set_option maxRecDepth 8192

private theorem block2561 : checkCenterChunk 2561 128 = true := by decide +kernel

private theorem block2689 : checkCenterChunk 2689 128 = true := by decide +kernel

private theorem block2817 : checkCenterChunk 2817 128 = true := by decide +kernel

private theorem block2945 : checkCenterChunk 2945 128 = true := by decide +kernel

theorem center_checks_2561_3072 : checkCenterChunk 2561 512 = true :=
  check_center_chunk_append (check_center_chunk_append (check_center_chunk_append block2561
    block2689) block2817) block2945

#print axioms center_checks_2561_3072

end Squares22
