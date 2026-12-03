module

public import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

@[expose] public noncomputable section

namespace EffectiveHeights.Squares22

def reciprocalSum (k a b c : ℝ) : ℝ := k/(a+k)+k/(b+k)+k/(c+k)

private theorem spread_pair {k a b t : ℝ} (hk : 0 ≤ k) (ha : 0 < a-t) (hab : a ≤ b)
    (ht : 0 ≤ t) :
    k/(a+k)+k/(b+k) ≤ k/(a-t+k)+k/(b+t+k) := by
  have h₁ : 0 < a+k := by linarith
  have h₂ : 0 < b+k := by linarith
  have h₃ : 0 < a-t+k := by linarith
  have h₄ : 0 < b+t+k := by linarith
  have hprod : (a-t+k)*(b+t+k) ≤ (a+k)*(b+k) := by
    nlinarith only [mul_nonneg ht (sub_nonneg.mpr hab), sq_nonneg t]
  have hfrac : ∀ {x y : ℝ}, 0 < x+k → 0 < y+k →
      k/(x+k)+k/(y+k) = k*(x+y+2*k)/((x+k)*(y+k)) := by
    intro x y hx hy
    field_simp [hx.ne',hy.ne'] <;> ring
  rw [hfrac h₁ h₂, hfrac h₃ h₄, show a-t+(b+t)+2*k=a+b+2*k by ring]
  exact div_le_div_of_nonneg_left (mul_nonneg hk (by linarith))
    (mul_pos h₃ h₄) hprod

private theorem trace_eq_ordered {u H T k a b c : ℝ} (hu : 0 < u)
    (hk : 0 ≤ k) (hv : u ≤ T-u-H ∧ T-u-H ≤ H)
    (hua : u ≤ a) (hab : a ≤ b) (hbc : b ≤ c) (hcH : c ≤ H) (hT : a+b+c=T) :
    reciprocalSum k a b c ≤ reciprocalSum k u (T-u-H) H := by
  unfold reciprocalSum
  rcases le_total (a-u) (H-c) with ht | ht
  · have hs₁ := spread_pair hk (a := a) (b := c) (t := a-u)
      (by linarith) (hab.trans hbc) (by linarith)
    have hs₂ := spread_pair hk (a := b) (b := c+(a-u)) (t := H-(c+(a-u)))
      (by linarith [hv.1]) (by linarith) (by linarith)
    rw [show a-(a-u)=u by ring] at hs₁
    rw [show b-(H-(c+(a-u)))=T-u-H by linarith,
      show c+(a-u)+(H-(c+(a-u)))=H by ring] at hs₂
    linarith only [hs₁,hs₂]
  · have hs₁ := spread_pair hk (a := a) (b := c) (t := H-c)
      (by linarith) (hab.trans hbc) (by linarith)
    have hs₂ := spread_pair hk (a := a-(H-c)) (b := b) (t := a-(H-c)-u)
      (by linarith) (by linarith) (by linarith)
    rw [show c+(H-c)=H by ring] at hs₁
    rw [show a-(H-c)-(a-(H-c)-u)=u by ring,
      show b+(a-(H-c)-u)=T-u-H by linarith] at hs₂
    linarith only [hs₁,hs₂]

private theorem ordered_vertex {u H T k a b c : ℝ} (hu : 0 < u) (hk : 0 ≤ k)
    (hv : u < T-u-H ∧ T-u-H < H) (hua : u ≤ a) (hab : a ≤ b) (hbc : b ≤ c)
    (hcH : c ≤ H) (hT : T ≤ a+b+c) :
    reciprocalSum k a b c ≤ reciprocalSum k u (T-u-H) H := by
  have hS : 0 < a+b+c-3*u := by linarith [hv.1,hv.2]
  let t := (T-3*u)/(a+b+c-3*u)
  let f (x : ℝ) := u+t*(x-u)
  have ht0 : 0 ≤ t := div_nonneg (by linarith [hv.1,hv.2]) hS.le
  have ht1 : t ≤ 1 := (div_le_one hS).mpr (by linarith)
  have hfu (x : ℝ) (hx : u ≤ x) : u ≤ f x :=
    le_add_of_nonneg_right (mul_nonneg ht0 (sub_nonneg.mpr hx))
  have hfx (x : ℝ) (hx : u ≤ x) : f x ≤ x := by
    dsimp [f]
    nlinarith only [mul_le_mul_of_nonneg_right ht1 (sub_nonneg.mpr hx)]
  have hmono : Monotone f := by
    intro x y h
    dsimp [f]
    linarith only [mul_le_mul_of_nonneg_left (sub_le_sub_right h u) ht0]
  have hsum : f a+f b+f c=T := by
    calc
      _ = 3*u+t*(a+b+c-3*u) := by dsimp [f]; ring
      _ = 3*u+(T-3*u) := by rw [show t*(a+b+c-3*u)=T-3*u from div_mul_cancel₀ _ hS.ne']
      _ = T := by ring
  have hterm (x : ℝ) (hx : u ≤ x) : k/(x+k) ≤ k/(f x+k) :=
    div_le_div_of_nonneg_left hk (by linarith [hfu x hx]) (by linarith [hfx x hx])
  have hua' := hfu a hua
  calc
    reciprocalSum k a b c ≤ reciprocalSum k (f a) (f b) (f c) :=
      add_le_add (add_le_add (hterm a hua) (hterm b (hua.trans hab)))
        (hterm c (hua.trans (hab.trans hbc)))
    _ ≤ _ := trace_eq_ordered hu hk ⟨hv.1.le,hv.2.le⟩ hua' (hmono hab) (hmono hbc)
      ((hfx c (hua.trans (hab.trans hbc))).trans hcH) hsum

/-- The vertex bound of Lemma 5.2(3), with the box constraints and trace
written explicitly. -/
theorem reciprocal_sum_le_vertex {u H T k : ℝ} (hu : 0 < u) (hk : 0 ≤ k)
    (hv : u < T-u-H ∧ T-u-H < H) {a b c : ℝ}
    (ha : u ≤ a ∧ a ≤ H) (hb : u ≤ b ∧ b ≤ H) (hc : u ≤ c ∧ c ≤ H)
    (hT : T ≤ a+b+c) :
    reciprocalSum k a b c ≤ reciprocalSum k u (T-u-H) H := by
  have p (x y z : ℝ) (hx : u ≤ x) (hxy : x ≤ y) (hyz : y ≤ z) (hz : z ≤ H)
      (h : T ≤ x+y+z) := ordered_vertex hu hk hv hx hxy hyz hz h
  rcases le_total a b with hab | hba
  · rcases le_total b c with hbc | hcb
    · exact p a b c ha.1 hab hbc hc.2 hT
    · rcases le_total a c with hac | hca
      · simpa only [reciprocalSum, add_assoc, add_left_comm, add_comm] using
          p a c b ha.1 hac hcb hb.2 (by linarith)
      · simpa only [reciprocalSum, add_assoc, add_left_comm, add_comm] using
          p c a b hc.1 hca hab hb.2 (by linarith)
  · rcases le_total a c with hac | hca
    · simpa only [reciprocalSum, add_assoc, add_left_comm, add_comm] using
        p b a c hb.1 hba hac hc.2 (by linarith)
    · rcases le_total b c with hbc | hcb
      · simpa only [reciprocalSum, add_assoc, add_left_comm, add_comm] using
          p b c a hb.1 hbc hca ha.2 (by linarith)
      · simpa only [reciprocalSum, add_assoc, add_left_comm, add_comm] using
          p c b a hc.1 hcb hba ha.2 (by linarith)

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.reciprocal_sum_le_vertex
