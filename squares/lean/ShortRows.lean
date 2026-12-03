import Assembly

namespace Squares22

def UnitPairShape (r : RelationRow) : Prop :=
  r 0 = 0 ∧ (r 1).natAbs = 1 ∧ (r 2).natAbs = 1 ∨
  r 1 = 0 ∧ (r 0).natAbs = 1 ∧ (r 2).natAbs = 1 ∨
  r 2 = 0 ∧ (r 0).natAbs = 1 ∧ (r 1).natAbs = 1

def GroupProgressionShape (r : RelationRow) : Prop :=
  rowProfile r = (1,1,2) ∨ rowProfile r = (1,2,1)

theorem unit_pair_shape_of_profile (r : RelationRow)
    (h : rowProfile r = (0,1,1) ∨ rowProfile r = (1,0,1)) : UnitPairShape r := by
  rcases le_or_gt (r 0).natAbs (r 2).natAbs with hle | hgt
  · simp only [rowProfile, min_eq_left hle, max_eq_right hle, Prod.mk.injEq,
      Int.natAbs_eq_zero] at h
    rcases h with ⟨h0,h1,h2⟩ | ⟨h0,h1,h2⟩
    · exact Or.inl ⟨h0,h1,h2⟩
    · exact Or.inr (Or.inl ⟨h1,h0,h2⟩)
  · simp only [rowProfile, min_eq_right hgt.le, max_eq_left hgt.le, Prod.mk.injEq,
      Int.natAbs_eq_zero] at h
    rcases h with ⟨h0,h1,h2⟩ | ⟨h0,h1,h2⟩
    · exact Or.inr (Or.inr ⟨h0,h2,h1⟩)
    · exact Or.inr (Or.inl ⟨h1,h2,h0⟩)

private def signedRow (a b c : Fin 5) : RelationRow :=
  fun i => if i = 0 then (a.val : ℤ)-2 else if i = 1 then (b.val : ℤ)-2 else (c.val : ℤ)-2

private theorem checked_norm_two_shapes : ∀ a b c : Fin 5,
    let r := signedRow a b c
    PrimitiveRow r → (r 0+r 1+r 2) % 2 = 0 → UnitPairShape r ∨ GroupProgressionShape r := by
  unfold PrimitiveRow UnitPairShape GroupProgressionShape
  decide +kernel

theorem norm_two_shapes (r : RelationRow) (hb : ∀ i, (r i).natAbs ≤ 2)
    (hp : PrimitiveRow r) (he : (r 0+r 1+r 2) % 2 = 0) :
    UnitPairShape r ∨ GroupProgressionShape r := by
  have encode (i : Fin 3) : ∃ f : Fin 5, r i = (f.val : ℤ)-2 := by
    have h := hb i
    refine ⟨⟨(r i+2).toNat, by omega⟩,?_⟩
    change r i = ((r i+2).toNat : ℤ)-2
    rw [Int.toNat_of_nonneg (by omega)]
    omega
  obtain ⟨a,ha⟩ := encode 0
  obtain ⟨b,hb⟩ := encode 1
  obtain ⟨c,hc⟩ := encode 2
  have eq : r = signedRow a b c := by
    funext i
    fin_cases i
    · simpa [signedRow] using ha
    · simpa [signedRow] using hb
    · simpa [signedRow] using hc
  rw [eq] at hp he ⊢
  exact checked_norm_two_shapes a b c hp he

private theorem unit_pair_eq_or_neg {G : Type*} [AddCommGroup G] {P Q : G} {a b : ℤ}
    (ha : a.natAbs = 1) (hb : b.natAbs = 1) (h : a • P + b • Q = 0) :
    P = Q ∨ P = -Q := by
  rcases Int.natAbs_eq_iff.mp ha with rfl | rfl <;>
    rcases Int.natAbs_eq_iff.mp hb with rfl | rfl <;> norm_num at h
  · exact Or.inr (eq_neg_of_add_eq_zero_left h)
  · exact Or.inl (sub_eq_zero.mp (by simpa [sub_eq_add_neg] using h))
  · exact Or.inl (sub_eq_zero.mp (by simpa [sub_eq_add_neg,add_comm] using h)).symm
  · exact Or.inr (by simpa using congrArg (fun x : G => -x) (eq_neg_of_add_eq_zero_left h))

private theorem marks_ne_of_unit_pair (B : Board) {i j : Fin 3} (hne : i ≠ j)
    {a b : ℤ} (ha : a.natAbs = 1) (hb : b.natAbs = 1) : a • B.mark i+b • B.mark j ≠ 0 := by
  intro h
  have hx : (middle B.m B.S i : ℚ) = (middle B.m B.S j : ℚ) := by
    apply WeierstrassCurve.Affine.Point.X_eq_iff.mpr
    exact unit_pair_eq_or_neg ha hb h
  have hxx : middle B.m B.S i = middle B.m B.S j := by exact_mod_cast hx
  have hs := B.stepS_pos
  fin_cases i <;> fin_cases j
  all_goals first
    | exact (hne rfl).elim
    | (norm_num [middle,offset] at hxx; omega)

theorem no_unit_pair_axis (B : Board) (r : RelationRow) (h : UnitPairShape r) :
    relationSum B.mark r ≠ 0 := by
  intro hr
  rcases h with ⟨hz,ha,hb⟩ | ⟨hz,ha,hb⟩ | ⟨hz,ha,hb⟩
  · exact marks_ne_of_unit_pair B (by decide : (1 : Fin 3) ≠ 2) ha hb
      (by simpa [relationSum,hz] using hr)
  · exact marks_ne_of_unit_pair B (by decide : (0 : Fin 3) ≠ 2) ha hb
      (by simpa [relationSum,hz] using hr)
  · exact marks_ne_of_unit_pair B (by decide : (0 : Fin 3) ≠ 1) ha hb
      (by simpa [relationSum,hz] using hr)

/-- The sharper written bound gives a second assembly needing just one axis,
dyadic parity and the 3-adic group-progression obstruction. -/
structure HeightInputs22Short : Prop where
  shortRow : ∀ B : Board, Primitive B.m B.D B.S → B.Rank22 → 24 ≤ B.e.natAbs →
    ∃ r : RelationRow, relationSum B.mark r = 0 ∧ PrimitiveRow r ∧ ∀ i, (r i).natAbs ≤ 2
  parity : ∀ (B : Board) (r : RelationRow), Primitive B.m B.D B.S →
    relationSum B.mark r = 0 → (r 0+r 1+r 2) % 2 = 0
  progression : ∀ (B : Board) (r : RelationRow), Primitive B.m B.D B.S →
    GroupProgressionShape r → relationSum B.mark r ≠ 0

theorem no_board_22_short_of_floor (H : HeightInputs22Short)
    (floor : ∀ B : Board, 24 ≤ B.e.natAbs) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.Rank22 := by
  rintro ⟨B,hB,hRank⟩
  obtain ⟨r,hr,hp,hb⟩ := H.shortRow B hB hRank (floor B)
  rcases norm_two_shapes r hb hp (H.parity B r hB hr) with hu | hg
  · exact no_unit_pair_axis B r hu hr
  · exact H.progression B r hB hg hr

#print axioms unit_pair_shape_of_profile
#print axioms norm_two_shapes
#print axioms no_unit_pair_axis
#print axioms no_board_22_short_of_floor

end Squares22
