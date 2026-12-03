import Mathlib.Data.Int.GCD
import Mathlib.Data.Real.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Squares22

def offset (i : Fin 3) : ℤ := (i.val : ℤ) - 1

def middle (m S : ℤ) (i : Fin 3) : ℤ := m + offset i * S

def cell (m D S : ℤ) (i j : Fin 3) : ℤ := middle m S i + offset j * D

def content (m D S : ℤ) (i : Fin 3) : ℕ := Int.gcd (middle m S i) D

def Primitive (m D S : ℤ) : Prop := Int.gcd m (Int.gcd D S : ℤ) = 1

/-- An oriented board of positive squares. Primitivity is a separate predicate. -/
structure Board where
  e : ℤ
  D : ℤ
  S : ℤ
  center_pos : 0 < e
  stepD_pos : 0 < D
  stepS_pos : 0 < S
  steps_lt : D + S < e ^ 2
  root : Fin 3 → Fin 3 → ℤ
  root_pos : ∀ i j, 0 < root i j
  square_eq : ∀ i j, root i j ^ 2 = cell (e ^ 2) D S i j
  distinct : Function.Injective (fun ij : Fin 3 × Fin 3 => cell (e ^ 2) D S ij.1 ij.2)

def Board.m (B : Board) : ℤ := B.e ^ 2

theorem primitive_dvd {m D S : ℤ} (h : Primitive m D S) (n : ℕ)
    (hm : (n : ℤ) ∣ m) (hD : (n : ℤ) ∣ D) (hS : (n : ℤ) ∣ S) : n = 1 := by
  apply Nat.dvd_one.mp
  rw [← h]
  exact Int.dvd_gcd hm (Int.ofNat_dvd.mpr (Int.dvd_gcd hD hS))

theorem crossing_content {m D S : ℤ} (h : Primitive m D S) (i j : Fin 3) :
    Nat.Coprime (content m D S i) (content m S D j) ∧
      ((content m D S i * content m S D j : ℕ) : ℤ) ∣ cell m D S i j := by
  have hD : ((content m D S i : ℕ) : ℤ) ∣ D := Int.gcd_dvd_right ..
  have hS : ((content m S D j : ℕ) : ℤ) ∣ S := Int.gcd_dvd_right ..
  have hi : ((content m D S i : ℕ) : ℤ) ∣ cell m D S i j :=
    dvd_add (Int.gcd_dvd_left ..) (dvd_mul_of_dvd_right hD _)
  have hj : ((content m S D j : ℕ) : ℤ) ∣ cell m D S i j := by
    rw [show cell m D S i j = middle m D j + offset i * S by unfold cell middle; ring]
    exact dvd_add (Int.gcd_dvd_left ..) (dvd_mul_of_dvd_right hS _)
  let n := Nat.gcd (content m D S i) (content m S D j)
  have hni : (n : ℤ) ∣ (content m D S i : ℤ) := Int.ofNat_dvd.mpr (Nat.gcd_dvd_left ..)
  have hnj : (n : ℤ) ∣ (content m S D j : ℤ) := Int.ofNat_dvd.mpr (Nat.gcd_dvd_right ..)
  have hnD := dvd_trans hni hD
  have hnS := dvd_trans hnj hS
  have hnm : (n : ℤ) ∣ m := by
    have H := dvd_sub (dvd_sub (dvd_trans hni hi) (dvd_mul_of_dvd_right hnD (offset j)))
      (dvd_mul_of_dvd_right hnS (offset i))
    simpa [cell, middle] using H
  have hn : n = 1 := primitive_dvd h n hnm hnD hnS
  have hc : IsCoprime (content m D S i : ℤ) (content m S D j : ℤ) := by
    apply Int.isCoprime_iff_gcd_eq_one.mpr
    simpa [n] using hn
  refine ⟨hn, ?_⟩
  push_cast
  exact hc.mul_dvd hi hj

