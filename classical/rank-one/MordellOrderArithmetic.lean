module

public import Mathlib.Data.Nat.Prime.Defs
import Mathlib.NumberTheory.LSeries.PrimesInAP
import Mathlib.Data.Nat.Factorization.Basic

/-! Dirichlet's theorem in three progressions bounds a common divisor of
`p + 1` for the large primes congruent to two modulo three. -/

namespace EffectiveHeights.RankOne

private theorem primeCoprime {a b : ℕ} (ha : a.Prime) (hb : b.Prime) (hne : a ≠ b) :
    a.Coprime b :=
  (ha.coprime_iff_not_dvd).mpr (fun h => hne ((Nat.dvd_prime hb).mp h |>.resolve_left ha.ne_one))

public theorem dvd_six_of_dvd_prime_add_one {n B : ℕ} (hn : n ≠ 0)
    (hB : ∀ p > B, p.Prime → p % 3 = 2 → n ∣ p+1) : n ∣ 6 := by
  have h₂ : ¬ 4 ∣ n := by
    obtain ⟨p,hp,hpp,hm⟩ := Nat.forall_exists_prime_gt_and_modEq B
      (by decide : 12 ≠ 0) (by decide : Nat.Coprime 5 12)
    change p % 12 = 5 at hm
    intro h
    have H := Nat.mod_eq_zero_of_dvd (h.trans (hB p hp hpp (by omega)))
    omega
  have h₃ : ¬ 9 ∣ n := by
    obtain ⟨p,hp,hpp,hm⟩ := Nat.forall_exists_prime_gt_and_modEq B
      (by decide : 9 ≠ 0) (by decide : Nat.Coprime 5 9)
    change p % 9 = 5 at hm
    intro h
    have H := Nat.mod_eq_zero_of_dvd (h.trans (hB p hp hpp (by omega)))
    omega
  have hother (l : ℕ) (hl : l.Prime) (h2 : l ≠ 2) (h3 : l ≠ 3) : ¬ l ∣ n := by
    have hl₁ := hl.one_lt
    let a := Nat.chineseRemainder (primeCoprime (by decide : Nat.Prime 3) hl h3.symm) 2 1
    have hmod₃ : a.val % 3 = 2 := a.prop.1
    have hmodl : a.val % l = 1 := by
      have hm := a.prop.2
      change a.val % l = 1 % l at hm
      rwa [Nat.mod_eq_of_lt hl₁] at hm
    have hc₃ : a.val.Coprime 3 := by
      apply Nat.coprime_of_mul_modEq_one 2
      change (a.val*2)%3 = 1%3
      rw [Nat.mul_mod,hmod₃]
    have hcl : a.val.Coprime l := by
      exact Nat.coprime_of_mul_modEq_one 1 (by simpa only [mul_one] using a.prop.2)
    obtain ⟨p,hp,hpp,hm⟩ := Nat.forall_exists_prime_gt_and_modEq B
      (mul_ne_zero (by decide : (3 : ℕ) ≠ 0) hl.ne_zero) (hc₃.mul_right hcl)
    have hmodp₃ := hm.of_dvd (show 3 ∣ 3*l from dvd_mul_right _ _)
    have hmodpl := hm.of_dvd (show l ∣ 3*l from dvd_mul_left _ _)
    change p % 3 = a.val % 3 at hmodp₃
    change p % l = a.val % l at hmodpl
    rw [hmod₃] at hmodp₃
    rw [hmodl] at hmodpl
    intro h
    have hsmall : 2 < l := by have := hl.two_le; omega
    have H := Nat.mod_eq_zero_of_dvd (h.trans (hB p hp hpp hmodp₃))
    rw [Nat.add_mod,hmodpl,Nat.mod_eq_of_lt hl₁,Nat.mod_eq_of_lt hsmall] at H
    omega
  apply (Nat.factorization_le_iff_dvd hn (by decide : (6 : ℕ) ≠ 0)).mp
  intro l
  by_cases hl : l.Prime
  · rcases eq_or_ne l 2 with rfl | h2
    · have h : n.factorization 2 < 2 := by
        by_contra! hh
        exact h₂ ((Nat.Prime.pow_dvd_iff_le_factorization (by decide : Nat.Prime 2) hn).mpr hh)
      have h6 : (6 : ℕ).factorization 2 = 1 := by
        rw [show (6 : ℕ) = 2*3 by decide, Nat.factorization_mul (by decide) (by decide)]
        simp [Nat.Prime.factorization (show Nat.Prime 2 by decide),
          Nat.Prime.factorization (show Nat.Prime 3 by decide)]
      omega
    · rcases eq_or_ne l 3 with rfl | h3
      · have h : n.factorization 3 < 2 := by
          by_contra! hh
          exact h₃ ((Nat.Prime.pow_dvd_iff_le_factorization (by decide : Nat.Prime 3) hn).mpr hh)
        have h6 : (6 : ℕ).factorization 3 = 1 := by
          rw [show (6 : ℕ) = 2*3 by decide, Nat.factorization_mul (by decide) (by decide)]
          simp [Nat.Prime.factorization (show Nat.Prime 2 by decide),
            Nat.Prime.factorization (show Nat.Prime 3 by decide)]
        omega
      · rw [Nat.factorization_eq_zero_of_not_dvd (hother l hl h2 h3)]
        exact Nat.zero_le _
  · rw [Nat.factorization_eq_zero_of_not_prime _ hl]
    exact Nat.zero_le _


#print axioms dvd_six_of_dvd_prime_add_one

end EffectiveHeights.RankOne
