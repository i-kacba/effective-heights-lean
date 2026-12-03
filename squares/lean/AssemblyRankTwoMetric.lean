module

public import RankTwoLattice
public import EffectiveHeights.SquaresRankTwo.AssemblyShortKernel
public import Mathlib.Analysis.SpecialFunctions.Log.Basic

@[expose] public noncomputable section

namespace EffectiveHeights.Squares22

open BinaryLatticeForm

abbrev MarkedLattice (B : Board) := AddSubgroup.closure (Set.range B.mark)

def Board.markInLattice (B : Board) (i : Fin 3) : MarkedLattice B :=
  ⟨B.mark i, AddSubgroup.subset_closure (Set.mem_range_self i)⟩

/-- The common pole depth on the first marked axis in the written argument. -/
def Board.firstAxisDepth (B : Board) : ℝ :=
  Real.log ((B.D : ℝ) / ∏ i : Fin 3, (content B.m B.D B.S i : ℝ)) / 2

/-- Height estimates on a positive definite form in integral coordinates
of the marked subgroup. The upper and lower bounds are on squared length. -/
structure MarkedRankTwoForm (B : Board) where
  coordinates : MarkedLattice B ≃+ ℤ × ℤ
  form : BinaryLatticeForm
  upper : ∀ i, form.sqLength (coordinates (B.markInLattice i)) ≤
    (11091/10000 : ℝ) * Real.log (B.e.natAbs : ℝ)
  lower : ∀ v ≠ 0, B.firstAxisDepth ≤ form.sqLength v

/-- The geometric and analytic inputs before the short-relation conclusion.
The pairing estimates and spectral test supply the depth inequality. -/
structure RankTwoMetricInputs : Prop where
  markedForm : ∀ B : Board, Primitive B.m B.D B.S → B.Rank22 → 24 ≤ B.e.natAbs →
    Nonempty (MarkedRankTwoForm B)
  coupledDepth : ∀ B : Board, Primitive B.m B.D B.S → B.Rank22 → 24 ≤ B.e.natAbs →
    (4269/10000 : ℝ) * Real.log (B.e.natAbs : ℝ) < B.firstAxisDepth

private def determinantHom (w : ℤ × ℤ) : (ℤ × ℤ) →+ ℤ where
  toFun := minor w
  map_zero' := by simp [minor]
  map_add' x y := by simp only [minor,Prod.fst_add,Prod.snd_add]; ring

