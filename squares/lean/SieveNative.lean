import Sieve

namespace Squares22

/-- This evaluation trusts the compiler. `cover_of_empty` supplies the
kernel-checked implication from its result to the cover statement. -/
theorem run23_empty : run 23 primeStages = [] := by native_decide

theorem cover23 : Cover 23 := cover_of_empty run23_empty

#print axioms run23_empty
#print axioms cover23

end Squares22
