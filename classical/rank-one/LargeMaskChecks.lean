import LargeMaskTwo19
import LargeMaskTwo43
import LargeMaskThree67
namespace EffectiveHeights.RankOne.Sieve


theorem checked_stage_shapes :
    twoAt19.1 = 19 ∧ twoAt19.2.size = 19 ∧ twoAt43.1 = 43 ∧
    twoAt43.2.size = 43 ∧ threeAt67.1 = 67 ∧ threeAt67.2.size = 67 := by
  decide +kernel

private theorem covers_rows {order p : ℕ} {s : PackedStage} (hsize : s.2.size = p)
    (hcheck : ∀ r : Fin p, directMaskRowMatches order s r.val = true)
    {r b : ℕ} (hrow : s.2[r]?.join = some b) :
    directMaskRowMatches order s r = true := by
  apply hcheck ⟨r,?_⟩
  by_contra! h
  have hn : s.2[r]? = none := Array.getElem?_eq_none (by omega)
  simp [hn] at hrow

/-- Only rows at the stages outside the accepted direct-mask certificates
still need their masks matched to the signed arithmetic test. -/
def UnprovedRemainingMaskChecks : Prop :=
  (∀ s ∈ packedTwo.toList, s ≠ twoAt19 → s ≠ twoAt43 →
    ∀ r b, s.2[r]?.join = some b → directMaskRowMatches 2 s r = true) ∧
  (∀ s ∈ packedThree.toList, s ≠ threeAt67 →
    ∀ r b, s.2[r]?.join = some b → directMaskRowMatches 3 s r = true)

theorem mask_checks_of_remaining (rest : UnprovedRemainingMaskChecks) :
    UnprovedMaskChecks 2 packedTwo ∧ UnprovedMaskChecks 3 packedThree := by
  constructor
  · intro s hs r b hr
    by_cases h₁ : s = twoAt19
    · subst s
      exact covers_rows checked_stage_shapes.2.1 order_two_masks_at_19 hr
    · by_cases h₂ : s = twoAt43
      · subst s
        exact covers_rows checked_stage_shapes.2.2.2.1 order_two_masks_at_43 hr
      · exact rest.1 s hs h₁ h₂ r b hr
  · intro s hs r b hr
    by_cases hh : s = threeAt67
    · subst s
      exact covers_rows checked_stage_shapes.2.2.2.2.2 order_three_masks_at_67 hr
    · exact rest.2 s hs hh r b hr

#print axioms mask_checks_of_remaining

end EffectiveHeights.RankOne.Sieve
