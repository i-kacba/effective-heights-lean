import Mathlib.Data.Int.GCD
import Mathlib.Data.Fintype.Fin
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Integer certificate for the uniform height floor of the same owner's earlier
cube attack. The canonical/naive height comparison is a separate input. -/

namespace EffectiveHeights.RankOne.Floor

abbrev FractionCoords := ℤ × ℤ

/-- Homogeneous duplication in W = x³/(4k), followed by cancellation. The
sign of the second coordinate is irrelevant to the multiplicative height. -/
def duplicate (w : FractionCoords) : FractionCoords :=
  let (a,b) := w
  let u := a*(a-2*b)^3
  let v := b*(4*a+b)^3
  let g : ℤ := Int.gcd u v
  (u/g, v/g)

def candidates (numerator : ℤ) : List FractionCoords :=
  (List.range' 1 28).filterMap fun (n : ℕ) =>
    let denominator : ℤ := n
    if Int.gcd numerator denominator = 1 ∧
        (numerator,denominator) ∉ [(0,1),(-1,1),(2,1),(-1,4)]
    then some (numerator,denominator) else none

def fifthHeight (w : FractionCoords) : ℕ :=
  let w₅ := duplicate (duplicate (duplicate (duplicate (duplicate w))))
  max w₅.1.natAbs w₅.2.natAbs

set_option maxHeartbeats 0 in
set_option maxRecDepth 8192 in
theorem height_floor_row (n : Fin 57) :
    (candidates ((n.val : ℤ)-28)).all (fun w => decide (2^666 ≤ fifthHeight w)) = true := by
  fin_cases n <;> decide +kernel

theorem finite_height_floor {a b : ℤ} (ha : -28 ≤ a) (ha' : a ≤ 28)
    (hb : 1 ≤ b) (hb' : b ≤ 28) (hcoprime : Int.gcd a b = 1)
    (hregular : (a,b) ∉ ([(0,1),(-1,1),(2,1),(-1,4)] : List FractionCoords)) :
    2^666 ≤ fifthHeight (a,b) := by
  have hn : (a+28).toNat < 57 := by omega
  have hi : ((⟨(a+28).toNat, hn⟩ : Fin 57).val : ℤ)-28 = a := by
    change ((a+28).toNat : ℤ)-28 = a
    omega
  have hall := height_floor_row ⟨(a+28).toNat, hn⟩
  rw [hi] at hall
  have hm : (a,b) ∈ candidates a := by
    apply List.mem_filterMap.mpr
    use b.toNat
    constructor
    · refine List.mem_range'.mpr ⟨b.toNat-1, by omega, ?_⟩
      simp
      omega
    · have hcast : (b.toNat : ℤ) = b := by omega
      simp [hcast, hcoprime, hregular]
  exact of_decide_eq_true (List.all_eq_true.mp hall (a,b) hm)

/-- The only use of the numerical rounding after the fifth-iterate bound. -/
theorem height_from_fifth {g h : ℝ} (hcomp : h - 3 < 6*4^5*g)
    (hlarge : (666 : ℝ) * (692/1000) ≤ h) :
    (37/500 : ℝ) < g := by
  norm_num at hcomp hlarge ⊢
  linarith

#print axioms height_floor_row
#print axioms finite_height_floor
#print axioms height_from_fifth

end EffectiveHeights.RankOne.Floor

