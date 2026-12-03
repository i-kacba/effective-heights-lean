import Assembly
import SieveNative

namespace Squares22

/-- Sector exclusion conditional on the arithmetic bundle, with compiler trust
for the norm-23 finite cover. -/
theorem no_board_22_native (H : HeightInputs22) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.Rank22 :=
  no_board_22 (by decide) cover23 H

#print axioms no_board_22_native

end Squares22
