import MordellPrimeCount
import MordellOrderArithmetic

/-! The pointwise torsion order bound for smooth rational Mordell curves. -/

namespace EffectiveHeights.RankOne

theorem mordell_torsion_order_dvd_six {k : ℚ} (hk : k ≠ 0) (T : MordellPoint k)
    (hT : IsTorsion T) : addOrderOf T ∣ 6 := by
  by_cases hz : T = 0
  · subst T; simp
  let n := addOrderOf T
  have hn : n ≠ 0 := by
    obtain ⟨m,hm,hmT⟩ := hT
    exact (Nat.pos_of_dvd_of_pos (addOrderOf_dvd_iff_nsmul_eq_zero.mpr hmT) hm).ne'
  obtain ⟨B,hB⟩ := mordell_order_dvd_large_primes hk T hT hz
  exact dvd_six_of_dvd_prime_add_one hn hB

theorem mordell_six_nsmul_torsion {k : ℚ} (hk : k ≠ 0) {T : MordellPoint k}
    (hT : IsTorsion T) : (6 : ℕ) • T = 0 :=
  addOrderOf_dvd_iff_nsmul_eq_zero.mp (mordell_torsion_order_dvd_six hk T hT)

#print axioms mordell_torsion_order_dvd_six
#print axioms mordell_six_nsmul_torsion

end EffectiveHeights.RankOne
