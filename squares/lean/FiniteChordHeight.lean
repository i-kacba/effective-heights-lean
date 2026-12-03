module

public import ChordPoleOrder
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

public section

namespace EffectiveHeights.Squares22

open scoped BigOperators

theorem Board.commonDenominator_pos (B : Board) (hp : Primitive B.m B.D B.S) :
    0 < B.commonDenominator := by
  have h := B.commonDenominator_mul_contents hp
  apply pos_of_mul_pos_left (h ▸ B.stepD_pos)
  exact Finset.prod_nonneg (fun _ _ => Int.natCast_nonneg _)

/-- Lemma 3.5(1): the logarithm of the common denominator is twice the
common finite depth used by the assembly. -/
theorem Board.log_commonDenominator (B : Board) (hp : Primitive B.m B.D B.S) :
    Real.log (B.commonDenominator.natAbs : ℝ) = 2*B.firstAxisDepth := by
  have hG : 0 < ∏ i : Fin 3, (content B.m B.D B.S i : ℝ) :=
    Finset.prod_pos fun i _ => B.contentReal_pos i
  have hK : (B.commonDenominator : ℝ) = (B.D : ℝ) / ∏ i : Fin 3, (content B.m B.D B.S i : ℝ) := by
    apply (eq_div_iff hG.ne').mpr
    exact_mod_cast B.commonDenominator_mul_contents hp
  rw [← Int.cast_natCast, Int.natAbs_of_nonneg (B.commonDenominator_pos hp).le, hK]
  unfold Board.firstAxisDepth
  ring

private theorem log_nat_sum_of_support_subset (n : ℕ) (s : Finset ℕ)
    (hs : n.factorization.support ⊆ s) :
    Real.log n = ∑ p ∈ s, (n.factorization p : ℝ)*Real.log p := by
  rw [Real.log_nat_eq_sum_factorization]
  exact Finsupp.sum_of_support_subset _ hs _ (by simp)

/-- Corollary 4.4: the absolute difference of finite naive terms is at most
four times the opposite depth, with the dyadic saving. -/
theorem Board.finite_chord_height_bound (B : Board) (hB : Primitive B.m B.D B.S)
    {i j : Fin 3} (hij : i ≠ j) :
    |Real.log (B.chordPlusX i j).den-Real.log (B.chordMinusX i j).den| ≤
      4*B.transpose.firstAxisDepth-2*Real.log 2 := by
  let a := (B.chordPlusX i j).den
  let b := (B.chordMinusX i j).den
  let k := B.transpose.commonDenominator.natAbs
  let S := a.factorization.support ∪ b.factorization.support ∪ k.factorization.support ∪ {2}
  have S₂ : 2 ∈ S := Finset.mem_union.mpr (Or.inr (Finset.mem_singleton_self _))
  have hs₁ : a.factorization.support ⊆ S := by
    intro n hn
    simp only [S,Finset.mem_union]
    exact Or.inl (Or.inl (Or.inl hn))
  have hs₂ : b.factorization.support ⊆ S := by
    intro n hn
    simp only [S,Finset.mem_union]
    exact Or.inl (Or.inl (Or.inr hn))
  have hs₃ : k.factorization.support ⊆ S := by
    intro n hn
    simp only [S,Finset.mem_union]
    exact Or.inl (Or.inr hn)
  have H (p : ℕ) : |(a.factorization p : ℝ) - (b.factorization p : ℝ)| * Real.log p ≤
      2*(k.factorization p : ℝ)*Real.log p - (if p = 2 then 2*Real.log 2 else 0) := by
    by_cases h : p.Prime
    · let _ : Fact p.Prime := ⟨h⟩
      have H := B.chord_poleOrder_difference_le (p := p) hB hij
      unfold poleOrder at H
      rw [rationalPoleOrder_eq_den_factorization h, rationalPoleOrder_eq_den_factorization h] at H
      rw [padicValRat.of_int, padicValInt, ← Nat.factorization_def _ h] at H
      change |(a.factorization p : ℤ)-b.factorization p| ≤
        2*(k.factorization p : ℤ) - (if p = 2 then 2 else 0) at H
      have hl := Real.log_nonneg (show (1 : ℝ) ≤ p by exact_mod_cast h.one_lt.le)
      by_cases hp : p = 2
      · subst p
        rw [if_pos rfl] at H ⊢
        have hr : |(a.factorization 2 : ℝ)-b.factorization 2| ≤ 2*(k.factorization 2 : ℝ)-2 := by
          exact_mod_cast H
        calc
          _ ≤ (2*(k.factorization 2 : ℝ)-2)*Real.log 2 := mul_le_mul_of_nonneg_right hr hl
          _ = _ := by ring
      · rw [if_neg hp,sub_zero] at H ⊢
        have hr : |(a.factorization p : ℝ)-b.factorization p| ≤ 2*(k.factorization p : ℝ) := by
          exact_mod_cast H
        exact mul_le_mul_of_nonneg_right hr hl
    · have hp : p ≠ 2 := fun hp => h (hp ▸ Nat.prime_two)
      simp [hp, Nat.factorization_eq_zero_of_not_prime _ h]
  have HI : ∑ p ∈ S, (if p = 2 then 2*Real.log 2 else 0) = 2*Real.log 2 := by
    rw [Finset.sum_eq_single 2 (fun p _ hp => if_neg hp) (fun h => (h S₂).elim), if_pos rfl]
  have hlog := B.transpose.log_commonDenominator (B.primitive_transpose hB)
  change Real.log (k : ℝ) = _ at hlog
  change |Real.log (a : ℝ)-Real.log (b : ℝ)| ≤ _
  rw [log_nat_sum_of_support_subset a S hs₁, log_nat_sum_of_support_subset b S hs₂,
    ← Finset.sum_sub_distrib]
  calc
    _ ≤ ∑ p ∈ S, |(a.factorization p : ℝ)*Real.log p-(b.factorization p : ℝ)*Real.log p| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ p ∈ S, (2*(k.factorization p : ℝ)*Real.log p - (if p = 2 then 2*Real.log 2 else 0)) := by
      apply Finset.sum_le_sum
      intro p _
      by_cases hp : p.Prime
      · rw [← sub_mul,abs_mul,abs_of_nonneg (Real.log_nonneg (by exact_mod_cast hp.one_lt.le))]
        exact H p
      · have hp2 : p ≠ 2 := fun he => hp (he ▸ Nat.prime_two)
        simp [hp2,Nat.factorization_eq_zero_of_not_prime _ hp]
    _ = _ := by
      rw [Finset.sum_sub_distrib,HI]
      simp_rw [mul_assoc, ← Finset.mul_sum, ← log_nat_sum_of_support_subset k S hs₃,hlog]
      ring

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.Board.finite_chord_height_bound
