module

public import Mathlib.Data.Real.Basic
public import Mathlib.Data.Int.GCD
import Mathlib.Algebra.GCDMonoid.Nat
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

@[expose] public section

namespace EffectiveHeights.Squares22

/- The duplication polynomials and coprimality proof are taken from
EffectiveHeights/Squares.lean and EffectiveHeights/SquaresDuplication.lean.
This standalone module provides the same algebra to module-system files. -/

def doublingNumerator {R : Type*} [CommRing R] (A B : R) : R := (A ^ 2 + B ^ 2) ^ 2

def doublingDenominator {R : Type*} [CommRing R] (A B : R) : R := 4 * A * B * (A ^ 2 - B ^ 2)

theorem doubling_sup_norm (A B : ℝ) :
    max |doublingNumerator A B| |doublingDenominator A B| = doublingNumerator A B := by
  rw [abs_of_nonneg (sq_nonneg _), max_eq_left_iff]
  apply abs_le.mpr
  unfold doublingNumerator doublingDenominator
  constructor
  · nlinarith only [sq_nonneg (A ^ 2 + 2 * A * B - B ^ 2)]
  · nlinarith only [sq_nonneg (A ^ 2 - 2 * A * B - B ^ 2)]

private theorem odd_coprime_two {L : ℤ} (h : Odd L) : IsCoprime L 2 := by
  obtain ⟨k, hk⟩ := h
  refine ⟨1, -k, ?_⟩
  rw [hk]
  ring

private theorem reduced_form_coprime {A B k L : ℤ} (hab : IsCoprime A B)
    (ho : Odd L) (hs : A ^ 2 + B ^ 2 = k * L) :
    IsCoprime (L ^ 2) (A * B * (A ^ 2 - B ^ 2)) := by
  have hSA : IsCoprime (A ^ 2 + B ^ 2) A := by
    rw [show A ^ 2 + B ^ 2 = B * B + A * A by ring]
    exact (hab.symm.mul_left hab.symm).add_mul_left_left A
  have hSB : IsCoprime (A ^ 2 + B ^ 2) B := by
    rw [show A ^ 2 + B ^ 2 = A * A + B * B by ring]
    exact (hab.mul_left hab).add_mul_left_left B
  have hLd : L ∣ A ^ 2 + B ^ 2 := ⟨k, by rw [hs, mul_comm]⟩
  have hLA := hSA.of_isCoprime_of_dvd_left hLd
  have hLB := hSB.of_isCoprime_of_dvd_left hLd
  have hT : IsCoprime L (A ^ 2 - B ^ 2) := by
    have h := (odd_coprime_two ho).mul_right (hLB.mul_right hLB)
    rw [show (2 : ℤ) * (B * B) = -(A ^ 2 - B ^ 2) + L * k by linear_combination hs] at h
    exact (IsCoprime.neg_right_iff _ _).mp (IsCoprime.of_add_mul_left_right h)
  have hprod := (hLA.mul_right hLB).mul_right hT
  simpa only [pow_two] using hprod.mul_left hprod

private theorem doubling_mixed_parity {A B : ℤ} (hab : IsCoprime A B) (ho : Odd (A ^ 2 + B ^ 2)) :
    Int.gcd (doublingNumerator A B) (doublingDenominator A B) = 1 ∧
      Odd (doublingNumerator A B) ∧ Even (doublingDenominator A B) := by
  have h := reduced_form_coprime hab ho (one_mul (A ^ 2 + B ^ 2)).symm
  have h₂ := odd_coprime_two ho
  have h₂₂ : IsCoprime ((A ^ 2 + B ^ 2) ^ 2) (4 : ℤ) := by
    have h' := (h₂.mul_left h₂).mul_right (h₂.mul_left h₂)
    simpa [pow_two] using h'
  have h' : IsCoprime (doublingNumerator A B) (doublingDenominator A B) := by
    unfold doublingNumerator doublingDenominator
    simpa only [mul_assoc] using h₂₂.mul_right h
  refine ⟨Int.isCoprime_iff_gcd_eq_one.mp h', ho.pow, even_iff_two_dvd.mpr ?_⟩
  exact ⟨2 * A * B * (A ^ 2 - B ^ 2), by unfold doublingDenominator; ring⟩

private theorem doubling_both_odd {A B : ℤ} (ha : Odd A) (hb : Odd B) (hab : IsCoprime A B) :
    Int.gcd (doublingNumerator A B) (doublingDenominator A B) = 4 ∧
      Odd (doublingNumerator A B / 4) ∧ Even (doublingDenominator A B / 4) := by
  obtain ⟨a, ha'⟩ := ha
  obtain ⟨b, hb'⟩ := hb
  let L := 2 * (a ^ 2 + a + b ^ 2 + b) + 1
  have ho : Odd L := ⟨_, rfl⟩
  have hs : A ^ 2 + B ^ 2 = 2 * L := by rw [ha', hb']; unfold L; ring
  have hN : doublingNumerator A B = 4 * L ^ 2 := by unfold doublingNumerator; rw [hs]; ring
  let T := A * B * (A ^ 2 - B ^ 2)
  have hD : doublingDenominator A B = 4 * T := by unfold doublingDenominator T; ring
  have hcop := Int.isCoprime_iff_gcd_eq_one.mp (reduced_form_coprime hab ho hs)
  rw [hN, hD, Int.mul_ediv_cancel_left _ (by decide : (4 : ℤ) ≠ 0),
    Int.mul_ediv_cancel_left _ (by decide : (4 : ℤ) ≠ 0)]
  have hG : (Int.gcd (4 * L ^ 2) (4 * T) : ℤ) = 4 := by
    rw [Int.coe_gcd, gcd_mul_left, ← Int.coe_gcd, hcop]
    norm_num [Int.normalize_of_nonneg]
  refine ⟨by exact_mod_cast hG, ho.pow, ?_⟩
  apply even_iff_two_dvd.mpr
  refine ⟨2 * A * B * (a ^ 2 + a - b ^ 2 - b), ?_⟩
  unfold T
  rw [ha', hb']
  ring

/-- The gcd of the two duplication forms on coprime integers is 4 when both are
odd and 1 otherwise. The reduced numerator is odd and the denominator even. -/
theorem doubling_gcd_and_parity (A B : ℤ) (hab : Int.gcd A B = 1) :
    let g := Int.gcd (doublingNumerator A B) (doublingDenominator A B)
    g = (if Odd A ∧ Odd B then 4 else 1) ∧
      Odd (doublingNumerator A B / g) ∧ Even (doublingDenominator A B / g) := by
  have hc := Int.isCoprime_iff_gcd_eq_one.mpr hab
  by_cases ho : Odd A ∧ Odd B
  · obtain ⟨h, hn, hd⟩ := doubling_both_odd ho.1 ho.2 hc
    simp [h, ho, hn, hd]
  · have hs : Odd (A ^ 2 + B ^ 2) := by
      rcases Int.even_or_odd A with ha | ha <;> rcases Int.even_or_odd B with hb | hb
      · have hu := hc.isUnit_of_dvd' (even_iff_two_dvd.mp ha) (even_iff_two_dvd.mp hb)
        norm_num [Int.isUnit_iff] at hu
      · exact (ha.pow_of_ne_zero (by decide)).add_odd hb.pow
      · exact ha.pow.add_even (hb.pow_of_ne_zero (by decide))
      · exact (ho ⟨ha, hb⟩).elim
    obtain ⟨h, hn, hd⟩ := doubling_mixed_parity hc hs
    simp [h, ho, hn, hd]

end EffectiveHeights.Squares22
