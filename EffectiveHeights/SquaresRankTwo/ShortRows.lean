module

public import EffectiveHeights.SquaresRankTwo.Assembly
public import EffectiveHeights.SquaresRankTwo.Progression
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

@[expose] public section

namespace EffectiveHeights.Squares22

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

private theorem mark_x_ne (B : Board) {i j : Fin 3} (hij : i ≠ j) :
    X (B.mark i) ≠ X (B.mark j) := by
  change (middle B.m B.S i : ℚ) ≠ (middle B.m B.S j : ℚ)
  intro h
  have h' : middle B.m B.S i = middle B.m B.S j := by exact_mod_cast h
  have hs := B.stepS_pos
  fin_cases i <;> fin_cases j
  all_goals first
    | exact (hij rfl).elim
    | norm_num [middle, offset] at h'; omega

private theorem marks_ne_of_unit_pair (B : Board) {i j : Fin 3} (hne : i ≠ j)
    {a b : ℤ} (ha : a.natAbs = 1) (hb : b.natAbs = 1) : a • B.mark i+b • B.mark j ≠ 0 := by
  intro h
  apply mark_x_ne B hne
  exact WeierstrassCurve.Affine.Point.X_eq_iff.mpr (unit_pair_eq_or_neg ha hb h)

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

private theorem board_mark_double (B : Board) (i : Fin 3) : IsDouble (B.mark i) := by
  have hd : (B.D : ℚ) ≠ 0 := by exact_mod_cast B.stepD_pos.ne'
  have square (j : Fin 3) : 0 < (cell B.m B.D B.S i j : ℚ) ∧
      IsSquare (cell B.m B.D B.S i j : ℚ) := by
    have h : (cell B.m B.D B.S i j : ℚ) = (B.root i j : ℚ)^2 := by
      exact_mod_cast (B.square_eq i j).symm
    rw [h]
    have hr : 0 < (B.root i j : ℚ) := by exact_mod_cast B.root_pos i j
    exact ⟨pow_pos hr _, IsSquare.sq _⟩
  have split : PositiveSplit (B.D : ℚ) (middle B.m B.S i : ℚ) := by
    refine ⟨?_, ?_, ?_⟩
    · simpa [cell, offset] using square 1
    · simpa [cell, offset, sub_eq_add_neg] using square 0
    · simpa [cell, offset] using square 2
  exact double_of_positive_split hd split _

