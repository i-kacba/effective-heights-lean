module

public import EffectiveHeights.SquaresRankTwo.CenterFloor
public import EffectiveHeights.SquaresRankTwo.Assembly
import Mathlib.Tactic.Linarith

public section

namespace EffectiveHeights.Squares22

theorem Board.steps_distinct (B : Board) :
    B.D ≠ B.S ∧ B.D ≠ 2*B.S ∧ B.S ≠ 2*B.D := by
  have different (i j k l : Fin 3) (h : (i,j) ≠ (k,l)) :
      cell B.m B.D B.S i j ≠ cell B.m B.D B.S k l :=
    fun eq => h (B.distinct eq)
  have h₀ := different 1 2 2 1 (by decide)
  have h₁ := different 2 0 0 1 (by decide)
  have h₂ := different 0 2 1 0 (by decide)
  norm_num [cell, middle, offset] at h₀ h₁ h₂
  exact ⟨by omega, by omega, by omega⟩

private theorem opposite_pair (B : Board) (g : ℤ) (i j k l : Fin 3)
    (h₁ : cell B.m B.D B.S i j = B.e^2-g) (h₂ : cell B.m B.D B.S k l = B.e^2+g) :
    IsOffset B.e g :=
  ⟨B.root i j, B.root k l, B.root_pos .., B.root_pos ..,
    (B.square_eq i j).trans h₁, (B.square_eq k l).trans h₂⟩

theorem Board.step_offsets (B : Board) :
    IsOffset B.e B.D ∧ IsOffset B.e B.S ∧ IsOffset B.e (B.D+B.S) ∧
      IsOffset B.e |B.D-B.S| := by
  refine ⟨opposite_pair B B.D 1 0 1 2 ?_ ?_,
    opposite_pair B B.S 0 1 2 1 ?_ ?_,
    opposite_pair B (B.D+B.S) 0 0 2 2 ?_ ?_, ?_⟩
  · simp [cell, middle, offset, Board.m]; ring
  · simp [cell, middle, offset, Board.m]
  · simp [cell, middle, offset, Board.m]; ring
  · simp [cell, middle, offset, Board.m]
  · simp [cell, middle, offset, Board.m]; ring
  · simp [cell, middle, offset, Board.m]; ring
  · rcases le_total B.S B.D with h | h
    · rw [abs_of_nonneg (sub_nonneg.mpr h)]
      exact opposite_pair B (B.D-B.S) 2 0 0 2
        (by simp [cell,middle,offset,Board.m]; ring)
        (by simp [cell,middle,offset,Board.m]; ring)
    · rw [abs_of_nonpos (sub_nonpos.mpr h)]
      exact opposite_pair B (-(B.D-B.S)) 0 2 2 0
        (by simp [cell,middle,offset,Board.m]; ring)
        (by simp [cell,middle,offset,Board.m]; ring)

theorem Board.four_positive_offsets (B : Board) :
    let g : Fin 4 → ℤ := ![B.D, B.S, B.D+B.S, |B.D-B.S|]
    Function.Injective g ∧ ∀ i, 0 < g i ∧ IsOffset B.e (g i) := by
  have hd := B.stepD_pos
  have hs := B.stepS_pos
  obtain ⟨hDS,hD,hS⟩ := B.steps_distinct
  obtain ⟨h₁,h₂,h₃,h₄⟩ := B.step_offsets
  constructor
  · intro i j h
    fin_cases i <;> fin_cases j <;> try rfl
    all_goals
      exfalso
      norm_num at h
      rcases le_total B.D B.S with hle | hle
      · try rw [abs_of_nonpos (sub_nonpos.mpr hle)] at h
        omega
      · try rw [abs_of_nonneg (sub_nonneg.mpr hle)] at h
        omega
  · intro i
    fin_cases i
    · exact ⟨hd,h₁⟩
    · exact ⟨hs,h₂⟩
    · exact ⟨add_pos hd hs,h₃⟩
    · exact ⟨abs_pos.mpr (sub_ne_zero.mpr hDS),h₄⟩

