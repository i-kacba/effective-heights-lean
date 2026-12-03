import MordellPrimeReduction
import Mathlib.FieldTheory.Finite.Basic

/-! At primes congruent to two modulo three, each ordinate determines a unique
abscissa on a smooth Mordell curve. -/

namespace EffectiveHeights.RankOne

open ClearedReduction WeierstrassCurve.Affine

private theorem cube_root_exponent {p : ℕ} [Fact p.Prime] (hp : p % 3 = 2)
    (u : ZMod p) : u ^ (3 * ((2*p-1)/3)) = u := by
  have hp₂ := (Fact.out : p.Prime).two_le
  have he : 3*((2*p-1)/3) = (p-1)*2+1 := by omega
  by_cases hu : u = 0
  · rw [hu,he]
    simp
  · rw [he,pow_succ,pow_mul,ZMod.pow_card_sub_one_eq_one hu]
    simp

private theorem cube_right_inverse {p : ℕ} [Fact p.Prime] (hp : p % 3 = 2)
    (u : ZMod p) : (u ^ ((2*p-1)/3)) ^ 3 = u := by
  rw [← pow_mul,Nat.mul_comm]
  exact cube_root_exponent hp u

private theorem cube_left_inverse {p : ℕ} [Fact p.Prime] (hp : p % 3 = 2)
    (u : ZMod p) : (u ^ 3) ^ ((2*p-1)/3) = u := by
  rw [← pow_mul]
  exact cube_root_exponent hp u

private def pointEquivOrdinate {p : ℕ} [Fact p.Prime] (hp : p % 3 = 2)
    (h₂ : (2 : ZMod p) ≠ 0) (h₃ : (3 : ZMod p) ≠ 0)
    {b : ZMod p} (hb : b ≠ 0) : (shortCurve 0 b).Point ≃ Option (ZMod p) where
  toFun
    | .zero => none
    | .some _ y _ => some y
  invFun
    | none => .zero
    | some y =>
      .some ((y^2-b)^((2*p-1)/3)) y <| mordellEquation_nonsingular h₂ h₃ hb (by
        rw [equation_iff]
        simp [shortCurve,cube_right_inverse hp])
  left_inv := by
    intro P
    cases P with
    | zero => rfl
    | some x y h =>
      have he : y^2-b=x^3 := by
        have h' := h.1
        rw [equation_iff] at h'
        apply sub_eq_iff_eq_add.mpr
        simpa [shortCurve] using h'
      simp only [Point.some.injEq]
      exact ⟨by rw [he,cube_left_inverse hp], trivial⟩
  right_inv := by intro y; cases y <;> rfl

theorem mordell_point_count {p : ℕ} [Fact p.Prime] (hp : 3 < p) (h₂mod : p % 3 = 2)
    {b : ZMod p} (hb : b ≠ 0) : Nat.card (shortCurve 0 b).Point = p+1 := by
  have hcast (n : ℕ) (hn : 0 < n) (hnp : n < p) : (n : ZMod p) ≠ 0 :=
    fun h => (not_le_of_gt hnp) (Nat.le_of_dvd hn ((ZMod.natCast_eq_zero_iff _ _).mp h))
  have h₂ : (2 : ZMod p) ≠ 0 := hcast 2 (by decide) (by omega)
  have h₃ : (3 : ZMod p) ≠ 0 := hcast 3 (by decide) hp
  rw [Nat.card_congr (pointEquivOrdinate h₂mod h₂ h₃ hb),Nat.card_eq_fintype_card,
    Fintype.card_option,ZMod.card]

theorem mordell_order_dvd_large_primes {k : ℚ} (hk : k ≠ 0) (T : MordellPoint k)
    (hT : IsTorsion T) (hnz : T ≠ 0) :
    ∃ B, ∀ p > B, p.Prime → p % 3 = 2 → addOrderOf T ∣ p+1 := by
  obtain ⟨B,hB,h⟩ := mordell_order_preserved_large_primes hk T hT hnz
  refine ⟨B,?_⟩
  intro p hp hprime hmod
  letI : Fact p.Prime := ⟨hprime⟩
  obtain ⟨b,hb,Q,hQ⟩ := h p hp hprime
  rw [← hQ,← mordell_point_count (hB.trans_lt hp) hmod hb]
  exact addOrderOf_dvd_natCard Q

#print axioms mordell_point_count
#print axioms mordell_order_dvd_large_primes

end EffectiveHeights.RankOne
