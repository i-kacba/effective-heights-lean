module

public import Mathlib.Data.Real.Basic
public import Mathlib.Data.Matrix.Basic
public import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

@[expose] public section

namespace EffectiveHeights.Squares22

def gramValue (G : Matrix (Fin 3) (Fin 3) ℝ) (z : Fin 3 → ℝ) : ℝ :=
  ∑ i, ∑ j, G i j * z i * z j

def gramPositive (G : Matrix (Fin 3) (Fin 3) ℝ) : Prop :=
  ∀ z ≠ 0, 0 < gramValue G z

/-- The weighted Cauchy–Schwarz criterion of Lemma 5.2(1). -/
theorem gram_positive_of_reciprocal (G : Matrix (Fin 3) (Fin 3) ℝ) {b : ℝ}
    (hb : 0 ≤ b) (hd : ∀ i, 0 < G i i) (ho : ∀ i j, i ≠ j → |G i j| ≤ b)
    (ht : b * (∑ i, (G i i+b)⁻¹) < 1) : gramPositive G := by
  intro z hz
  let w (i : Fin 3) := G i i + b
  let Q : ℝ := ∑ i, w i * z i ^ 2
  let A : ℝ := ∑ i, |z i|
  have hw (i : Fin 3) : 0 < w i := add_pos_of_pos_of_nonneg (hd i) hb
  have hQ : 0 < Q := by
    have hex : ∃ i, z i ≠ 0 := by
      by_contra! h
      exact hz (funext h)
    obtain ⟨i,hi⟩ := hex
    exact Finset.sum_pos' (fun j _ => mul_nonneg (hw j).le (sq_nonneg _))
      ⟨i, Finset.mem_univ _, mul_pos (hw i) (sq_pos_of_ne_zero hi)⟩
  have hcs : A^2 ≤ (∑ i, (w i)⁻¹)*Q := by
    apply Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul Finset.univ
      (fun i _ => inv_nonneg.mpr (hw i).le)
      (fun i _ => mul_nonneg (hw i).le (sq_nonneg _))
    intro i _
    rw [sq_abs, ← mul_assoc, inv_mul_cancel₀ (hw i).ne', one_mul]
  have hpair (i j : Fin 3) (hij : i ≠ j) : -b * |z i| * |z j| ≤ G i j * z i * z j := by
    have h := mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_right (ho i j hij) (abs_nonneg (z i))) (abs_nonneg (z j))
    rw [← abs_mul, ← abs_mul] at h
    rw [neg_mul, neg_mul]
    exact (neg_le_neg h).trans (neg_abs_le _)
  have hbound : Q - b*A^2 ≤ gramValue G z := by
    have h₀₁ := hpair 0 1 (by decide)
    have h₀₂ := hpair 0 2 (by decide)
    have h₁₀ := hpair 1 0 (by decide)
    have h₁₂ := hpair 1 2 (by decide)
    have h₂₀ := hpair 2 0 (by decide)
    have h₂₁ := hpair 2 1 (by decide)
    simp only [Q,A,w,gramValue,Fin.sum_univ_three]
    nlinarith only [h₀₁,h₀₂,h₁₀,h₁₂,h₂₀,h₂₁,
      congrArg (b * ·) (sq_abs (z 0)), congrArg (b * ·) (sq_abs (z 1)),
      congrArg (b * ·) (sq_abs (z 2))]
  have h := mul_le_mul_of_nonneg_left hcs hb
  have h' := mul_lt_mul_of_pos_right ht hQ
  change b*(∑ i, (w i)⁻¹)*Q < 1*Q at h'
  linarith only [hbound, lt_of_le_of_lt (by simpa only [mul_assoc] using h) h']

theorem reciprocal_criterion_iff {a b c k : ℝ}
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hk : 0 ≤ k) :
    k/(a+k)+k/(b+k)+k/(c+k) < 1 ↔ k^2*(a+b+c)+2*k^3 < a*b*c := by
  have h₁ := add_pos_of_pos_of_nonneg ha hk
  have h₂ := add_pos_of_pos_of_nonneg hb hk
  have h₃ := add_pos_of_pos_of_nonneg hc hk
  have hp := mul_pos (mul_pos h₁ h₂) h₃
  rw [← mul_lt_mul_iff_left₀ hp]
  have he : (k/(a+k)+k/(b+k)+k/(c+k))*((a+k)*(b+k)*(c+k)) =
      k*((b+k)*(c+k)+(a+k)*(c+k)+(a+k)*(b+k)) := by
    field_simp [h₁.ne',h₂.ne',h₃.ne']
  rw [he, one_mul]
  constructor <;> intro H <;> nlinarith only [H]

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.gram_positive_of_reciprocal
#print axioms EffectiveHeights.Squares22.reciprocal_criterion_iff