theorem crossing_product {m D S : ℤ} (hD : 0 < D) (hS : 0 < S) (hm : D + S < m)
    (i j : Fin 3) : 2 * middle m S i * middle m D j > m * cell m D S i j := by
  have hgrid : 0 < cell m D S i j := by
    fin_cases i <;> fin_cases j <;> norm_num [cell, middle, offset] <;> omega
  have hpositive (h : 0 ≤ offset i * offset j) :
      2 * middle m S i * middle m D j > m * cell m D S i j := by
    have hprod := mul_nonneg (mul_nonneg h (le_of_lt hS)) (le_of_lt hD)
    have hmc := mul_pos (show 0 < m by omega) hgrid
    simp only [cell, middle] at hmc ⊢
    nlinarith only [hprod, hmc]
  fin_cases i <;> fin_cases j
  all_goals first | exact hpositive (by decide) | skip
  all_goals norm_num [cell, middle, offset]
  all_goals nlinarith only [mul_pos (show 0 < m by omega) (show 0 < m - D - S by omega),
      mul_pos hD (show 0 < m - S by omega), mul_pos hS (show 0 < m - D by omega)]

/-- If two line middles are divisible by `n`, so is `(j-i)S`. -/
theorem dvd_middle_difference {n m S : ℤ} {i j : Fin 3}
    (hi : n ∣ middle m S i) (hj : n ∣ middle m S j) :
    n ∣ (offset j - offset i) * S := by
  rw [show (offset j - offset i) * S = middle m S j - middle m S i by unfold middle; ring]
  exact dvd_sub hj hi

theorem dvd_step_of_two_middles {n m S : ℤ} {i j : Fin 3} (hij : i ≠ j)
    (h2 : IsCoprime n 2) (hi : n ∣ middle m S i) (hj : n ∣ middle m S j) : n ∣ S := by
  have hd := dvd_middle_difference hi hj
  have hdiff : offset j - offset i = 1 ∨ offset j - offset i = -1 ∨
      offset j - offset i = 2 ∨ offset j - offset i = -2 := by
    fin_cases i <;> fin_cases j <;> first | exact (hij rfl).elim | decide
  rcases hdiff with e | e | e | e
  · simpa [e] using hd
  · simpa [e, neg_mul] using hd
  · exact h2.dvd_of_dvd_mul_left (e ▸ hd)
  · exact h2.dvd_of_dvd_mul_left (by simpa [e, neg_mul] using hd)

theorem contents_pairwise {m D S : ℤ} (hp : Primitive m D S) (hm : Odd m)
    (hS : Even S) {i j : Fin 3} (hij : i ≠ j) :
    Nat.Coprime (content m D S i) (content m D S j) := by
  let n := Nat.gcd (content m D S i) (content m D S j)
  have hni : (n : ℤ) ∣ (content m D S i : ℤ) := Int.ofNat_dvd.mpr (Nat.gcd_dvd_left ..)
  have hnj : (n : ℤ) ∣ (content m D S j : ℤ) := Int.ofNat_dvd.mpr (Nat.gcd_dvd_right ..)
  have hi : (n : ℤ) ∣ middle m S i := dvd_trans hni (Int.gcd_dvd_left ..)
  have hj : (n : ℤ) ∣ middle m S j := dvd_trans hnj (Int.gcd_dvd_left ..)
  have h2 : IsCoprime (n : ℤ) 2 := by
    obtain ⟨k, hk⟩ := hm.add_even (hS.mul_left (offset i))
    obtain ⟨a, ha⟩ := hi
    refine ⟨a, -k, ?_⟩
    change middle m S i = _ at hk
    linarith only [hk, ha]
  have hnS := dvd_step_of_two_middles hij h2 hi hj
  have hnm := dvd_sub hi (dvd_mul_of_dvd_right hnS (offset i))
  have hnD : (n : ℤ) ∣ D := dvd_trans hni (Int.gcd_dvd_right ..)
  exact primitive_dvd hp n (by simpa [middle] using hnm) hnD hnS

