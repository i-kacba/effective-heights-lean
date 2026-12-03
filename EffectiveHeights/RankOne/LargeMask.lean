import EffectiveHeights.RankOne.SieveCertificates
import EffectiveHeights.RankOne.ClearedReduction

/-! Interpretation of sieve bits and their derivation from cleared traces. -/

namespace EffectiveHeights.RankOne.Sieve

open ClearedReduction

/-- Check the saved mask directly against the signed ordinate test. A
missing mask is allowed since the sieve ignores it. -/
def directMaskRowMatches (order : ℕ) (stage : PackedStage) (r : ℕ) : Bool :=
  match stage.2[r]?.join with
  | none => true
  | some bits => bits == mask order stage.1 (ordinateTable order stage.1 r)

/-- The mask of part of the ordered case list. The first entry is the
least significant bit. -/
def maskFor (order p : ℕ) (ys : Ordinates) (keys : List OffsetWord) : ℕ :=
  keys.reverse.foldl (fun b key => 2*b + if allows order p ys key then 1 else 0) 0

private theorem maskFor_append (order p : ℕ) (ys : Ordinates)
    (xs zs : List OffsetWord) :
    maskFor order p ys (xs++zs) =
      maskFor order p ys xs + 2^xs.length * maskFor order p ys zs := by
  simp only [maskFor,List.foldl_reverse]
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.cons_append,List.foldr_cons,List.length_cons,Nat.pow_succ,ih]
    ring

/-- The arithmetic of concatenating two mask pieces. -/
theorem maskFor_of_parts {order p b split : ℕ} {ys : Ordinates} {xs : List OffsetWord}
    (hs : split ≤ xs.length)
    (hlo : maskFor order p ys (xs.take split) = b % 2^split)
    (hhi : maskFor order p ys (xs.drop split) = b / 2^split) :
    maskFor order p ys xs = b := by
  calc
    maskFor order p ys xs =
        maskFor order p ys (xs.take split ++ xs.drop split) := by rw [List.take_append_drop]
    _ = b % 2^split + 2^split * (b / 2^split) := by
      rw [maskFor_append,List.length_take,min_eq_left hs,hlo,hhi]
    _ = b := Nat.mod_add_div b _

/-- Check the low and high parts separately. Their concatenation gives the
full saved mask with the original ordering and length. -/
theorem direct_mask_row_from_parts {order : ℕ} {stage : PackedStage} {r b split : ℕ}
    (hrow : stage.2[r]?.join = some b) (hs : split ≤ (cases order).length)
    (hlo : maskFor order stage.1 (ordinateTable order stage.1 r) ((cases order).take split) =
      b % 2^split)
    (hhi : maskFor order stage.1 (ordinateTable order stage.1 r) ((cases order).drop split) =
      b / 2^split) : directMaskRowMatches order stage r = true := by
  simp only [directMaskRowMatches,hrow,beq_iff_eq]
  exact (maskFor_of_parts hs hlo hhi).symm

private theorem testBit_fold {α : Type*} (f : α → Bool) (xs : List α)
    {i : ℕ} {a : α} (ha : xs[i]? = some a) :
    (xs.reverse.foldl (fun b x => 2*b + if f x then 1 else 0) 0).testBit i = f a := by
  rw [List.foldl_reverse]
  induction xs generalizing i with
  | nil => simp at ha
  | cons x xs ih =>
    rw [List.foldr_cons]
    have hbit : (if f x then 1 else 0) < 2 ^ 1 := by cases f x <;> decide
    change ((2^1)*_ + (if f x then 1 else 0)).testBit i = _
    rw [Nat.testBit_two_pow_mul_add _ hbit]
    cases i with
    | zero =>
      have he : x = a := Option.some.inj ha
      subst x
      cases f a <;> simp
    | succ i =>
      simpa using ih (i := i) ha

theorem direct_mask_bit {order r bits i : ℕ} {stage : PackedStage} {key : OffsetWord}
    (hrow : stage.2[r]?.join = some bits)
    (hcheck : directMaskRowMatches order stage r = true)
    (hkey : (cases order)[i]? = some key) :
    bits.testBit i = allows order stage.1 (ordinateTable order stage.1 r) key := by
  simp only [directMaskRowMatches,hrow,beq_iff_eq] at hcheck
  rw [hcheck]
  exact testBit_fold _ _ hkey

private def affineOrdinate (y : ℤ) : Option ℤ := if y = -1 then none else some y

def chosenOrdinates (order p : ℕ) (ys : Array ℤ) (key : OffsetWord) : Fin 3 → Option ℤ :=
  ![affineOrdinate (shiftedY order p ys key.1), affineOrdinate (shiftedY order p ys key.2.1),
    affineOrdinate (shiftedY order p ys key.2.2)]

/-- A cleared rational packet relation implies the modular ordinate test
once the selected affine ordinates are known to specialize. -/
theorem allows_of_specialization {p : ℕ} [Fact p.Prime] (order : ℕ)
    (kmod : ℤ) (ys : Array ℤ) (key : OffsetWord) (k : Fraction) (y : Fin 3 → ℚ)
    (hk : (k.den : ZMod p) ≠ 0) (hkm : (k.val : ZMod p) = (kmod : ZMod p))
    (hrow : SelectedOrdinatesSpecialize p y (chosenOrdinates order p ys key))
    (htrace : y 0*y 1+y 0*y 2+y 1*y 2+k.val = 0) :
    allows order p (some (kmod,ys)) key = true := by
  have H := retains_of_specialization k kmod hk hkm y _ hrow htrace
  let a := shiftedY order p ys key.1
  let b := shiftedY order p ys key.2.1
  let c := shiftedY order p ys key.2.2
  change retains p kmod ![affineOrdinate a,affineOrdinate b,affineOrdinate c] at H
  change (a == -1 || b == -1 || c == -1 || (a*b+a*c+b*c+kmod) % (p : ℤ) == 0) = true
  by_cases ha : a = -1 <;> by_cases hb : b = -1 <;> by_cases hc : c = -1 <;>
    simp [retains,affineOrdinate,ha,hb,hc] at H ⊢
  exact H

theorem cases_two_count : (cases 2).length = 2051 := by decide +kernel
theorem cases_three_count : (cases 3).length = 7618 := by decide +kernel

theorem two_good_primes :
    packedTwo.toList.all (fun s => decide (3 < s.1 ∧ s.1.Prime)) = true := by decide +kernel
theorem three_good_primes :
    packedThree.toList.all (fun s => decide (3 < s.1 ∧ s.1.Prime)) = true := by decide +kernel

/-- Mask soundness needed for this proof. A row is checked directly against the
arithmetic predicate. An absent row makes no claim. -/
def MaskChecks (order : ℕ) (stages : Array PackedStage) : Prop :=
  ∀ stage ∈ stages.toList, ∀ r b, stage.2[r]?.join = some b →
    directMaskRowMatches order stage r = true

#print axioms direct_mask_row_from_parts
#print axioms direct_mask_bit
#print axioms allows_of_specialization

end EffectiveHeights.RankOne.Sieve
