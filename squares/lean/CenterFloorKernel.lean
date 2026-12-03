import CenterFloorChunks
import CenterChecks01
import CenterChecks02
import CenterChecks03
import CenterChecks04
import CenterChecks05
import CenterChecks06
import CenterChecks07
import CenterChecks08

import CenterChecks09
import CenterChecks10
import CenterChecks11
import CenterChecks12
import CenterChecks13
import CenterChecks14
import CenterChecks15
import CenterChecks16

namespace Squares22

private theorem center_checks_through_1024 : checkCenterChunk 1 1024 = true :=
  check_center_chunk_append center_checks_1_512 center_checks_513_1024

private theorem center_checks_through_1536 : checkCenterChunk 1 1536 = true :=
  check_center_chunk_append center_checks_through_1024 center_checks_1025_1536

private theorem center_checks_through_2048 : checkCenterChunk 1 2048 = true :=
  check_center_chunk_append center_checks_through_1536 center_checks_1537_2048

private theorem center_checks_through_2560 : checkCenterChunk 1 2560 = true :=
  check_center_chunk_append center_checks_through_2048 center_checks_2049_2560

private theorem center_checks_through_3072 : checkCenterChunk 1 3072 = true :=
  check_center_chunk_append center_checks_through_2560 center_checks_2561_3072

private theorem center_checks_through_3584 : checkCenterChunk 1 3584 = true :=
  check_center_chunk_append center_checks_through_3072 center_checks_3073_3584

private theorem center_checks_through_4096 : checkCenterChunk 1 4096 = true :=
  check_center_chunk_append center_checks_through_3584 center_checks_3585_4096

theorem center_floor_kernel_4096 (B : Board) : 4096 < B.e.natAbs := by
  by_contra! h
  exact center_chunk_of_check center_checks_through_4096 B
    (Int.natAbs_pos.mpr B.center_pos.ne') (by omega)

#print axioms center_floor_kernel_4096

private theorem center_checks_through_4608 : checkCenterChunk 1 4608 = true :=
  check_center_chunk_append center_checks_through_4096 center_checks_4097_4608

private theorem center_checks_through_5120 : checkCenterChunk 1 5120 = true :=
  check_center_chunk_append center_checks_through_4608 center_checks_4609_5120

private theorem center_checks_through_5632 : checkCenterChunk 1 5632 = true :=
  check_center_chunk_append center_checks_through_5120 center_checks_5121_5632

private theorem center_checks_through_6144 : checkCenterChunk 1 6144 = true :=
  check_center_chunk_append center_checks_through_5632 center_checks_5633_6144

private theorem center_checks_through_6656 : checkCenterChunk 1 6656 = true :=
  check_center_chunk_append center_checks_through_6144 center_checks_6145_6656

private theorem center_checks_through_7168 : checkCenterChunk 1 7168 = true :=
  check_center_chunk_append center_checks_through_6656 center_checks_6657_7168

private theorem center_checks_through_7680 : checkCenterChunk 1 7680 = true :=
  check_center_chunk_append center_checks_through_7168 center_checks_7169_7680

private theorem center_checks_through_8192 : checkCenterChunk 1 8192 = true :=
  check_center_chunk_append center_checks_through_7680 center_checks_7681_8192

theorem center_floor_kernel_8192 (B : Board) : 8192 < B.e.natAbs := by
  by_contra! h
  exact center_chunk_of_check center_checks_through_8192 B
    (Int.natAbs_pos.mpr B.center_pos.ne') (by omega)

#print axioms center_floor_kernel_8192

end Squares22
