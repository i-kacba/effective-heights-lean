import ParameterHeight
import Mathlib.Algebra.GCDMonoid.Nat
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.LinearCombination

/-! Rational height estimates for the degree-four duplication on `W = x³/(4k)`. -/

namespace EffectiveHeights.RankOne

/-- The projective height of an integer fraction, with either sign of denominator. -/
theorem rationalHeight_div_int (a b : ℤ) (hb : b ≠ 0) :
    a.gcd b * rationalHeight ((a : ℚ)/b) = max a.natAbs b.natAbs := by
  have hg : b.gcd a ∣ a.natAbs := Nat.gcd_dvd_right _ _
  have hd : b.gcd a ∣ b.natAbs := Nat.gcd_dvd_left _ _
  have hgs : ((b.gcd a : ℕ) : ℤ) ∣ b.sign*a := dvd_mul_of_dvd_right (Int.gcd_dvd_right b a) _
  rw [← Rat.divInt_eq_div,rationalHeight, Rat.num_divInt,Rat.den_divInt,if_neg hb,
    Int.natAbs_ediv_of_dvd hgs, Int.natAbs_mul,Int.natAbs_sign_of_ne_zero hb,one_mul,
    Int.natAbs_natCast, Int.gcd_comm a b]
  rcases le_total a.natAbs b.natAbs with ha | hb
  · rw [max_eq_right (Nat.div_le_div_right ha),max_eq_right ha,Nat.mul_div_cancel' hd]
  · rw [max_eq_left (Nat.div_le_div_right hb),max_eq_left hb,Nat.mul_div_cancel' hg]

theorem rationalHeight_pos (q : ℚ) : 0 < rationalHeight q :=
  q.den_pos.trans_le (le_max_right _ _)

theorem rationalHeight_mul_le (p q : ℚ) : rationalHeight (p*q) ≤ rationalHeight p * rationalHeight q := by
  have hq : p*q = ((p.num*q.num : ℤ) : ℚ)/((p.den*q.den : ℕ) : ℤ) := by
    push_cast
    rw [← div_mul_div_comm,Rat.num_div_den,Rat.num_div_den]
  rw [hq]
  have h := rationalHeight_div_int (p.num*q.num) ((p.den*q.den : ℕ) : ℤ) (by positivity)
  have hg := Int.gcd_pos_of_ne_zero_right (p.num*q.num) (show ((p.den*q.den : ℕ) : ℤ) ≠ 0 by positivity)
  refine (le_mul_of_one_le_left (Nat.zero_le _) hg).trans ?_
  rw [h,Int.natAbs_mul,Int.natAbs_natCast]
  exact max_le (Nat.mul_le_mul (le_max_left _ _) (le_max_left _ _))
    (Nat.mul_le_mul (le_max_right _ _) (le_max_right _ _))

theorem rationalHeight_parameter_scale (q : ℚ) : rationalHeight (4*q) ≤ 4*rationalHeight q := by
  simpa [rationalHeight] using rationalHeight_mul_le 4 q

private theorem duplication_gcd_dvd (a b : ℤ) (hc : a.gcd b = 1) :
    (a*(a-2*b)^3).gcd (b*(4*a+b)^3) ∣ 729 := by
  let u := a-2*b
  let v := 4*a+b
  let A := a*u^3
  let B := b*v^3
  let g := A.gcd B
  change g ∣ 729
  have hcop := Int.isCoprime_iff_gcd_eq_one.mpr hc
  have hav : IsCoprime a v := by simpa [v,add_comm] using hcop.add_mul_right_right 4
  have hbu : IsCoprime b u := by
    simpa [u,sub_eq_add_neg] using hcop.symm.add_mul_right_right (-2)
  have hga := (hcop.mul_right (hav.pow_right (n:=3))).symm.of_isCoprime_of_dvd_left
    (Int.gcd_dvd_right A B)
  have hgb := (hcop.symm.mul_right (hbu.pow_right (n:=3))).symm.of_isCoprime_of_dvd_left
    (Int.gcd_dvd_left A B)
  have hgu : (g : ℤ) ∣ u^3 := hga.dvd_of_dvd_mul_left (Int.gcd_dvd_left A B)
  have hgv : (g : ℤ) ∣ v^3 := hgb.dvd_of_dvd_mul_left (Int.gcd_dvd_right A B)
  have hgd : g ∣ (u.gcd v)^3 := by
    rw [Int.gcd_eq_natAbs,← Nat.pow_gcd_pow]
    exact Nat.dvd_gcd (by simpa [Int.natAbs_pow] using Int.natCast_dvd.mp hgu)
      (by simpa [Int.natAbs_pow] using Int.natCast_dvd.mp hgv)
  let d := u.gcd v
  have hdu := Int.gcd_dvd_left u v
  have hdv := Int.gcd_dvd_right u v
  have hda : (d : ℤ) ∣ 9*a := by
    have H := dvd_add hdu (dvd_mul_of_dvd_right hdv (2 : ℤ))
    rwa [show u+2*v=9*a by dsimp [u,v]; ring] at H
  have hdb : (d : ℤ) ∣ 9*b := by
    have H := dvd_sub hdv (dvd_mul_of_dvd_right hdu (4 : ℤ))
    rwa [show v-4*u=9*b by dsimp [u,v]; ring] at H
  obtain ⟨r,s,hs⟩ := hcop
  have hd9 : d ∣ 9 := by
    have H := dvd_add (dvd_mul_of_dvd_right hda r) (dvd_mul_of_dvd_right hdb s)
    rw [show r*(9*a)+s*(9*b)=9 by linear_combination 9*hs] at H
    exact_mod_cast H
  exact hgd.trans (pow_dvd_pow_of_dvd hd9 3)

private theorem duplication_arch (a b : ℝ) (hb : 0 < b) :
    (max |a| b)^4 ≤ 8*max (|a*(a-2*b)^3|) (|b*(4*a+b)^3|) := by
  let M := max (|a*(a-2*b)^3|) (|b*(4*a+b)^3|)
  have hA (r s : ℝ) (hr : 0 ≤ r) (hs : 0 ≤ s) (h₁ : r ≤ |a|) (h₂ : s ≤ |a-2*b|) :
      r*s^3 ≤ M := by
    apply le_trans _ (le_max_left _ _)
    rw [abs_mul,abs_pow]
    gcongr
  have hB (s : ℝ) (hs : 0 ≤ s) (h₂ : s ≤ |4*a+b|) : b*s^3 ≤ M := by
    apply le_trans _ (le_max_right _ _)
    rw [abs_mul,abs_of_pos hb,abs_pow]
    gcongr
  rcases le_total |a| b with H | H
  · rw [max_eq_right H]
    change b^4 ≤ 8*M
    by_cases ha : 0 ≤ a
    · have h := hB b hb.le (le_trans (by linarith) (le_abs_self _))
      have hn : 0 ≤ M := le_trans (abs_nonneg _) (le_max_left _ _)
      linarith only [show b^4 ≤ M by simpa [pow_succ',mul_comm] using h,hn]
    · by_cases ha' : b/8 ≤ |a|
      · have h := hA (b/8) (2*b) (by positivity) (by positivity) ha'
          (le_trans (show 2*b ≤ -(a-2*b) by linarith) (neg_le_abs _))
        have hn : 0 ≤ M := le_trans (abs_nonneg _) (le_max_left _ _)
        nlinarith only [h,hn]
      · rw [abs_of_neg (lt_of_not_ge ha)] at ha'
        have h := hB (b/2) (by positivity) (le_trans (by linarith) (le_abs_self _))
        nlinarith only [h]
  · rw [max_eq_left H]
    change |a|^4 ≤ 8*M
    by_cases ha : a ≤ 0
    · have h := hA |a| |a| (abs_nonneg _) (abs_nonneg _) le_rfl
        (by rw [abs_of_nonpos ha]; exact le_trans (by linarith) (neg_le_abs _))
      have hn : 0 ≤ M := le_trans (abs_nonneg _) (le_max_left _ _)
      nlinarith only [h,hn]
    · have ha' : 0 < a := lt_of_not_ge ha
      rw [abs_of_pos ha']
      by_cases hb' : b ≤ a/4
      · have h := hA a (a/2) ha'.le (by positivity) (le_abs_self _)
          (le_trans (by linarith) (le_abs_self _))
        nlinarith only [h]
      · have h : (a/4)*(4*a)^3 ≤ b*(4*a)^3 := by gcongr; exact le_of_not_ge hb'
        have H := h.trans (hB (4*a) (by positivity) (le_trans (by linarith) (le_abs_self _)))
        have hn : 0 ≤ M := le_trans (abs_nonneg _) (le_max_left _ _)
        nlinarith only [H,hn]

/-- One step of the normalized duplication has loss at most `8 * 729 = 18^3`. -/
theorem rationalHeight_mordell_duplication (a b : ℤ) (hb : 0 < b)
    (hc : a.gcd b = 1) (hv : 4*a+b ≠ 0) :
    (max a.natAbs b.natAbs)^4 ≤ 18^3 *
      rationalHeight ((a*(a-2*b)^3 : ℤ) / ((b*(4*a+b)^3 : ℤ) : ℚ)) := by
  let A := a*(a-2*b)^3
  let B := b*(4*a+b)^3
  have hB : B ≠ 0 := mul_ne_zero hb.ne' (pow_ne_zero _ hv)
  change _ ≤ _ * rationalHeight ((A : ℚ)/B)
  have H := duplication_arch (a : ℝ) (b : ℝ) (by exact_mod_cast hb)
  have hArch : (max a.natAbs b.natAbs)^4 ≤ 8*max A.natAbs B.natAbs := by
    have habs (z : ℤ) : (z.natAbs : ℝ) = |(z : ℝ)| := by
      rw [← Int.cast_natCast, ← Int.abs_eq_natAbs, Int.cast_abs]
    have H' : ((max a.natAbs b.natAbs : ℕ) : ℝ)^4 ≤ 8*(max A.natAbs B.natAbs : ℕ) := by
      simp only [Nat.cast_max,habs,abs_of_pos (show (0 : ℝ) < (b : ℝ) by exact_mod_cast hb)]
      simpa [A,B] using H
    exact_mod_cast H'
  have hg : A.gcd B ≤ 729 := Nat.le_of_dvd (by decide) (duplication_gcd_dvd a b hc)
  rw [← rationalHeight_div_int A B hB] at hArch
  conv_rhs => rw [show (18 : ℕ)^3 = 8*729 by decide, Nat.mul_assoc]
  exact hArch.trans (Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ hg))

#print axioms rationalHeight_div_int
#print axioms rationalHeight_mordell_duplication

end EffectiveHeights.RankOne
