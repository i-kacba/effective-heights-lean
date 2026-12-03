module

public import EffectiveHeights.SquaresRankTwo.ChartNormalization
public import EffectiveHeights.SquaresRankTwo.ShortRows
public import EffectiveHeights.SquaresRankTwo.SmallCover

@[expose] public section

namespace EffectiveHeights.Squares22

/-- The kernel pair cover uses rows of norm at most four, their signed-sum
congruences, and the smooth local test modulo 19. -/
structure HeightInputs22' : Prop where
  shortRows : ∀ B : Board, Primitive B.m B.D B.S → B.Rank22 →
    ∃ r t : RelationRow,
      relationSum B.mark r = 0 ∧ relationSum B.transpose.mark t = 0 ∧
      PrimitiveRow r ∧ PrimitiveRow t ∧ (∀ i, (r i).natAbs ≤ 4) ∧ (∀ i, (t i).natAbs ≤ 4)
  signedSums : ∀ (B : Board) (r : RelationRow),
    Primitive B.m B.D B.S → PrimitiveRow r → relationSum B.mark r = 0 →
    (∀ i, (r i).natAbs ≤ 4) →
    (orientations (rowProfile r)).any (fun u => signedSum u % 4 == 0) = true ∧
    (orientations (rowProfile r)).any (fun u => signedSum u % 3 == 0) = true
  reduction19 : ∀ (B : Board) (r t : RelationRow) (cfg : Chart),
    Primitive B.m B.D B.S → relationSum B.mark r = 0 →
    (∀ i, (r i).natAbs ≤ 4) → cfg ∈ families 19 → ChartLift B r t 19 cfg →
    Allowed 4 19 cfg (rowProfile r) = true

theorem HeightInputs22'.preliminary (H : HeightInputs22') (B : Board) (r : RelationRow)
    (hB : Primitive B.m B.D B.S) (hpr : PrimitiveRow r) (hr : relationSum B.mark r = 0)
    (hb : ∀ i, (r i).natAbs ≤ 4) : preliminary (rowProfile r) = true := by
  obtain ⟨h₄,h₃⟩ := H.signedSums B r hB hpr hr hb
  have hshape : rowProfile r ∉ ([(0,1,1),(1,0,1),(1,1,2),(1,2,1)] : List Profile) := by
    intro h
    simp only [List.mem_cons,List.not_mem_nil,or_false] at h
    rcases h with h | h | h | h
    · exact no_unit_pair_axis B r (unit_pair_shape_of_profile r (Or.inl h)) hr
    · exact no_unit_pair_axis B r (unit_pair_shape_of_profile r (Or.inr h)) hr
    · exact no_progression_axis B r (Or.inl h) hr
    · exact no_progression_axis B r (Or.inr h) hr
  simp [EffectiveHeights.Squares22.preliminary,h₄,h₃,hshape]

theorem no_board_22_kernel (H : HeightInputs22') :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.Rank22 := by
  rintro ⟨B,hB,hRank⟩
  obtain ⟨r,t,hr,ht,hpr,hpt,hbr,hbt⟩ := H.shortRows B hB hRank
  have hBT := B.primitive_transpose hB
  have hqr := row_mem_profiles hpr hbr (H.preliminary B r hB hpr hr hbr)
  have hqt := row_mem_profiles hpt hbt (H.preliminary B.transpose t hBT hpt ht hbt)
  obtain ⟨cfg,hfam,hcfg⟩ := normalize_chart B r t hB (by decide : 5 ≤ 19) checked19
  exact cover4_at19 hqr hqt hfam ⟨H.reduction19 B r t cfg hB hr hbr hfam hcfg,
    H.reduction19 B.transpose t r (swapSteps cfg) hBT ht hbt (charts19_smooth hfam).2 hcfg.transpose⟩

end EffectiveHeights.Squares22
