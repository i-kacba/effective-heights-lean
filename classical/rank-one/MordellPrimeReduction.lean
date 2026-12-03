import RankOneCore
import InfinityReduction
import Mathlib.Algebra.Field.ZMod
import Mathlib.GroupTheory.OrderOfElement

/-! A finite rational cyclic group preserves its order at every sufficiently
large prime. The bound only needs to cover the denominators of its points. -/

namespace EffectiveHeights.RankOne

open ClearedReduction WeierstrassCurve.Affine

theorem mordellEquation_nonsingular {F : Type*} [Field F] {b x y : F}
    (h₂ : (2 : F) ≠ 0) (h₃ : (3 : F) ≠ 0) (hb : b ≠ 0)
    (h : (shortCurve 0 b).Equation x y) : (shortCurve 0 b).Nonsingular x y := by
  rw [nonsingular_iff']
  refine ⟨h,?_⟩
  simp only [shortCurve,zero_mul,mul_zero,zero_add,add_zero,zero_sub,neg_ne_zero]
  by_cases hx : x = 0
  · right
    apply mul_ne_zero h₂
    intro hy
    apply hb
    simp [equation_iff,shortCurve,hx,hy] at h
    exact h.symm
  · exact Or.inl (mul_ne_zero h₃ (pow_ne_zero _ hx))

private theorem natCast_ne_zero_of_lt {p n : ℕ} (h₀ : 0 < n) (hp : n < p) :
    (n : ZMod p) ≠ 0 := by
  intro h
  exact (not_le_of_gt hp) (Nat.le_of_dvd h₀ ((ZMod.natCast_eq_zero_iff _ _).mp h))

private theorem intCast_ne_zero_of_natAbs_lt {p : ℕ} {a : ℤ} (ha : a ≠ 0)
    (hp : a.natAbs < p) : (a : ZMod p) ≠ 0 := by
  intro h
  obtain ⟨c,hc⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp h
  have hd : p ∣ a.natAbs := ⟨c.natAbs,by rw [hc,Int.natAbs_mul,Int.natAbs_natCast]⟩
  exact (not_le_of_gt hp) (Nat.le_of_dvd (Int.natAbs_pos.mpr ha) hd)

private def pointDenBound {k : ℚ} : MordellPoint k → ℕ
  | .zero => 0
  | .some x y _ => max x.den y.den

private theorem multiplesDenBound {k : ℚ} (P : MordellPoint k) (n : ℕ) :
    ∃ B, ∀ i < n, pointDenBound (i • P) ≤ B := by
  induction n with
  | zero => exact ⟨0,by simp⟩
  | succ n ih =>
    obtain ⟨B,hB⟩ := ih
    refine ⟨max B (pointDenBound (n • P)),?_⟩
    intro i hi
    by_cases h : i = n
    · subst i
      exact le_max_right _ _
    · exact (hB i (by omega)).trans (le_max_left _ _)

private theorem affineReduction_at_large_prime {p : ℕ} [Fact p.Prime] (hp : 3 < p)
    {k : ℚ} {b : ZMod p} (hb : b ≠ 0) (hkb : HasResidue k b) {P : MordellPoint k}
    (hP : pointDenBound P < p) : ∃ Q : (shortCurve 0 b).Point, AffineResidue P Q := by
  cases P with
  | zero => exact ⟨.zero,trivial⟩
  | some x y h =>
    have H₀ : HasResidue (0 : ℚ) (0 : ZMod p) := by simpa using residue_int (ZMod p) 0
    have Hx := hasResidue_num_den (F := ZMod p) x
      (natCast_ne_zero_of_lt x.den_pos ((le_max_left _ _).trans_lt hP))
    have Hy := hasResidue_num_den (F := ZMod p) y
      (natCast_ne_zero_of_lt y.den_pos ((le_max_right _ _).trans_lt hP))
    have hd := shortEquationSpecializes H₀ hkb Hx Hy h.1
    have h₂ : (2 : ZMod p) ≠ 0 := by
      exact natCast_ne_zero_of_lt (by decide : 0 < 2) (by omega : 2 < p)
    have h₃ : (3 : ZMod p) ≠ 0 := by
      exact natCast_ne_zero_of_lt (by decide : 0 < 3) hp
    exact ⟨.some _ _ (mordellEquation_nonsingular h₂ h₃ hb hd),Hx,Hy⟩

private theorem pointResidue_zero_iff_of_affine {F : Type*} [Field F] {a b : ℚ} {a' b' : F}
    {P : (shortCurve a b).Point} {Q R : (shortCurve a' b').Point}
    (h : AffineResidue P Q) (hr : PointResidue P R) : P = 0 ↔ R = 0 := by
  constructor
  · rintro rfl
    rcases hr with ha | hs
    · cases R
      · rfl
      · exact ha.elim
    · exact hs.1
  · intro hz
    subst R
    cases P with
    | zero => rfl
    | some x y hP =>
      cases Q with
      | zero => exact h.elim
      | some u v hQ =>
        rcases hr with ha | hs
        · exact ha.elim
        · obtain ⟨hy,_,hInv⟩ := hs.2
          have hOne := h.2.times hInv
          rw [mul_one_div_cancel hy,mul_zero] at hOne
          have h₁ : HasResidue (1 : ℚ) (1 : F) := by simpa using residue_int F 1
          exact (zero_ne_one (hOne.unique h₁)).elim

/-- Sufficiently large good primes preserve the order of the specified rational
torsion point. Only its finite cyclic group is reduced. -/
theorem mordell_order_preserved_large_primes {k : ℚ} (hk : k ≠ 0) (T : MordellPoint k)
    (hT : IsTorsion T) (hnz : T ≠ 0) :
    ∃ B : ℕ, 3 ≤ B ∧ ∀ (p : ℕ), B < p → ∀ hprime : p.Prime,
      let : Fact p.Prime := ⟨hprime⟩
      ∃ (b : ZMod p), b ≠ 0 ∧
        ∃ Q : (shortCurve 0 b).Point, addOrderOf Q = addOrderOf T := by
  let n := addOrderOf T
  have hn : 0 < n := by
    obtain ⟨m,hm,hmT⟩ := hT
    exact Nat.pos_of_dvd_of_pos (addOrderOf_dvd_iff_nsmul_eq_zero.mpr hmT) hm
  have hn₁ : 1 < n := by
    by_contra! h
    have he : addOrderOf T = 1 := by change n = 1; omega
    have H := addOrderOf_nsmul_eq_zero T
    rw [he,one_nsmul] at H
    exact hnz H
  obtain ⟨B,hB⟩ := multiplesDenBound T n
  refine ⟨B+k.den+k.num.natAbs+3,by omega,?_⟩
  intro p hp hprime
  let : Fact p.Prime := ⟨hprime⟩
  let b : ZMod p := (k.num : ZMod p)/k.den
  have hd := natCast_ne_zero_of_lt (p := p) k.den_pos (by omega)
  have hknum : k.num ≠ 0 := by
    intro h
    exact hk (by simpa [h] using (Rat.num_div_den k).symm)
  have hb : b ≠ 0 := div_ne_zero (intCast_ne_zero_of_natAbs_lt hknum (by omega)) hd
  have hkb : HasResidue k b := hasResidue_num_den k hd
  have hP (i : ℕ) (hi : i < n) :
      ∃ Q : (shortCurve 0 b).Point, AffineResidue (i • T) Q :=
    affineReduction_at_large_prime (p := p) (by omega) hb hkb ((hB i hi).trans_lt (by omega))
  obtain ⟨Q,hQ⟩ := hP 1 hn₁
  rw [one_nsmul] at hQ
  have hQ₀ : Q ≠ 0 := by
    intro he
    exact hnz ((pointResidue_zero_iff_of_affine hQ (Or.inl hQ)).mpr he)
  have h₀ : HasResidue (0 : ℚ) (0 : ZMod p) := by simpa using residue_int (ZMod p) 0
  have hI := infinityInputAddition_of_anchor h₀ hkb hQ hQ₀
  have hM (i : ℕ) := pointResidue_nsmul h₀ hI (Or.inl hQ) i
  have hnQ : n • Q = 0 := by
    have h := hM n
    change PointResidue (addOrderOf T • T) (n • Q) at h
    rw [addOrderOf_nsmul_eq_zero T] at h
    have hzero : AffineResidue (0 : (shortCurve 0 k).Point) (0 : (shortCurve 0 b).Point) := trivial
    exact (pointResidue_zero_iff_of_affine hzero h).mp rfl
  refine ⟨b,hb,Q,Nat.dvd_antisymm (addOrderOf_dvd_iff_nsmul_eq_zero.mpr hnQ) ?_⟩
  have hm : 0 < addOrderOf Q :=
    Nat.pos_of_dvd_of_pos (addOrderOf_dvd_iff_nsmul_eq_zero.mpr hnQ) hn
  by_contra hdvd
  have hle : addOrderOf Q ≤ n :=
    Nat.le_of_dvd hn (addOrderOf_dvd_iff_nsmul_eq_zero.mpr hnQ)
  have hlt : addOrderOf Q < n := lt_of_le_of_ne hle (fun he => hdvd (by rw [he]))
  obtain ⟨R,hR⟩ := hP (addOrderOf Q) hlt
  have hz : addOrderOf Q • T = 0 :=
    (pointResidue_zero_iff_of_affine hR (hM (addOrderOf Q))).mpr (addOrderOf_nsmul_eq_zero Q)
  exact hdvd (addOrderOf_dvd_iff_nsmul_eq_zero.mpr hz)

#print axioms mordell_order_preserved_large_primes

end EffectiveHeights.RankOne
