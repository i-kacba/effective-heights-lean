import Reduction
import Mathlib.LinearAlgebra.Dimension.Basic

namespace Squares22

def Board.transpose (B : Board) : Board where
  e := B.e
  D := B.S
  S := B.D
  center_pos := B.center_pos
  stepD_pos := B.stepS_pos
  stepS_pos := B.stepD_pos
  steps_lt := by simpa [add_comm] using B.steps_lt
  root i j := B.root j i
  root_pos i j := B.root_pos j i
  square_eq i j := by
    rw [B.square_eq]
    unfold cell middle
    ring
  distinct := by
    rintro ⟨i,j⟩ ⟨k,l⟩ h
    have hswap (a b : Fin 3) : cell (B.e^2) B.S B.D a b = cell (B.e^2) B.D B.S b a := by
      unfold cell middle; ring
    dsimp only at h
    rw [hswap, hswap] at h
    have e : (j,i) = (l,k) := B.distinct h
    exact Prod.ext (congrArg Prod.snd e) (congrArg Prod.fst e)

theorem Board.primitive_transpose (B : Board) (h : Primitive B.m B.D B.S) :
    Primitive B.transpose.m B.transpose.D B.transpose.S := by
  simpa [Primitive, Board.transpose, Board.m, Int.gcd_comm B.S B.D] using h

theorem Board.two_small_on_S (B : Board) (hp : Primitive B.m B.D B.S) :
    ∃ i j : Fin 3, i ≠ j ∧ (content B.m B.S B.D i : ℤ) ^ 2 ≤ B.S ∧
      (content B.m B.S B.D j : ℤ) ^ 2 ≤ B.S :=
  B.transpose.two_small_on_D (B.primitive_transpose hp)

