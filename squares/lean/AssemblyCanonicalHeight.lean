module

public import BoardMarkHeight
public import HeightPolarization
public import AssemblyHeightBounds

public section

namespace EffectiveHeights.Squares22

/-- The two local estimates left after constructing the mark diagonals
from the ordinary doubling limit. -/
structure AxisLocalHeightBounds (B : Board)
    (h : (congruentCurve (B.D : ℚ)).Point → ℝ) : Prop where
  lower : ∀ P : MarkedLattice B, P ≠ 0 → B.firstAxisDepth ≤ h P.val
  offDiagonal : ∀ i j, i ≠ j → |heightPolarization h (B.mark i) (B.mark j)| ≤
      B.transpose.firstAxisDepth/2 + Real.log (6*(B.e:ℝ)^2/B.S)/4 - Real.log 2/6

structure CongruentLocalHeightInputs
    (height : (d : ℚ) → (congruentCurve d).Point → ℝ) : Prop where
  axis : ∀ B : Board, Primitive B.m B.D B.S → AxisLocalHeightBounds B (height (B.D : ℚ))

theorem axisHeightBounds_of_local {B : Board}
    {naive h : (congruentCurve (B.D : ℚ)).Point → ℝ} (H : CongruentHeightSpec naive h)
    (hlocal : AxisLocalHeightBounds B h) : Nonempty (AxisHeightBounds B) := by
  obtain ⟨q,hq⟩ := H.quadratic
  let f := (1/2 : ℝ) • q.polarBilin
  let restrict (P : MarkedLattice B) : MarkedLattice B →+ ℝ :=
    (f P.val).toAddMonoidHom.comp (AddSubgroup.subtype (MarkedLattice B))
  let M : MarkedPairing B := ⟨{
    toFun := restrict
    map_zero' := by ext Q; simp [restrict]
    map_add' := by intro P R; ext Q; simp [restrict,map_add,AddMonoidHom.add_apply]
    }, fun P Q => by
      change f P.val Q.val = f Q.val P.val
      simp only [f, LinearMap.smul_apply, QuadraticMap.polarBilin_apply_apply]
      rw [QuadraticMap.polar_comm q P.val Q.val]⟩
  have hM (P : MarkedLattice B) : M.height P = h P.val := by
    change f P.val P.val = h P.val
    simp only [f, LinearMap.smul_apply, QuadraticMap.polarBilin_apply_apply, QuadraticMap.polar_self,
      smul_eq_mul, two_nsmul, hq]
    ring
  have hh := H.isDoublingHeight
  refine ⟨{
    toMarkedPairing := M
    lower := ?_
    diagonalLower := ?_
    diagonalUpper := ?_
    offDiagonal := ?_ }⟩
  · intro P hP
    rw [hM]
    exact hlocal.lower P hP
  · intro i
    rw [hM]
    exact (B.diagonal_height_bounds hh i).1
  · intro i
    rw [hM]
    exact (B.diagonal_height_bounds hh i).2.2
  · intro i j hij
    change |f (B.mark i) (B.mark j)| ≤ _
    rw [← quadratic_height_polarization q]
    simpa only [heightPolarization, hq] using hlocal.offDiagonal i j hij

theorem twoAxisHeightBounds_of_local
    {naive height : (d : ℚ) → (congruentCurve d).Point → ℝ}
    (bridge : ∀ d : ℚ, d ≠ 0 → CongruentHeightSpec (naive d) (height d))
    (I : CongruentLocalHeightInputs height) : TwoAxisHeightBounds := by
  constructor
  intro B hp
  have hd : (B.D : ℚ) ≠ 0 := by exact_mod_cast B.stepD_pos.ne'
  exact axisHeightBounds_of_local (bridge (B.D : ℚ) hd) (I.axis B hp)

theorem no_board_rank_at_most_two_of_local_height
    {naive height : (d : ℚ) → (congruentCurve d).Point → ℝ}
    (bridge : ∀ d : ℚ, d ≠ 0 → CongruentHeightSpec (naive d) (height d))
    (I : CongruentLocalHeightInputs height) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.axisRank ≤ 2 ∧ B.transpose.axisRank ≤ 2 :=
  no_board_rank_at_most_two_of_axis_height_bounds (twoAxisHeightBounds_of_local bridge I)

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.axisHeightBounds_of_local
#print axioms EffectiveHeights.Squares22.twoAxisHeightBounds_of_local
#print axioms EffectiveHeights.Squares22.no_board_rank_at_most_two_of_local_height
