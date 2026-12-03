import Mathlib.LinearAlgebra.QuadraticForm.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Quadratic heights on abelian groups and their torsion translates. -/

namespace EffectiveHeights.RankOne

variable {A : Type*} [AddCommGroup A]

/-- The parallelogram law over a real-valued target defines an integer quadratic map. -/
noncomputable def quadraticHeightOfParallelogram (q : A → ℝ)
    (h : ∀ x y, q (x+y) + q (x-y) = 2*q x + 2*q y) : QuadraticMap ℤ A ℝ := by
  have hz : q 0 = 0 := by
    have H := h 0 0
    rw [add_zero,sub_self] at H
    linarith only [H]
  have hneg (x : A) : q (-x) = q x := by
    have H := h 0 x
    rw [zero_add, zero_sub, hz] at H
    linarith only [H]
  let B := QuadraticMap.polar q
  have hj (x y z : A) : B (x+z) y + B (x-z) y = 2*B x y := by
    have H := h (x+y) z
    rw [show x+y+z=(x+z)+y by abel,show x+y-z=(x-z)+y by abel] at H
    dsimp [B, QuadraticMap.polar]
    linarith only [H,h x z]
  have hnB (x y : A) : B (-x) y = -B x y := by
    dsimp [B, QuadraticMap.polar]
    rw [hneg,show -x+y= -(x-y) by abel,hneg]
    linarith only [h x y]
  have ha (x z y : A) : B (x+z) y = B x y+B z y := by
    have H := hj z y x
    rw [add_comm z x,← neg_sub x z,hnB] at H
    linarith only [hj x y z,H]
  have hs (a : ℤ) (x y : A) : B (a • x) y = a • B x y := by
    let L : A →+ ℝ := {
      toFun := fun z => B z y
      map_zero' := by simp [B,QuadraticMap.polar,hz]
      map_add' := fun x z => ha x z y }
    exact L.map_zsmul a x
  have hd (x : A) : B x x = 2*q x := by
    have H := h x x
    rw [sub_self,hz] at H
    dsimp [B,QuadraticMap.polar]
    linarith only [H]
  have hnat (n : ℕ) (x : A) : q (n • x) = (n : ℝ)^2*q x := by
    induction n with
    | zero => simp [hz]
    | succ n ih =>
      have HB : B (n • x) x = (n : ℝ)*B x x := by
        simpa [zsmul_eq_mul] using hs (n : ℤ) x x
      rw [hd] at HB
      have H := HB
      dsimp [B,QuadraticMap.polar] at H
      rw [succ_nsmul,Nat.cast_succ]
      linear_combination H + ih
  refine QuadraticMap.ofPolar q (fun a x => ?_) ha hs
  cases a with
  | ofNat n => simpa [zsmul_eq_mul,pow_two] using hnat n x
  | negSucc n =>
    rw [negSucc_zsmul,hneg,zsmul_eq_mul]
    push_cast
    convert hnat n.succ x using 1
    push_cast
    ring

/-- Quadraticity into a torsion-free target gives height zero on torsion. -/
theorem quadratic_height_zero_of_nsmul (q : QuadraticMap ℤ A ℝ) {T : A} {n : ℕ}
    (hn : 0 < n) (hT : n • T = 0) : q T = 0 := by
  have H := q.map_smul (n : ℤ) T
  have h : (0 : ℝ) = (n : ℝ)^2 * q T := by
    simpa [hT,zsmul_eq_mul,pow_two] using H
  exact (mul_eq_zero.mp h.symm).resolve_left (by positivity)

private theorem polar_zero_of_nsmul (q : QuadraticMap ℤ A ℝ) {T : A} {n : ℕ}
    (hn : 0 < n) (hT : n • T = 0) (P : A) : QuadraticMap.polar q T P = 0 := by
  have H := q.polar_smul_left (n : ℤ) T P
  have h : (0 : ℝ) = (n : ℝ)*QuadraticMap.polar q T P := by
    simpa [hT,zsmul_eq_mul] using H
  exact (mul_eq_zero.mp h.symm).resolve_left (by positivity)

theorem quadratic_height_add_torsion (q : QuadraticMap ℤ A ℝ) {T : A} {n : ℕ}
    (hn : 0 < n) (hT : n • T = 0) (P : A) : q (P+T) = q P := by
  have H := polar_zero_of_nsmul q hn hT P
  rw [QuadraticMap.polar_comm,QuadraticMap.polar,quadratic_height_zero_of_nsmul q hn hT,sub_zero] at H
  exact sub_eq_zero.mp H

theorem quadratic_height_cyclic (q : QuadraticMap ℤ A ℝ) (G : A) (a : ℤ) {T : A} {n : ℕ}
    (hn : 0 < n) (hT : n • T = 0) : q (a • G+T) = (a : ℝ)^2*q G := by
  rw [quadratic_height_add_torsion q hn hT,q.map_smul,zsmul_eq_mul,Int.cast_mul,pow_two]

theorem quadratic_height_cyclic_pair (q : QuadraticMap ℤ A ℝ) (G : A) (a b : ℤ)
    {T U : A} {m n : ℕ} (hm : 0 < m) (hT : m • T = 0) (hn : 0 < n) (hU : n • U = 0) :
    QuadraticMap.polar q (a • G+T) (b • G+U) = 2*(a : ℝ)*b*q G := by
  simp only [q.polar_add_left,q.polar_add_right,q.polar_smul_left,q.polar_smul_right,
    polar_zero_of_nsmul q hm hT,QuadraticMap.polar_comm q _ U,polar_zero_of_nsmul q hn hU,
    smul_zero,add_zero,q.polar_self,zsmul_eq_mul]
  ring

#print axioms quadraticHeightOfParallelogram
#print axioms quadratic_height_cyclic
#print axioms quadratic_height_cyclic_pair

end EffectiveHeights.RankOne
