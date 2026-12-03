import EffectiveHeights.Packet
import Mathlib.RingTheory.Valuation.Basic

/-! The finite-place packet condition is from the same owner's earlier attack
on semi-magic squares of cubes. We use multiplicative valuations, including zero. -/

namespace EffectiveHeights

/-- The minimum is attained at least twice among the three entries. -/
def RepeatedMinimum {α : Type*} [LinearOrder α] (a b c : α) : Prop :=
  min b c ≤ a ∧ min a c ≤ b ∧ min a b ≤ c

theorem repeatedMinimum_iff {α : Type*} [LinearOrder α] (a b c : α) :
    RepeatedMinimum a b c ↔ (a = b ∧ a ≤ c) ∨ (a = c ∧ a ≤ b) ∨ (b = c ∧ b ≤ a) := by
  unfold RepeatedMinimum
  simp only [min_le_iff]
  grind

variable {K Γ₀ : Type*} [Field K] [LinearOrderedCommGroupWithZero Γ₀]

/-- The multiplicative quantity whose logarithm divided by six is the local depth. -/
def localDepth (v : Valuation K Γ₀) (B x : K) : Γ₀ := max 1 (v (x ^ 3 / B))

private theorem depth_eq_ordinate (v : Valuation K Γ₀) {B x y : K} (hB : B ≠ 0)
    (hy : y ^ 2 = x ^ 3 + B) :
    localDepth v B x = max 1 (v y ^ 2 / v B) := by
  rw [← v.map_pow, ← v.map_div, hy, add_div, div_self hB]
  unfold localDepth
  apply le_antisymm
  · refine max_le (le_max_left _ _) ?_
    have hsub : x ^ 3 / B + 1 - 1 = x ^ 3 / B := by ring
    calc
      v (x ^ 3 / B) = v (x ^ 3 / B + 1 - 1) := congrArg v hsub.symm
      _ ≤ _ := by simpa only [map_one, max_comm] using v.map_sub (x ^ 3 / B + 1) 1
  · refine max_le (le_max_left _ _) ?_
    simpa only [map_one, max_comm] using v.map_add (x ^ 3 / B) 1

private theorem ordinate_min (v : Valuation K Γ₀) {B a b c : K} (hB : B ≠ 0)
    (h : a * b + a * c + b * c = -B) :
    min (max 1 (v b ^ 2 / v B)) (max 1 (v c ^ 2 / v B)) ≤ max 1 (v a ^ 2 / v B) := by
  by_contra! hmin
  have hb : max 1 (v a ^ 2 / v B) < v b ^ 2 / v B :=
    (lt_max_iff.mp (hmin.trans_le (min_le_left _ _))).resolve_left (not_lt_of_ge (le_max_left _ _))
  have hc : max 1 (v a ^ 2 / v B) < v c ^ 2 / v B :=
    (lt_max_iff.mp (hmin.trans_le (min_le_right _ _))).resolve_left (not_lt_of_ge (le_max_left _ _))
  have hBpos : 0 < v B := pos_iff_ne_zero.mpr (v.ne_zero_iff.mpr hB)
  have hab : v a < v b := lt_of_pow_lt_pow_left₀ 2 zero_le <|
    (div_lt_div_iff_of_pos_right hBpos).mp ((le_max_right _ _).trans_lt hb)
  have hac : v a < v c := lt_of_pow_lt_pow_left₀ 2 zero_le <|
    (div_lt_div_iff_of_pos_right hBpos).mp ((le_max_right _ _).trans_lt hc)
  have hlarge : v B < v b * v c := by
    rcases le_total (v b) (v c) with hbc | hcb
    · have hbb := (one_lt_div₀ hBpos).mp ((le_max_left _ _).trans_lt hb)
      exact hbb.trans_le (by rw [pow_two]; exact mul_le_mul_of_nonneg_left hbc zero_le)
    · have hcc := (one_lt_div₀ hBpos).mp ((le_max_left _ _).trans_lt hc)
      exact hcc.trans_le (by rw [pow_two]; exact mul_le_mul_of_nonneg_right hcb zero_le)
  have hsmall : v (a * b + a * c) < v (b * c) := by
    apply v.map_add_lt <;> simp only [map_mul]
    · rw [mul_comm (v b) (v c)]
      exact mul_lt_mul_of_pos_right hac (zero_le.trans_lt hab)
    · exact mul_lt_mul_of_pos_right hab (zero_le.trans_lt hac)
  have heq := v.map_add_eq_of_lt_right hsmall
  rw [h, v.map_neg, map_mul] at heq
  exact (ne_of_lt hlarge) heq

/-- On a common Mordell model, the pairwise ordinate relation forces a repeated
minimum at every nonarchimedean place. -/
theorem depth_repeated_minimum (v : Valuation K Γ₀) {B x₀ x₁ x₂ y₀ y₁ y₂ : K}
    (hB : B ≠ 0) (hy₀ : y₀ ^ 2 = x₀ ^ 3 + B) (hy₁ : y₁ ^ 2 = x₁ ^ 3 + B)
    (hy₂ : y₂ ^ 2 = x₂ ^ 3 + B) (hpair : y₀ * y₁ + y₀ * y₂ + y₁ * y₂ = -B) :
    RepeatedMinimum (localDepth v B x₀) (localDepth v B x₁) (localDepth v B x₂) := by
  unfold RepeatedMinimum
  rw [depth_eq_ordinate v hB hy₀, depth_eq_ordinate v hB hy₁, depth_eq_ordinate v hB hy₂]
  refine ⟨ordinate_min v hB hpair, ordinate_min v hB ?_, ordinate_min v hB ?_⟩ <;>
    simpa only [mul_comm, add_comm, add_left_comm, add_assoc] using hpair

theorem packet_depth_repeated_minimum (v : Valuation K Γ₀) (a b c : K)
    (hB : 16 * packetDiscriminant a b c ≠ 0) :
    RepeatedMinimum (localDepth v (16 * packetDiscriminant a b c) (markX b c))
      (localDepth v (16 * packetDiscriminant a b c) (markX c a))
      (localDepth v (16 * packetDiscriminant a b c) (markX a b)) := by
  obtain ⟨hb, hc⟩ := cyclic_marks_on_curve a b c
  apply depth_repeated_minimum v hB (mark_on_curve a b c) hb hc
  simpa only [neg_mul] using mark_pair_relation a b c

end EffectiveHeights