theorem two_small_contents {m D S : ℤ} (hp : Primitive m D S) (hm : Odd m)
    (hS : Even S) (hD : 0 < D) :
    ∃ i j : Fin 3, i ≠ j ∧ (content m D S i : ℤ) ^ 2 ≤ D ∧ (content m D S j : ℤ) ^ 2 ≤ D := by
  have pair {i j : Fin 3} (hij : i ≠ j) :
      (content m D S i : ℤ) ^ 2 ≤ D ∨ (content m D S j : ℤ) ^ 2 ≤ D := by
    let a : ℤ := content m D S i
    let b : ℤ := content m D S j
    have ha : 0 ≤ a := Int.natCast_nonneg ..
    have hb : 0 ≤ b := Int.natCast_nonneg ..
    have hab : IsCoprime a b := by
      apply Int.isCoprime_iff_gcd_eq_one.mpr
      simpa [a, b] using contents_pairwise hp hm hS hij
    have habD : a * b ≤ D := Int.le_of_dvd hD (hab.mul_dvd (Int.gcd_dvd_right ..) (Int.gcd_dvd_right ..))
    rcases le_total a b with h | h
    · exact Or.inl (by nlinarith only [mul_le_mul_of_nonneg_left h ha, habD])
    · exact Or.inr (by nlinarith only [mul_le_mul_of_nonneg_left h hb, habD])
  obtain h₀ | h₁ := pair (i := 0) (j := 1) (by decide)
  · obtain h₁ | h₂ := pair (i := 1) (j := 2) (by decide)
    · exact ⟨0, 1, by decide, h₀, h₁⟩
    · exact ⟨0, 2, by decide, h₀, h₂⟩
  · obtain h₀ | h₂ := pair (i := 0) (j := 2) (by decide)
    · exact ⟨0, 1, by decide, h₀, h₁⟩
    · exact ⟨1, 2, by decide, h₁, h₂⟩

private theorem sq_progression_four : ∀ a m b : ZMod 4,
    a ^ 2 + b ^ 2 = 2 * m ^ 2 → a ^ 2 = m ^ 2 := by decide

private theorem sq_progression_three : ∀ a m b : ZMod 3,
    a ^ 2 + b ^ 2 = 2 * m ^ 2 → a ^ 2 = m ^ 2 := by decide

private theorem step_dvd {p : ℕ}
    (test : ∀ a m b : ZMod p, a ^ 2 + b ^ 2 = 2 * m ^ 2 → a ^ 2 = m ^ 2)
    {a m b d : ℤ} (ha : a ^ 2 = m ^ 2 - d) (hb : b ^ 2 = m ^ 2 + d) : (p : ℤ) ∣ d := by
  have ea : (a : ZMod p) ^ 2 = (m : ZMod p) ^ 2 - d := by simpa using congrArg (Int.castRingHom (ZMod p)) ha
  have eb : (b : ZMod p) ^ 2 = (m : ZMod p) ^ 2 + d := by simpa using congrArg (Int.castRingHom (ZMod p)) hb
  have h := test a m b (by linear_combination ea + eb)
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd d p).mp
  linear_combination ea - h

private theorem Board.centralRow (B : Board) :
    B.root 1 0 ^ 2 = B.m - B.D ∧ B.root 1 2 ^ 2 = B.m + B.D := by
  exact ⟨by simpa [Board.m,cell,middle,offset,sub_eq_add_neg] using B.square_eq 1 0,
    by simpa [Board.m,cell,middle,offset] using B.square_eq 1 2⟩

private theorem Board.centralColumn (B : Board) :
    B.root 0 1 ^ 2 = B.m - B.S ∧ B.root 2 1 ^ 2 = B.m + B.S := by
  exact ⟨by simpa [Board.m,cell,middle,offset,sub_eq_add_neg] using B.square_eq 0 1,
    by simpa [Board.m,cell,middle,offset] using B.square_eq 2 1⟩