private theorem mark_x_in_ap (B : Board) {i j k : Fin 3}
    (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    InAP (X (B.mark j)) (X (B.mark i)) (X (B.mark k)) := by
  change InAP (middle B.m B.S j : ℚ) (middle B.m B.S i : ℚ) (middle B.m B.S k : ℚ)
  fin_cases i <;> fin_cases j <;> fin_cases k
  all_goals first
    | exact (hij rfl).elim
    | exact (hik rfl).elim
    | exact (hjk rfl).elim
    | norm_num [InAP, middle, offset]; ring_nf; simp

private theorem no_signed_double (B : Board) {i j k : Fin 3}
    (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) {a b : ℤ}
    (ha : a.natAbs = 1) (hb : b.natAbs = 1) :
    a • B.mark j + b • B.mark k ≠ B.mark i + B.mark i := by
  have hd : (B.D : ℚ) ≠ 0 := by exact_mod_cast B.stepD_pos.ne'
  have hfinite (l : Fin 3) : B.mark l ≠ 0 := WeierstrassCurve.Affine.Point.some_ne_zero _
  have hs (c : ℤ) (hc : c.natAbs = 1) (l : Fin 3) :
      IsDouble (c • B.mark l) ∧ c • B.mark l ≠ 0 ∧ X (c • B.mark l) = X (B.mark l) := by
    obtain ⟨R, hR⟩ := board_mark_double B l
    rcases Int.natAbs_eq_iff.mp hc with rfl | rfl
    · exact ⟨by simpa using board_mark_double B l, by simpa using hfinite l, by simp⟩
    · have hminus : (-(1 : ℤ)) • B.mark l = -R + -R := by
        rw [neg_one_zsmul, hR, neg_add]
      exact ⟨⟨-R, hminus⟩, by simpa using hfinite l, by simp⟩
  obtain ⟨_, hj, xj⟩ := hs a ha j
  obtain ⟨hkDouble, hk, xk⟩ := hs b hb k
  exact no_group_progression hd (board_mark_double B i) hkDouble hj (hfinite i) hk
    (by rw [xk]; exact mark_x_ne B hik.symm)
    (by rw [xj, xk]; exact mark_x_in_ap B hij hik hjk)

/-- Every signed relation of magnitude shape (1,1,2) is excluded on either axis,
by the 3-adic obstruction for arithmetic progressions of double abscissae. -/
theorem no_progression_axis (B : Board) (r : RelationRow) (h : GroupProgressionShape r) :
    relationSum B.mark r ≠ 0 := by
  intro hr
  have exclude (i j k : Fin 3) (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k)
      (hi : (r i).natAbs = 2) (hj : (r j).natAbs = 1) (hk : (r k).natAbs = 1)
      (hsum : r j • B.mark j + r k • B.mark k + r i • B.mark i = 0) : False := by
    have he := eq_neg_of_add_eq_zero_left hsum
    rw [← neg_zsmul] at he
    rcases Int.natAbs_eq_iff.mp hi with hpos | hneg
    · have h' := congrArg (fun P => -P) he
      simp only [neg_add, ← neg_zsmul, neg_neg] at h'
      rw [show r i = (2 : ℤ) from hpos, two_zsmul] at h'
      exact no_signed_double B hij hik hjk (by simpa using hj : (-r j).natAbs = 1)
        (by simpa using hk : (-r k).natAbs = 1) h'
    · apply no_signed_double B hij hik hjk hj hk
      have htwo : -r i = (2 : ℤ) := by rw [hneg]; rfl
      rwa [htwo, two_zsmul] at he
  unfold GroupProgressionShape at h
  rcases le_or_gt (r 0).natAbs (r 2).natAbs with hle | hgt
  · simp only [rowProfile, min_eq_left hle, max_eq_right hle, Prod.mk.injEq] at h
    rcases h with ⟨h0,h1,h2⟩ | ⟨h0,h1,h2⟩
    · exact exclude 2 0 1 (by decide) (by decide) (by decide) h2 h0 h1 hr
    · exact exclude 1 0 2 (by decide) (by decide) (by decide) h1 h0 h2
        (by simpa only [relationSum, add_right_comm] using hr)
  · simp only [rowProfile, min_eq_right hgt.le, max_eq_left hgt.le, Prod.mk.injEq] at h
    rcases h with ⟨h2,h1,h0⟩ | ⟨h2,h1,h0⟩
    · exact exclude 0 1 2 (by decide) (by decide) (by decide) h0 h1 h2
        (by simpa only [relationSum, add_assoc, add_comm] using hr)
    · exact exclude 1 0 2 (by decide) (by decide) (by decide) h1 h0 h2
        (by simpa only [relationSum, add_right_comm] using hr)

/-- The sharper written bound gives a second assembly needing just one short relation
and dyadic parity. -/
structure HeightInputs22Short : Prop where
  shortRow : ∀ B : Board, Primitive B.m B.D B.S → B.Rank22 → 24 ≤ B.e.natAbs →
    ∃ r : RelationRow, relationSum B.mark r = 0 ∧ PrimitiveRow r ∧ ∀ i, (r i).natAbs ≤ 2
  parity : ∀ (B : Board) (r : RelationRow), Primitive B.m B.D B.S →
    relationSum B.mark r = 0 → (r 0+r 1+r 2) % 2 = 0

theorem no_board_22_short_of_floor (H : HeightInputs22Short)
    (floor : ∀ B : Board, 24 ≤ B.e.natAbs) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.Rank22 := by
  rintro ⟨B,hB,hRank⟩
  obtain ⟨r,hr,hp,hb⟩ := H.shortRow B hB hRank (floor B)
  rcases norm_two_shapes r hb hp (H.parity B r hB hr) with hu | hg
  · exact no_unit_pair_axis B r hu hr
  · exact no_progression_axis B r hg hr

end EffectiveHeights.Squares22
