module

public import AxisHeightBounds
import BinaryDefiniteness
import Mathlib.Data.Int.Lemmas
import Mathlib.LinearAlgebra.FreeModule.PID
import Mathlib.LinearAlgebra.Dimension.Free
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Ring

public noncomputable section

namespace EffectiveHeights.Squares22

private theorem marked_height_cap {B : Board} (H : AxisHeightBounds B) (i : Fin 3) :
    H.toMarkedPairing.height (B.markInLattice i) < gramCap*B.logCenter :=
  (H.diagonalUpper i).trans ((diagonal_log_cap B.center_real_ge_65).1.trans
    (diagonal_log_cap B.center_real_ge_65).2)

private theorem abs_log_center (B : Board) :
    Real.log (B.e.natAbs : ℝ) = B.logCenter := by
  have he : (B.e.natAbs : ℤ) = B.e := Int.natAbs_of_nonneg B.center_pos.le
  have he' : (B.e.natAbs : ℝ) = (B.e : ℝ) := by
    simpa only [Int.cast_natCast] using congrArg (fun n : ℤ => (n : ℝ)) he
  rw [he',Board.logCenter]

private theorem depth_pos {B : Board} (h : deepDepth*B.logCenter < B.firstAxisDepth) :
    0 < B.firstAxisDepth :=
  (mul_pos (by norm_num [deepDepth]) B.logCenter_pos).trans h

private theorem form_from_pairing {B : Board} (H : AxisHeightBounds B) (hr : B.axisRank = 2)
    (hK : deepDepth*B.logCenter < B.firstAxisDepth) : Nonempty (MarkedRankTwoForm B) := by
  let _ := marked_finite B
  let _ := H.toMarkedPairing.torsionFree_of_floor (depth_pos hK) H.lower
  let _ : Module.Free ℤ (MarkedLattice B) := Module.free_of_finite_type_torsion_free'
  have hdim : Module.finrank ℤ (MarkedLattice B) = Module.finrank ℤ (ℤ × ℤ) := by
    change B.axisRank = _
    rw [hr, Module.finrank_prod, CommSemiring.finrank_self]
  obtain ⟨E⟩ := FiniteDimensional.nonempty_linearEquiv_of_finrank_eq hdim
  let R₁ := E.symm (1,0)
  let R₂ := E.symm (0,1)
  let a := H.toMarkedPairing.height R₁
  let b := H.pair R₁ R₂
  let c := H.toMarkedPairing.height R₂
  have hexp (i j : ℤ) :
      H.toMarkedPairing.height (E.symm (i,j)) =
        a*(i:ℝ)^2+2*b*i*j+c*(j:ℝ)^2 := by
    have hs : E.symm (i,j) = i • R₁ + j • R₂ := by
      apply E.injective
      simp [R₁,R₂]
    rw [hs]
    simp only [a,b,c,MarkedPairing.height, map_add, map_zsmul, AddMonoidHom.add_apply,
      AddMonoidHom.zsmul_apply, zsmul_eq_mul]
    rw [H.symmetric R₂ R₁]
    ring
  have hfloor (i j : ℤ) (hij : (i,j) ≠ (0,0)) :
      B.firstAxisDepth ≤ a*(i:ℝ)^2+2*b*i*j+c*(j:ℝ)^2 := by
    rw [← hexp]
    apply H.lower
    intro h
    exact hij (E.symm.injective (h.trans E.symm.map_zero.symm))
  obtain ⟨ha,hdet⟩ := binary_det_pos_of_integer_floor (depth_pos hK) hfloor
  let Q : BinaryLatticeForm := ⟨a,b,c,ha,hdet⟩
  have hq (v : ℤ × ℤ) : Q.sqLength v = H.toMarkedPairing.height (E.symm v) := by
    rcases v with ⟨i,j⟩
    rw [hexp]
    simp only [Q,BinaryLatticeForm.sqLength,BinaryLatticeForm.pair]
    ring
  refine ⟨⟨E.toAddEquiv,Q,?_,?_⟩⟩
  · intro i
    change Q.sqLength (E _) ≤ _
    rw [hq, E.symm_apply_apply, abs_log_center]
    exact (marked_height_cap H i).le
  · intro v hv
    rw [hq]
    exact H.lower _ (fun h => hv (E.symm.injective (h.trans E.symm.map_zero.symm)))

private theorem rank_one_short_row {B : Board} (H : AxisHeightBounds B) (hr : B.axisRank = 1)
    (hK : deepDepth*B.logCenter < B.firstAxisDepth) :
    ∃ r : RelationRow, relationSum B.mark r = 0 ∧ PrimitiveRow r ∧ ∀ i, (r i).natAbs ≤ 2 := by
  let _ := marked_finite B
  let _ := H.toMarkedPairing.torsionFree_of_floor (depth_pos hK) H.lower
  let _ : Module.Free ℤ (MarkedLattice B) := Module.free_of_finite_type_torsion_free'
  have hr' : Module.finrank ℤ (MarkedLattice B) = 1 := hr
  let E : MarkedLattice B ≃ₗ[ℤ] ℤ :=
    LinearEquiv.ofFinrankEq _ _ (hr'.trans (CommSemiring.finrank_self ℤ).symm)
  let R := E.symm (1 : ℤ)
  have hR : R ≠ 0 := by
    intro h
    have hh := E.symm.injective (h.trans E.symm.map_zero.symm)
    exact one_ne_zero hh
  let n (i : Fin 3) := E (B.markInLattice i)
  have hn (i : Fin 3) : (n i).natAbs = 1 := by
    have hne : n i ≠ 0 := fun h =>
      B.markInLattice_ne_zero i (E.injective (h.trans E.map_zero.symm))
    have hv : B.markInLattice i = (n i) • R := by
      apply E.injective
      simp [R,n]
    have h := marked_height_cap H i
    rw [hv, H.toMarkedPairing.height_zsmul] at h
    have hcap : gramCap*B.logCenter < 4*H.toMarkedPairing.height R := by
      have hcompare : gramCap < 4*deepDepth := by norm_num [gramCap,deepDepth]
      have h₁ := mul_lt_mul_of_pos_right hcompare B.logCenter_pos
      have h₂ := mul_lt_mul_of_pos_left (hK.trans_le (H.lower R hR)) (show (0:ℝ)<4 by norm_num)
      linarith only [h₁,h₂]
    have hsq : (n i : ℝ)^2 < (2:ℝ)^2 := by
      apply lt_of_mul_lt_mul_right _ (le_of_lt ((depth_pos hK).trans_le (H.lower R hR)))
      linarith only [h,hcap]
    have hsq' : (n i)^2 < (2:ℤ)^2 := by exact_mod_cast hsq
    have hab := Int.natAbs_lt_iff_sq_lt.mpr hsq'
    have hpos := Int.natAbs_pos.mpr hne
    omega
  let r : RelationRow := ![n 1,-n 0,0]
  have hsum : r 0 • B.markInLattice 0 + r 1 • B.markInLattice 1 + r 2 • B.markInLattice 2 = 0 := by
    apply E.injective
    simp [r,n]
    ring
  refine ⟨r,congrArg Subtype.val hsum,?_,?_⟩
  · simp [PrimitiveRow,r,hn]
  · intro i
    fin_cases i <;> simp [r,hn]

theorem short_row_of_two_axis_height_bounds (I : TwoAxisHeightBounds) :
    ShortRowHeightInput (fun B => B.axisRank ≤ 2 ∧ B.transpose.axisRank ≤ 2) := by
  intro B hp hr he
  obtain ⟨H⟩ := I.axis B hp
  obtain ⟨H'⟩ := I.axis B.transpose (B.primitive_transpose hp)
  have hd := (coupling_of_axis_height_bounds hp hr H H').1
  by_cases hr₂ : B.axisRank = 2
  · obtain ⟨M⟩ := form_from_pairing H hr₂ hd
    exact short_row_of_form M he (by simpa only [abs_log_center,deepDepth] using hd)
  · apply rank_one_short_row H _ hd
    let _ := marked_finite B
    let _ := H.toMarkedPairing.torsionFree_of_floor (depth_pos hd) H.lower
    let _ : Module.Free ℤ (MarkedLattice B) := Module.free_of_finite_type_torsion_free'
    have hzero : B.axisRank ≠ 0 := by
      intro hz
      have hz' : Module.finrank ℤ (MarkedLattice B) = 0 := hz
      have := Module.finrank_zero_iff.mp hz'
      exact B.markInLattice_ne_zero 0 (Subsingleton.elim _ _)
    omega

theorem no_board_rank_at_most_two_of_axis_height_bounds (I : TwoAxisHeightBounds) :
    ¬ ∃ B : Board, Primitive B.m B.D B.S ∧ B.axisRank ≤ 2 ∧ B.transpose.axisRank ≤ 2 :=
  no_board_rank_at_most_two_short_kernel (short_row_of_two_axis_height_bounds I)

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.short_row_of_two_axis_height_bounds
#print axioms EffectiveHeights.Squares22.no_board_rank_at_most_two_of_axis_height_bounds
