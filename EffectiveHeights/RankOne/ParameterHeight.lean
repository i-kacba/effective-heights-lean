import Mathlib.Analysis.Complex.Exponential
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Rational height bounds for the two normalized torsion parameters. -/

namespace EffectiveHeights.RankOne

def rationalHeight (q : ℚ) : ℕ := max q.num.natAbs q.den

theorem rationalHeight_pow (q : ℚ) (n : ℕ) :
    rationalHeight (q^n) = rationalHeight q ^ n := by
  simp only [rationalHeight,Rat.num_pow,Rat.den_pow,Int.natAbs_pow]
  exact (Monotone.map_max (fun _ _ h => Nat.pow_le_pow_left h n)).symm

private theorem rat_num_cast (q : ℚ) : (q.num : ℚ) = q*q.den :=
  (div_eq_iff (by exact_mod_cast q.den_ne_zero)).mp (Rat.num_div_den q)

theorem rationalHeight_sq_le (q : ℚ) :
    rationalHeight q ^ 2 ≤ 2*rationalHeight (q^2-1) := by
  let d := (q^2-1).den
  let n := (q^2-1).num
  have hd : d = q.den^2 := by simp [d]
  have hn : n + (d : ℤ) = q.num^2 := by
    have H : (n : ℚ)+(d : ℚ) = (q.num : ℚ)^2 := by
      have hcast : (n : ℚ) = (q^2-1)*d := rat_num_cast (q^2-1)
      rw [hcast,hd,Nat.cast_pow,rat_num_cast q]
      ring
    exact_mod_cast H
  have hb : (q.num^2).natAbs ≤ n.natAbs+d := by
    rw [← hn]
    simpa using Int.natAbs_add_le n (d : ℤ)
  calc
    rationalHeight q ^ 2 = rationalHeight (q^2) := (rationalHeight_pow q 2).symm
    _ = max (q.num^2).natAbs d := by simp [rationalHeight,hd]
    _ ≤ 2*rationalHeight (q^2-1) := by
      change max (q.num^2).natAbs d ≤ 2*max n.natAbs d
      have ha := le_max_left n.natAbs d
      have hB := le_max_right n.natAbs d
      exact max_le (by omega) (by omega)

theorem packet_height_exp_cap {g : ℝ} (hg : g ≤ 385382/1000000) :
    72*Real.exp (6*g) < 729 := by
  let x : ℝ := 578073/1000000
  have h₁ : Real.exp x ≤ 1783/1000 := by
    apply (Real.exp_bound' (x := x) (by norm_num [x]) (by norm_num [x])
      (n := 9) (by decide)).trans
    norm_num [x,Finset.sum_range_succ,Nat.factorial]
  have h₂ : 6*g ≤ 4*x := by dsimp [x]; linarith
  calc
    72*Real.exp (6*g) ≤ 72*Real.exp (4*x) :=
      mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr h₂) (by norm_num)
    _ = 72*(Real.exp x)^4 := by rw [show (4 : ℝ) = ((4 : ℕ) : ℝ) by norm_num,Real.exp_nat_mul]
    _ ≤ 72*(1783/1000 : ℝ)^4 :=
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (Real.exp_nonneg x) h₁ _) (by norm_num)
    _ < 729 := by norm_num

theorem order_two_height_box {q : ℚ} (h : rationalHeight (q^3) < 729) :
    rationalHeight q ≤ 8 := by
  rw [rationalHeight_pow] at h
  by_contra! h'
  have H := Nat.pow_le_pow_left (show 9 ≤ rationalHeight q by omega) 3
  omega

theorem order_three_height_box {q : ℚ} (h : rationalHeight (q^2-1) < 729) :
    rationalHeight q ≤ 38 := by
  have H := rationalHeight_sq_le q
  by_contra! h'
  have hSq := Nat.pow_le_pow_left (show 39 ≤ rationalHeight q by omega) 2
  omega

#print axioms rationalHeight_pow
#print axioms rationalHeight_sq_le
#print axioms packet_height_exp_cap
#print axioms order_two_height_box
#print axioms order_three_height_box

end EffectiveHeights.RankOne
