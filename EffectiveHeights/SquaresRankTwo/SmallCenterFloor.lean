module

public import EffectiveHeights.SquaresRankTwo.CenterFloor
import all Init.Data.Array.Basic

public section

namespace EffectiveHeights.Squares22

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem center_check_64 : centerCheck 64 = true := by decide +kernel

theorem center_floor_64 (B : Board) : 64 < B.e.natAbs := center_floor_of_check center_check_64 B


end EffectiveHeights.Squares22