theorem Board.modThree (B : Board) (hp : Primitive B.m B.D B.S) :
    ¬ (3 : ℤ) ∣ B.e ∧ (3 : ℤ) ∣ B.D ∧ (3 : ℤ) ∣ B.S := by
  have hD := step_dvd sq_progression_three B.centralRow.1 B.centralRow.2
  have hS := step_dvd sq_progression_three B.centralColumn.1 B.centralColumn.2
  refine ⟨?_, hD, hS⟩
  intro h
  have hm : (3 : ℤ) ∣ B.m := by unfold Board.m; exact dvd_pow h (by decide)
  have hn := primitive_dvd hp 3 hm hD hS
  omega

private theorem odd_square_sub_one (a : ℤ) (h : Odd a) : (8 : ℤ) ∣ a ^ 2 - 1 := by
  obtain ⟨k, rfl⟩ := h
  obtain ⟨t, ht⟩ : Even (k * (k + 1)) := by
    rcases Int.even_or_odd k with he | ho
    · exact he.mul_right _
    · exact (ho.add_odd odd_one).mul_left _
  use t
  nlinarith only [ht]

theorem Board.modTwo (B : Board) (hp : Primitive B.m B.D B.S) :
    Odd B.e ∧ (8 : ℤ) ∣ B.D ∧ (8 : ℤ) ∣ B.S := by
  have hD := step_dvd sq_progression_four B.centralRow.1 B.centralRow.2
  have hS := step_dvd sq_progression_four B.centralColumn.1 B.centralColumn.2
  have two4 : (2 : ℤ) ∣ 4 := by decide
  have he : Odd B.e := by
    rcases Int.even_or_odd B.e with hn | ho
    · have h : (2 : ℤ) ∣ B.m := by
        unfold Board.m
        exact dvd_pow (even_iff_two_dvd.mp hn) (by decide)
      have hbad := primitive_dvd hp 2 h (dvd_trans two4 hD) (dvd_trans two4 hS)
      omega
    · exact ho
  have h2D : Even B.D := even_iff_two_dvd.mpr (dvd_trans two4 hD)
  have h2S : Even B.S := even_iff_two_dvd.mpr (dvd_trans two4 hS)
  have hm : Odd B.m := by unfold Board.m; exact he.pow
  have step {a d : ℤ} (ha : a ^ 2 = B.m + d) (hd : Even d) : (8 : ℤ) ∣ d := by
    have hodd : Odd a := by
      rcases Int.even_or_odd a with hev | hod
      · exact ((Int.not_even_iff_odd.mpr (hm.add_even hd)) (ha ▸ hev.pow_of_ne_zero (by decide))).elim
      · exact hod
    have h := dvd_sub (odd_square_sub_one a hodd) (odd_square_sub_one B.e he)
    rw [ha] at h
    simpa [Board.m] using h
  exact ⟨he, step B.centralRow.2 h2D, step B.centralColumn.2 h2S⟩

theorem Board.two_small_on_D (B : Board) (hp : Primitive B.m B.D B.S) :
    ∃ i j : Fin 3, i ≠ j ∧ (content B.m B.D B.S i : ℤ) ^ 2 ≤ B.D ∧
      (content B.m B.D B.S j : ℤ) ^ 2 ≤ B.D := by
  obtain ⟨he, _, hs⟩ := B.modTwo hp
  exact two_small_contents hp he.pow
    (even_iff_two_dvd.mpr (dvd_trans (by decide : (2 : ℤ) ∣ 8) hs)) B.stepD_pos

#print axioms crossing_content
#print axioms crossing_product
#print axioms two_small_contents
#print axioms Board.modThree
#print axioms Board.modTwo
#print axioms Board.two_small_on_D

end Squares22
