module

public import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

@[expose] public section

namespace EffectiveHeights.ProgrammeA

def crossingCubic {R : Type*} [CommRing R] (U T : R) : R := U ^ 3 - 3 * U * T ^ 2 + T ^ 3

def crossingHessian {R : Type*} [CommRing R] (U T : R) : R := U ^ 2 - U * T + T ^ 2

def crossingCovariant {R : Type*} [CommRing R] (U T : R) : R :=
  U ^ 3 - 6 * U ^ 2 * T + 3 * U * T ^ 2 + T ^ 3

theorem crossing_covariant_identity {R : Type*} [CommRing R] (U T : R) :
    crossingCovariant U T ^ 2 + 3 * crossingCubic U T ^ 2 = 4 * crossingHessian U T ^ 3 := by
  unfold crossingCovariant crossingCubic crossingHessian
  ring

private theorem factor_mod_two : ∀ a b : ZMod 2,
    a ^ 3 + 3 * a ^ 2 * b - 6 * a * b ^ 2 + b ^ 3 = 0 → a = 0 ∧ b = 0 := by
  decide

/-- The remaining cubic factor has no rational root. After clearing
denominators it forces both the numerator and denominator to be even. -/
theorem crossing_remaining_factor (s : ℚ) : s ^ 3 + 3 * s ^ 2 - 6 * s + 1 ≠ 0 := by
  intro h
  let n := s.num
  let d := s.den
  have hd : (d : ℚ) ≠ 0 := by exact_mod_cast s.den_ne_zero
  have hs : (n : ℚ) / (d : ℚ) = s := s.num_div_den
  rw [← hs] at h
  field_simp [hd] at h
  have hz : n ^ 3 + 3 * n ^ 2 * (d : ℤ) - 6 * n * (d : ℤ) ^ 2 + (d : ℤ) ^ 3 = 0 := by
    exact_mod_cast (show (n : ℚ) ^ 3 + 3 * (n : ℚ) ^ 2 * d -
      6 * (n : ℚ) * (d : ℚ) ^ 2 + (d : ℚ) ^ 3 = 0 by linear_combination h)
  have hm := congrArg (Int.castRingHom (ZMod 2)) hz
  simp only [map_add, map_sub, map_pow, map_mul, map_ofNat, map_natCast, map_zero] at hm
  obtain ⟨hn, hd'⟩ := factor_mod_two (n : ZMod 2) (d : ZMod 2) hm
  have hn' : 2 ∣ n.natAbs := by
    have h := (ZMod.intCast_zmod_eq_zero_iff_dvd n 2).mp hn
    simpa using Int.natAbs_dvd_natAbs.mpr h
  have hg := Nat.dvd_gcd hn' ((ZMod.natCast_eq_zero_iff d 2).mp hd')
  have hc : Nat.gcd n.natAbs d = 1 := s.reduced
  rw [hc] at hg
  norm_num at hg

end EffectiveHeights.ProgrammeA
