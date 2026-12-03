import EffectiveHeights.RankOne.LargeMaskTwo19
import EffectiveHeights.RankOne.LargeMaskTwo43
import EffectiveHeights.RankOne.LargeMaskThree67
import EffectiveHeights.RankOne.MaskStage2_0
import EffectiveHeights.RankOne.MaskStage2_2
import EffectiveHeights.RankOne.MaskStage2_3
import EffectiveHeights.RankOne.MaskStage2_4
import EffectiveHeights.RankOne.MaskStage2_5
import EffectiveHeights.RankOne.MaskStage2_6
import EffectiveHeights.RankOne.MaskStage3_0
import EffectiveHeights.RankOne.MaskStage3_1
import EffectiveHeights.RankOne.MaskStage3_2
import EffectiveHeights.RankOne.MaskStage3_3
import EffectiveHeights.RankOne.MaskStage3_4
import EffectiveHeights.RankOne.MaskStage3_5
import EffectiveHeights.RankOne.MaskStage3_6
import EffectiveHeights.RankOne.MaskStage3_7
import EffectiveHeights.RankOne.MaskStage3_8
import EffectiveHeights.RankOne.MaskStage3_9
import EffectiveHeights.RankOne.MaskStage3_10
import EffectiveHeights.RankOne.MaskStage3_11

namespace EffectiveHeights.RankOne.Sieve

private theorem covers_stages {order : ℕ} {stages : Array PackedStage}
    (checked : ∀ i : Fin stages.size, StageMaskChecked order stages[i.val]) :
    MaskChecks order stages := by
  intro s hs
  obtain ⟨i,hi,he⟩ := List.mem_iff_getElem.mp hs
  have hi' : i < stages.size := by simpa using hi
  have h : stages[i] = s := by simpa using he
  rw [← h]
  exact checked ⟨i,hi'⟩

private theorem two_stages : ∀ i : Fin 8, StageMaskChecked 2 (sieveStage 2 i.val) := by
  intro i
  fin_cases i
  · exact maskStage2_0
  · exact stageMaskChecked_of_rows (p := 19) (by decide +kernel) order_two_masks_at_19
  · exact maskStage2_2
  · exact maskStage2_3
  · exact maskStage2_4
  · exact maskStage2_5
  · exact maskStage2_6
  · exact stageMaskChecked_of_rows (p := 43) (by decide +kernel) order_two_masks_at_43

private theorem three_stages : ∀ i : Fin 13, StageMaskChecked 3 (sieveStage 3 i.val) := by
  intro i
  fin_cases i
  · exact maskStage3_0
  · exact maskStage3_1
  · exact maskStage3_2
  · exact maskStage3_3
  · exact maskStage3_4
  · exact maskStage3_5
  · exact maskStage3_6
  · exact maskStage3_7
  · exact maskStage3_8
  · exact maskStage3_9
  · exact maskStage3_10
  · exact maskStage3_11
  · exact stageMaskChecked_of_rows (p := 67) (by decide +kernel) order_three_masks_at_67

theorem order_two_masks_proved : MaskChecks 2 packedTwo := by
  apply covers_stages
  intro i
  simpa only [sieveStage,if_true,if_pos (show (2 : ℕ) = 2 from rfl),Array.getElem?_eq_getElem i.isLt,Option.getD_some] using
    two_stages ⟨i.val,i.isLt⟩

theorem order_three_masks_proved : MaskChecks 3 packedThree := by
  apply covers_stages
  intro i
  simpa only [sieveStage,if_neg (by decide : (3 : ℕ) ≠ 2),
    Array.getElem?_eq_getElem i.isLt,Option.getD_some] using
    three_stages ⟨i.val,i.isLt⟩

#print axioms order_two_masks_proved
#print axioms order_three_masks_proved

end EffectiveHeights.RankOne.Sieve