noncomputable def Board.mark (B : Board) (i : Fin 3) : (congruentCurve (B.D : ℚ)).Point :=
  .some (x := (middle B.m B.S i : ℚ)) (y := ((B.root i 0 * B.root i 1 * B.root i 2 : ℤ) : ℚ))
    (congruent_smooth (by
      push_cast
      exact_mod_cast B.mark_equation i) (Or.inl (by exact_mod_cast B.stepD_pos.ne')))

noncomputable def Board.axisRank (B : Board) : ℕ :=
  Module.finrank ℤ (AddSubgroup.closure (Set.range B.mark))

def Board.Rank22 (B : Board) : Prop := B.axisRank = 2 ∧ B.transpose.axisRank = 2

abbrev RelationRow := Fin 3 → ℤ

def reverseEndpoints (r : RelationRow) : Bool := (r 2).natAbs < (r 0).natAbs

def reflectedIndex (r : RelationRow) (i : Fin 3) : Fin 3 :=
  if reverseEndpoints r then i.rev else i

def rowProfile (r : RelationRow) : Profile :=
  (min (r 0).natAbs (r 2).natAbs, (r 1).natAbs, max (r 0).natAbs (r 2).natAbs)

def PrimitiveRow (r : RelationRow) : Prop := Nat.gcd (Nat.gcd (r 0).natAbs (r 1).natAbs) (r 2).natAbs = 1

theorem profile_coeff_eq (r : RelationRow) (i : Fin 3) :
    profileCoeff (rowProfile r) i = (r (reflectedIndex r i)).natAbs := by
  rcases le_or_gt (r 0).natAbs (r 2).natAbs with h | h
  · fin_cases i <;> simp [profileCoeff,rowProfile,reflectedIndex,reverseEndpoints,not_lt.mpr h,
      min_eq_left h,max_eq_right h]
  · fin_cases i <;> simp [profileCoeff,rowProfile,reflectedIndex,reverseEndpoints,h,
      min_eq_right h.le,max_eq_left h.le,Fin.rev]

theorem row_mem_profiles {r : RelationRow} {bound : ℕ} (hp : PrimitiveRow r)
    (hb : ∀ i, (r i).natAbs ≤ bound) (ht : preliminary (rowProfile r) = true) :
    rowProfile r ∈ profiles bound := by
  apply mem_profiles (le_trans (min_le_left ..) (hb 0)) (hb 1) (max_le (hb 0) (hb 2))
    (min_le_max ..) _ ht
  rcases le_or_gt (r 0).natAbs (r 2).natAbs with h | h
  · simpa [min_eq_left h,max_eq_right h,PrimitiveRow] using hp
  · rw [min_eq_right h.le,max_eq_left h.le]
    unfold PrimitiveRow at hp
    simpa [Nat.gcd_comm, Nat.gcd_left_comm, Nat.gcd_assoc] using hp

def chartModulus (p : ℕ) : ℕ := if p = 2 then 128 else if p = 3 then 9 else p

def reflectedStep (r : RelationRow) (step : ℤ) : ℤ := if reverseEndpoints r then -step else step

/-- The table is first reflected to order the relation magnitudes, then divided
by a unit square. `r` orders the row middles, hence reflects the step `S`. -/
structure ChartLift (B : Board) (r t : RelationRow) (p : ℕ) (cfg : Chart) : Prop where
  scaled : ∃ unit : ℤ, Int.gcd unit (chartModulus p : ℤ) = 1 ∧
    (chartModulus p : ℤ) ∣ B.m - unit^2 * cfg.1 ∧
    (chartModulus p : ℤ) ∣ reflectedStep t B.D - unit^2 * cfg.2.1 ∧
    (chartModulus p : ℤ) ∣ reflectedStep r B.S - unit^2 * cfg.2.2

theorem ChartLift.singular_scale {B : Board} {r t : RelationRow} {p : ℕ} {cfg : Chart}
    (h : ChartLift B r t p cfg) (hB : Primitive B.m B.D B.S) (hp : p ∈ primeStages)
    {i : Fin 3} (hi : singularIndex p cfg = some i) :
    Nonempty (SingularScale B p (reflectedIndex r i)) := by
  obtain ⟨hp5,hd,hm⟩ := singularIndex_data hi
  obtain ⟨u,_,h₁,h₂,h₃⟩ := h.scaled
  have he : chartModulus p = p := by simp [chartModulus, show p ≠ 2 by omega, show p ≠ 3 by omega]
  rw [he] at h₁ h₂ h₃
  have hD : (p : ℤ) ∣ B.D := by
    simp only [hd, Nat.cast_zero, mul_zero, sub_zero] at h₂
    unfold reflectedStep at h₂
    split at h₂ <;> simpa using h₂
  have hmid : (p : ℤ) ∣ B.m + offset i * reflectedStep r B.S := by
    have a := dvd_add h₁ (dvd_mul_of_dvd_right h₃ (offset i))
    have b := dvd_mul_of_dvd_right hm (u^2)
    rw [show B.m + offset i * reflectedStep r B.S =
      (B.m - u^2 * cfg.1) + offset i * (reflectedStep r B.S - u^2 * cfg.2.2) +
        u^2 * ((cfg.1 : ℤ) + offset i * cfg.2.2) by ring]
    exact dvd_add a b
  have hmid' : (p : ℤ) ∣ middle B.m B.S (reflectedIndex r i) := by
    by_cases hrev : reverseEndpoints r = true
    · fin_cases i <;> simpa [middle,reflectedIndex,reflectedStep,hrev,offset,Fin.rev] using hmid
    · have hf : reverseEndpoints r = false := Bool.eq_false_of_not_eq_true hrev
      simpa [middle,reflectedIndex,reflectedStep,hf] using hmid
  exact Squares22.singular_scale B hB (prime_stages_prime hp) hp5 hD hmid'

/-- Standard smooth reduction on an integral model, composed with scaling.
The source is a subgroup of the original rational point group containing the
three marks. `image` is a cusp point of order `p` or a good-reduction double
whose order divides one of the two finite double-group sizes. -/
structure SmoothReductionInput (B : Board) (p : ℕ) (i : Fin 3) where
  domain : AddSubgroup (congruentCurve (B.D : ℚ)).Point
  contains : ∀ j, B.mark j ∈ domain
  target : Type
  [targetGroup : AddCommGroup target]
  reduce : domain →+ target
  other_zero : ∀ j, j ≠ i → reduce ⟨B.mark j, contains j⟩ = 0
  order_gt_one : 1 < addOrderOf (reduce ⟨B.mark i, contains i⟩)
  order_case : let o := addOrderOf (reduce ⟨B.mark i, contains i⟩)
    o = p ∨ (0 < (doubleSizes p).1 ∧ o ∣ (doubleSizes p).1) ∨
      (0 < (doubleSizes p).2 ∧ o ∣ (doubleSizes p).2)

theorem singular_test_from_reduction (B : Board) (p : ℕ) (i : Fin 3) (r : RelationRow)
    (h : relationSum B.mark r = 0) (R : SmoothReductionInput B p i) :
    singularTest p (doubleSizes p) (r i).natAbs = true := by
  let : AddCommGroup R.target := R.targetGroup
  let P : Fin 3 → R.domain := fun j => ⟨B.mark j, R.contains j⟩
  have h' : relationSum P r = 0 := by
    apply Subtype.ext
    exact h
  have hd := singular_order_dvd R.reduce P r i h' R.other_zero
  let o := addOrderOf (R.reduce (P i))
  have ho : o ∣ (r i).natAbs := Int.ofNat_dvd_left.mp hd
  unfold singularTest
  rcases R.order_case with hc | ⟨hpos,hc⟩ | ⟨hpos,hc⟩
  · have hp : p ∣ (r i).natAbs := hc ▸ ho
    simp [Nat.mod_eq_zero_of_dvd hp]
  · have hi : 1 < Nat.gcd (r i).natAbs (doubleSizes p).1 :=
      lt_of_lt_of_le R.order_gt_one (Nat.le_of_dvd (Nat.gcd_pos_of_pos_right _ hpos) (Nat.dvd_gcd ho hc))
    simp [hi]
  · have hi : 1 < Nat.gcd (r i).natAbs (doubleSizes p).2 :=
      lt_of_lt_of_le R.order_gt_one (Nat.le_of_dvd (Nat.gcd_pos_of_pos_right _ hpos) (Nat.dvd_gcd ho hc))
    simp [hi]

structure ReductionInputs22 : Prop where
  preliminary : ∀ (B : Board) (r : RelationRow),
    Primitive B.m B.D B.S → PrimitiveRow r → relationSum B.mark r = 0 →
    preliminary (rowProfile r) = true
  normalization : ∀ (B : Board) (r t : RelationRow) (p : ℕ),
    Primitive B.m B.D B.S → p ∈ primeStages → ∃ cfg ∈ families p, ChartLift B r t p cfg
  nonsingular : ∀ (B : Board) (r t : RelationRow) (bound p : ℕ) (cfg : Chart),
    Primitive B.m B.D B.S → relationSum B.mark r = 0 →
    (∀ i, (r i).natAbs ≤ bound) → p ∈ primeStages → ChartLift B r t p cfg →
    singularIndex p cfg = none → Allowed bound p cfg (rowProfile r) = true
  singular : ∀ (B : Board) (r t : RelationRow) (p : ℕ) (cfg : Chart) (i : Fin 3),
    Primitive B.m B.D B.S → p ∈ primeStages → ChartLift B r t p cfg →
    singularIndex p cfg = some i → SingularScale B p (reflectedIndex r i) →
    Nonempty (SmoothReductionInput B p (reflectedIndex r i))

theorem ChartLift.transpose {B : Board} {r t : RelationRow} {p : ℕ} {cfg : Chart}
    (h : ChartLift B r t p cfg) :
    ChartLift B.transpose t r p (swapSteps cfg) := by
  obtain ⟨u,hu,hm,hd,hs⟩ := h.scaled
  exact ⟨u,hu,hm,hs,hd⟩

theorem axis_allowed (R : ReductionInputs22) (B : Board) (r t : RelationRow) (bound p : ℕ) (cfg : Chart)
    (hB : Primitive B.m B.D B.S) (hr : relationSum B.mark r = 0)
    (hb : ∀ i, (r i).natAbs ≤ bound) (hp : p ∈ primeStages) (hc : ChartLift B r t p cfg) :
    Allowed bound p cfg (rowProfile r) = true := by
  cases hidx : singularIndex p cfg with
  | none => exact R.nonsingular B r t bound p cfg hB hr hb hp hc hidx
  | some i =>
    obtain ⟨scale⟩ := hc.singular_scale hB hp hidx
    obtain ⟨data⟩ := R.singular B r t p cfg i hB hp hc hidx scale
    apply allowed_of_singularTest hidx
    rw [profile_coeff_eq]
    exact singular_test_from_reduction B p (reflectedIndex r i) r hr data

/-- All non-finite arithmetic inputs used in the sector exclusion. The short
rows field is the output of the coupled height and rank argument. -/
structure HeightInputs22 : Prop where
  shortRows : ∀ B : Board, Primitive B.m B.D B.S → B.Rank22 →
    ∃ r t : RelationRow,
      relationSum B.mark r = 0 ∧ relationSum B.transpose.mark t = 0 ∧
      PrimitiveRow r ∧ PrimitiveRow t ∧ (∀ i, (r i).natAbs ≤ 23) ∧ (∀ i, (t i).natAbs ≤ 23)
  reduction : ReductionInputs22

theorem board_relations_allowed (R : ReductionInputs22) (B : Board) (r t : RelationRow)
    (bound p : ℕ) (hB : Primitive B.m B.D B.S) (hp : p ∈ primeStages)
    (hr : relationSum B.mark r = 0) (ht : relationSum B.transpose.mark t = 0)
    (hbr : ∀ i, (r i).natAbs ≤ bound) (hbt : ∀ i, (t i).natAbs ≤ bound) :
    CompatibleAt bound p (rowProfile r) (rowProfile t) := by
  obtain ⟨cfg,hfam,hcfg⟩ := R.normalization B r t p hB hp
  exact ⟨cfg, hfam, axis_allowed R B r t bound p cfg hB hr hbr hp hcfg,
    axis_allowed R B.transpose t r bound p (swapSteps cfg) (B.primitive_transpose hB) ht hbt hp
      hcfg.transpose⟩

theorem no_board_22 {bound : ℕ} (hbound : 23 ≤ bound) (cover : Cover bound) (H : HeightInputs22) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.Rank22 := by
  rintro ⟨B,hB,hRank⟩
  obtain ⟨r,t,hr,ht,hpr,hpt,hbr,hbt⟩ := H.shortRows B hB hRank
  have hbr' : ∀ i, (r i).natAbs ≤ bound := fun i => (hbr i).trans hbound
  have hbt' : ∀ i, (t i).natAbs ≤ bound := fun i => (hbt i).trans hbound
  have hqr := row_mem_profiles hpr hbr' (H.reduction.preliminary B r hB hpr hr)
  have hqt := row_mem_profiles hpt hbt' (H.reduction.preliminary B.transpose t (B.primitive_transpose hB) hpt ht)
  obtain ⟨p,hp,hno⟩ := cover _ hqr _ hqt
  obtain ⟨cfg,hfam,ha,hb⟩ := board_relations_allowed H.reduction B r t bound p hB hp hr ht hbr' hbt'
  exact hno cfg hfam ⟨ha,hb⟩

#print axioms Board.two_small_on_S
#print axioms ChartLift.singular_scale
#print axioms axis_allowed
#print axioms board_relations_allowed
#print axioms no_board_22

end Squares22
