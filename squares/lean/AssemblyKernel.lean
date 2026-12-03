import ChartNormalization
import ShortRows

namespace Squares22

/-- The sole norm-four stage has smooth middles on both axes. -/
theorem charts19_smooth {cfg : Chart} (h : cfg ∈ families 19) :
    singularIndex 19 cfg = none ∧ swapSteps cfg ∈ families 19 := by
  have check : (families 19).all (fun c =>
      (singularIndex 19 c).isNone && (families 19).contains (swapSteps c)) = true := by
    decide +kernel
  simpa using List.all_eq_true.mp check cfg h

/-- The written bound is two. The kernel pair cover admits the weaker bound
four, and its only local group-law input is at the smooth stage 19. -/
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
  progression : ∀ (B : Board) (r : RelationRow), Primitive B.m B.D B.S →
    GroupProgressionShape r → relationSum B.mark r ≠ 0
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
    · exact H.progression B r hB (Or.inl h) hr
    · exact H.progression B r hB (Or.inr h) hr
  simp [Squares22.preliminary,h₄,h₃,hshape]

theorem no_board_22_kernel (H : HeightInputs22') :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.Rank22 := by
  rintro ⟨B,hB,hRank⟩
  obtain ⟨r,t,hr,ht,hpr,hpt,hbr,hbt⟩ := H.shortRows B hB hRank
  have hBT := B.primitive_transpose hB
  have hqr := row_mem_profiles hpr hbr (H.preliminary B r hB hpr hr hbr)
  have hqt := row_mem_profiles hpt hbt (H.preliminary B.transpose t hBT hpt ht hbt)
  obtain ⟨p,hp,hno⟩ := cover4 hqr hqt
  have hp19 : p = 19 := by simpa [smallStages] using hp
  subst p
  obtain ⟨cfg,hfam,hcfg⟩ := normalize_small_stages B r t hB hp
  exact hno cfg hfam ⟨H.reduction19 B r t cfg hB hr hbr hfam hcfg,
    H.reduction19 B.transpose t r (swapSteps cfg) hBT ht hbt (charts19_smooth hfam).2 hcfg.transpose⟩

#print axioms charts19_smooth
#print axioms HeightInputs22'.preliminary
#print axioms no_board_22_kernel

end Squares22
