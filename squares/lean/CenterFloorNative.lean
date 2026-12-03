import CenterFloor

namespace Squares22

private def check262144 : Bool := centerCheck (2^18)

set_option linter.deprecated false in
theorem center_check_262144 : centerCheck (2^18) = true := Lean.ofReduceBool check262144 true rfl

theorem center_floor_262144 (B : Board) : 2^18 < B.e.natAbs :=
  center_floor_of_check center_check_262144 B

#print axioms center_check_262144
#print axioms center_floor_262144

end Squares22
