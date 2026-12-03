import EffectiveHeights.RankOne.LargeMask

namespace EffectiveHeights.RankOne.Sieve

def threeAt67 : PackedStage := packedThree[12]?.getD (0,#[])

private theorem saved_rows_67 :
    (List.range 67).filter (fun r => (threeAt67.2[r]?.join).isSome) = [27,40] := by
  decide +kernel

private def savedMask (r : ℕ) : ℕ := (threeAt67.2[r]?.join).getD 0
private def ordinates (r : ℕ) : Ordinates := ordinateTable 3 threeAt67.1 r

set_option Elab.async false

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
private theorem row_27_low :
    maskFor 3 threeAt67.1 (ordinates 27) ((cases 3).take 3809) =
      savedMask 27 % 2^3809 := by
  apply maskFor_of_parts (split := 1904)
  · simp [cases_three_count]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
private theorem row_27_high :
    maskFor 3 threeAt67.1 (ordinates 27) ((cases 3).drop 3809) =
      savedMask 27 / 2^3809 := by
  apply maskFor_of_parts (split := 1904)
  · simp [cases_three_count]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
private theorem row_40_low :
    maskFor 3 threeAt67.1 (ordinates 40) ((cases 3).take 3809) =
      savedMask 40 % 2^3809 := by
  apply maskFor_of_parts (split := 1904)
  · simp [cases_three_count]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
private theorem row_40_high :
    maskFor 3 threeAt67.1 (ordinates 40) ((cases 3).drop 3809) =
      savedMask 40 / 2^3809 := by
  apply maskFor_of_parts (split := 1904)
  · simp [cases_three_count]
  · decide +kernel
  · decide +kernel

theorem order_three_masks_at_67 (r : Fin 67) :
    directMaskRowMatches 3 threeAt67 r.val = true := by
  rcases hrow : threeAt67.2[r.val]?.join with _ | bits
  · simp [directMaskRowMatches,hrow]
  · have hm : r.val ∈ ([27,40] : List ℕ) := by
      rw [← saved_rows_67]
      exact List.mem_filter.mpr ⟨List.mem_range.mpr r.isLt,by simp [hrow]⟩
    simp only [List.mem_cons,List.mem_nil_iff,or_false] at hm
    have hs : 3809 ≤ (cases 3).length := by rw [cases_three_count]; decide
    rcases hm with he | he
    · rw [he] at hrow ⊢
      have hb : savedMask 27 = bits := by simp [savedMask,hrow]
      exact direct_mask_row_from_parts hrow hs (hb ▸ row_27_low) (hb ▸ row_27_high)
    · rw [he] at hrow ⊢
      have hb : savedMask 40 = bits := by simp [savedMask,hrow]
      exact direct_mask_row_from_parts hrow hs (hb ▸ row_40_low) (hb ▸ row_40_high)

#print axioms order_three_masks_at_67

end EffectiveHeights.RankOne.Sieve