theorem Board.roots_prime_to_six (B : Board) (hp : Primitive B.m B.D B.S) (i j : Fin 3) :
    Odd (B.root i j) ∧ ¬ (3 : ℤ) ∣ B.root i j := by
  have ⟨he,hD,hS⟩ := B.modTwo hp
  have ⟨he3,hD3,hS3⟩ := B.modThree hp
  have hc := B.square_eq i j
  change B.root i j ^ 2 = B.e^2 + offset i * B.S + offset j * B.D at hc
  constructor
  · rcases Int.even_or_odd (B.root i j) with h | h
    · have hsq := even_iff_two_dvd.mp (h.pow_of_ne_zero (show (2 : ℕ) ≠ 0 by decide))
      have hsum : (2 : ℤ) ∣ offset i * B.S + offset j * B.D :=
        dvd_add (dvd_mul_of_dvd_right ((by decide : (2 : ℤ) ∣ 8).trans hS) _)
          (dvd_mul_of_dvd_right ((by decide : (2 : ℤ) ∣ 8).trans hD) _)
      rw [hc] at hsq
      have hbad : (2 : ℤ) ∣ B.e^2 := by
        simpa [add_assoc] using dvd_sub (show (2 : ℤ) ∣ B.e^2 + (offset i * B.S + offset j * B.D)
          by simpa [add_assoc] using hsq) hsum
      exact False.elim ((Int.not_even_iff_odd.mpr he.pow) (even_iff_two_dvd.mpr hbad))
    · exact h
  · intro h
    have hsq : (3 : ℤ) ∣ B.root i j ^ 2 := dvd_pow h (by decide)
    have hsum : (3 : ℤ) ∣ offset i * B.S + offset j * B.D :=
      dvd_add (dvd_mul_of_dvd_right hS3 _) (dvd_mul_of_dvd_right hD3 _)
    rw [hc, add_assoc] at hsq
    have hbad : (3 : ℤ) ∣ B.e^2 := by simpa using dvd_sub hsq hsum
    have hmod := Int.emod_eq_zero_of_dvd hbad
    rw [pow_two, Int.mul_emod] at hmod
    have hcases : B.e % 3 = 0 ∨ B.e % 3 = 1 ∨ B.e % 3 = 2 := by omega
    rcases hcases with h0 | h1 | h2
    · exact he3 (Int.dvd_of_emod_eq_zero h0)
    · simp [h1] at hmod
    · simp [h2] at hmod

theorem offset_iff_representation {e g : ℤ} (hg : 0 < g) :
    IsOffset e g ↔ ∃ X Y : ℤ, 0 < Y ∧ Y < X ∧ X^2+Y^2=e^2 ∧ g=2*X*Y := by
  constructor
  · rintro ⟨a,b,ha,hb,h₁,h₂⟩
    have hsum : a^2+b^2=2*e^2 := by linarith
    have hpar : a % 2 = b % 2 := by
      have h := congrArg (· % 2) hsum
      rw [Int.add_emod, pow_two, Int.mul_emod a, pow_two, Int.mul_emod b] at h
      have ha' : a % 2 = 0 ∨ a % 2 = 1 := by omega
      have hb' : b % 2 = 0 ∨ b % 2 = 1 := by omega
      rcases ha' with A | A <;> rcases hb' with C | C <;> simp_all <;> omega
    have hlt : a < b := by
      by_contra! h
      nlinarith only [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ a+b by omega),h₁,h₂,hg]
    let X := (b+a)/2
    let Y := (b-a)/2
    have hx : 2*X = b+a := by dsimp [X]; omega
    have hy : 2*Y = b-a := by dsimp [Y]; omega
    refine ⟨X,Y,by omega,by omega,?_,?_⟩
    · nlinarith only [congrArg (· ^ (2 : ℕ)) hx, congrArg (· ^ (2 : ℕ)) hy, hsum]
    · nlinarith only [show (2*X)*(2*Y) = (b+a)*(b-a) by rw [hx,hy],h₁,h₂]
  · rintro ⟨X,Y,hy,hxy,he,hd⟩
    exact ⟨X-Y,X+Y,by omega,by omega,by nlinarith only [he,hd],by nlinarith only [he,hd]⟩

theorem step_square_lower {e g : ℤ} (he : 0 < e) (hg : 0 < g) (ho : IsOffset e g) :
    4*(e-1)^2*(2*e-1) ≤ g^2 := by
  obtain ⟨X,Y,hy,hxy,hP,hgxy⟩ := (offset_iff_representation hg).mp ho
  have hxpos : 0 < X := by omega
  have H : X < e := by
    by_contra! h
    nlinarith only [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ X+e by omega),
      sq_pos_of_ne_zero hy.ne', hP]
  have hX : X^2 ≤ (e-1)^2 := by
    nlinarith only [mul_nonneg (show 0 ≤ e-1-X by omega) (show 0 ≤ e-1+X by omega)]
  have h₀ : 0 ≤ Y^2-(2*e-1) := by linarith
  have h₁ : 0 ≤ X^2-(2*e-1) := by
    nlinarith only [h₀, mul_nonneg (show 0 ≤ X-Y by omega) (show 0 ≤ X+Y by omega)]
  nlinarith only [mul_nonneg h₀ h₁, hP, congrArg (· * (2*e-1)) hP,
    congrArg (· ^ (2 : ℕ)) hgxy]

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.Board.four_positive_offsets
#print axioms EffectiveHeights.Squares22.Board.roots_prime_to_six
#print axioms EffectiveHeights.Squares22.offset_iff_representation
#print axioms EffectiveHeights.Squares22.step_square_lower