private theorem mark_generators {B : Board} (f : MarkedLattice B →+ ℤ)
    (hf : ∀ i, f (B.markInLattice i) = 0) (P : MarkedLattice B) : f P = 0 := by
  obtain ⟨P,hP⟩ := P
  induction hP using AddSubgroup.closure_induction with
  | mem P h =>
    obtain ⟨i,rfl⟩ := h
    exact hf i
  | zero => exact map_zero f
  | add x y hx hy hx' hy' =>
    change f (⟨x,hx⟩ + ⟨y,hy⟩) = 0
    rw [map_add, hx', hy', add_zero]
  | neg x hx hx' =>
    change f (-⟨x,hx⟩) = 0
    rw [map_neg, hx', neg_zero]

private theorem marked_minor_nonzero {B : Board} (M : MarkedRankTwoForm B) :
    ∃ i, minorRow (fun j => M.coordinates (B.markInLattice j)) i ≠ 0 := by
  let v (i : Fin 3) := M.coordinates (B.markInLattice i)
  by_contra! h
  change ∀ i, minorRow v i = 0 at h
  let f := (determinantHom (v 0)).comp M.coordinates.toAddMonoidHom
  have hm (i : Fin 3) : f (B.markInLattice i) = 0 := by
    change minor (v 0) (v i) = 0
    fin_cases i
    · change minor (v 0) (v 0) = 0
      unfold minor; ring
    · exact h 2
    · change minor (v 0) (v 2) = 0
      have h' : minor (v 2) (v 0) = 0 := h 1
      unfold minor at h' ⊢
      linear_combination -h'
  have hdet (u : ℤ × ℤ) : minor (v 0) u = 0 := by
    have H := mark_generators f hm (M.coordinates.symm u)
    simpa [f, determinantHom] using H
  have h₁ := hdet (0,1)
  have h₂ := hdet (1,0)
  simp only [minor,mul_zero,mul_one,sub_zero,zero_sub,neg_eq_zero] at h₁ h₂
  have hzero : v 0 = 0 := Prod.ext h₁ h₂
  have hz : B.markInLattice 0 = 0 := M.coordinates.injective (hzero.trans M.coordinates.map_zero.symm)
  have hx : B.mark 0 ≠ 0 := WeierstrassCurve.Affine.Point.some_ne_zero _
  exact hx (congrArg Subtype.val hz)

private theorem mark_relation_of_vector_relation {B : Board} (M : MarkedRankTwoForm B)
    {r : RelationRow}
    (h : vectorRelation (fun i => M.coordinates (B.markInLattice i)) r = 0) :
    relationSum B.mark r = 0 := by
  have hz : r 0 • B.markInLattice 0 + r 1 • B.markInLattice 1 + r 2 • B.markInLattice 2 = 0 := by
    apply M.coordinates.injective
    simpa only [map_add,map_zsmul,map_zero,vectorRelation] using h
  exact congrArg Subtype.val hz

/-- The metric and a lower bound on the depth give a short row on this axis. -/
theorem short_row_of_form {B : Board} (M : MarkedRankTwoForm B) (he : 24 ≤ B.e.natAbs)
    (hcoupled : (4269/10000 : ℝ) * Real.log (B.e.natAbs : ℝ) < B.firstAxisDepth) :
    ∃ r : RelationRow, relationSum B.mark r = 0 ∧ PrimitiveRow r ∧ ∀ i, (r i).natAbs ≤ 2 := by
  let L := Real.log (B.e.natAbs : ℝ)
  have hL : 0 < L := Real.log_pos (by exact_mod_cast (show 1 < B.e.natAbs by omega))
  have hμ : 0 < B.firstAxisDepth := lt_trans (by positivity) hcoupled
  obtain ⟨r,hrel,hprim,hb⟩ := M.form.rankTwo_exists_primitive_relation hμ M.lower M.upper
    (marked_minor_nonzero M)
  refine ⟨r,mark_relation_of_vector_relation M hrel,hprim,fun i => ?_⟩
  have hroot : 0 < Real.sqrt (3:ℝ) := Real.sqrt_pos.mpr (by norm_num)
  have hconst : 2*(11091/10000 : ℝ) < 3*Real.sqrt 3*(4269/10000) := by
    apply lt_of_pow_lt_pow_left₀ 2 (by positivity)
    rw [mul_pow (3*Real.sqrt (3:ℝ)), mul_pow (3:ℝ), Real.sq_sqrt (by norm_num)]
    norm_num
  have hnum := mul_lt_mul_of_pos_right hconst hL
  have hdeep := mul_lt_mul_of_pos_left hcoupled (show 0 < 3*Real.sqrt 3 by positivity)
  have hlt : 2*((11091/10000 : ℝ)*L)/(Real.sqrt 3*B.firstAxisDepth) < 3 := by
    apply (div_lt_iff₀ (mul_pos hroot hμ)).mpr
    change (4269/10000 : ℝ)*L < B.firstAxisDepth at hcoupled
    change 3*Real.sqrt 3*((4269/10000 : ℝ)*L) < 3*Real.sqrt 3*B.firstAxisDepth at hdeep
    simpa only [mul_assoc] using hnum.trans (by simpa only [mul_assoc] using hdeep)
  have hb' : (r i).natAbs < 3 := by exact_mod_cast (hb i).trans_lt hlt
  omega

/-- The explicit metric and coupling bounds imply the former short-row input. -/
theorem shortRowHeightInput_of_rankTwo_metric (I : RankTwoMetricInputs) :
    ShortRowHeightInput Board.Rank22 := by
  intro B hB hr he
  obtain ⟨M⟩ := I.markedForm B hB hr he
  exact short_row_of_form M he (I.coupledDepth B hB hr he)

/-- Rank-two board exclusion with a positive definite marked metric and a
coupled depth estimate as the explicit inputs. -/
theorem no_board_22_of_rankTwo_metric (I : RankTwoMetricInputs) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.Rank22 :=
  no_board_22_short_kernel (shortRowHeightInput_of_rankTwo_metric I)

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.shortRowHeightInput_of_rankTwo_metric
#print axioms EffectiveHeights.Squares22.no_board_22_of_rankTwo_metric
