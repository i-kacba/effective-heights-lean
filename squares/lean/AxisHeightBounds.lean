module

public import BoardHeightBounds
public import MarkedPairing
public import GramDepth
import EffectiveHeights.SquaresRankTwo.SmallCenterFloor
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith

@[expose] public noncomputable section

namespace EffectiveHeights.Squares22

/-- Height and local-depth estimates before any trace or spectral test. -/
structure AxisHeightBounds (B : Board) extends MarkedPairing B where
  lower : ∀ P ≠ 0, B.firstAxisDepth ≤ toMarkedPairing.height P
  diagonalLower : ∀ i, Real.log (B.midReal i / B.contentReal i)/2 ≤
    toMarkedPairing.height (B.markInLattice i)
  diagonalUpper : ∀ i, toMarkedPairing.height (B.markInLattice i) <
    B.logCenter + Real.log 2/2
  offDiagonal : ∀ i j, i ≠ j →
    |pair (B.markInLattice i) (B.markInLattice j)| ≤
      B.transpose.firstAxisDepth/2 + Real.log (6*(B.e:ℝ)^2/B.S)/4 - Real.log 2/6

structure TwoAxisHeightBounds : Prop where
  axis : ∀ B : Board, Primitive B.m B.D B.S → Nonempty (AxisHeightBounds B)

theorem Board.center_real_ge_65 (B : Board) : (65 : ℝ) ≤ B.e := by
  have h := center_floor_64 B
  have h' : (65 : ℤ) ≤ (B.e.natAbs : ℤ) := by exact_mod_cast (show 65 ≤ B.e.natAbs by omega)
  rw [Int.natAbs_of_nonneg B.center_pos.le] at h'
  exact_mod_cast h'

theorem Board.logCenter_pos (B : Board) : 0 < B.logCenter :=
  Real.log_pos ((by norm_num : (1 : ℝ) < 65).trans_le B.center_real_ge_65)

theorem Board.markInLattice_ne_zero (B : Board) (i : Fin 3) : B.markInLattice i ≠ 0 := by
  intro h
  have hz : B.mark i = 0 := congrArg Subtype.val h
  exact WeierstrassCurve.Affine.Point.some_ne_zero _ hz

theorem AxisHeightBounds.envelope {B : Board} (H : AxisHeightBounds B)
    (hp : Primitive B.m B.D B.S) :
    GramEnvelope (H.toMarkedPairing.gram B.logCenter)
      (B.firstAxisDepth/B.logCenter) (B.transpose.firstAxisDepth/B.logCenter) := by
  let L := B.logCenter
  let K := B.firstAxisDepth
  let J := B.transpose.firstAxisDepth
  let h (i : Fin 3) := H.toMarkedPairing.height (B.markInLattice i)
  have hL : 0 < L := B.logCenter_pos
  have he := B.center_real_ge_65
  have hs : (0 : ℝ) < B.S := by exact_mod_cast B.stepS_pos
  have hstep : 4*((B.e : ℝ)-1)^2*(2*(B.e : ℝ)-1) ≤ (B.S : ℝ)^2 := by
    exact_mod_cast step_square_lower B.center_pos B.stepS_pos B.step_offsets.2.1
  have hlog := step_logs he hs hstep
  have hcap := diagonal_log_cap he
  refine ⟨?_,?_,?_,?_⟩
  · intro i
    change K/L ≤ h i/L ∧ h i/L ≤ gramCap
    exact ⟨div_le_div_of_nonneg_right (H.lower _ (B.markInLattice_ne_zero i)) hL.le,
      (div_le_iff₀ hL).mpr ((H.diagonalUpper i).trans (hcap.1.trans hcap.2)).le⟩
  · change 2+K/L ≤ ∑ i, h i/L
    rw [← Finset.sum_div]
    apply (le_div_iff₀ hL).mpr
    rw [add_mul, div_mul_cancel₀ _ hL.ne']
    exact (B.trace_from_abscissae H.diagonalLower).le
  · intro i
    change (3/2-2*(J/L))/6 ≤ h i/L
    apply (le_div_iff₀ hL).mpr
    have hc := (B.crossing_from_abscissa hp i).le.trans (H.diagonalLower i)
    have ht : ((3/2 : ℝ)*L-2*J)/6 ≤ h i := by
      change (Real.log (B.S : ℝ)-2*J)/6 ≤ h i at hc
      have hlog' : (3/2 : ℝ)*L ≤ Real.log (B.S : ℝ) := hlog.1
      linarith only [hc,hlog']
    rw [show (3/2-2*(J/L))/6*L = ((3/2 : ℝ)*L-2*J)/6 by
      nlinarith only [div_mul_cancel₀ J hL.ne']]
    exact ht
  · intro i j hij
    change |H.pair (B.markInLattice i) (B.markInLattice j)/L| ≤ offDiagCap+J/L/2
    rw [abs_div, abs_of_pos hL]
    apply (div_le_iff₀ hL).mpr
    have ho := H.offDiagonal i j hij
    have ht : |H.pair (B.markInLattice i) (B.markInLattice j)| ≤ offDiagCap*L+J/2 := by
      change _ ≤ J/2 + Real.log (6*(B.e:ℝ)^2/B.S)/4 - Real.log 2/6 at ho
      have hpair := hlog.2
      change Real.log (6*(B.e:ℝ)^2/B.S)/4-Real.log 2/6 < offDiagCap*L at hpair
      linarith only [ho,hpair]
    rw [show (offDiagCap+J/L/2)*L = offDiagCap*L+J/2 by
      nlinarith only [div_mul_cancel₀ J hL.ne']]
    exact ht

theorem coupling_of_axis_height_bounds {B : Board} (hp : Primitive B.m B.D B.S)
    (hr : B.axisRank ≤ 2 ∧ B.transpose.axisRank ≤ 2)
    (H : AxisHeightBounds B) (H' : AxisHeightBounds B.transpose) :
    deepDepth*B.logCenter < B.firstAxisDepth ∧
      deepDepth*B.logCenter < B.transpose.firstAxisDepth := by
  have htrans : B.transpose.transpose = B := by cases B; rfl
  have hL : B.transpose.logCenter = B.logCenter := rfl
  have hh := H'.envelope (B.primitive_transpose hp)
  rw [hL,htrans] at hh
  have h := coupled_depth_of_gram_envelopes
    (div_nonneg (B.firstAxisDepth_nonneg hp) B.logCenter_pos.le)
    (div_nonneg (B.transpose.firstAxisDepth_nonneg (B.primitive_transpose hp)) B.logCenter_pos.le)
    (H.envelope hp) hh
    (H.toMarkedPairing.gram_not_positive_of_rank_le_two _ hr.1)
    (H'.toMarkedPairing.gram_not_positive_of_rank_le_two _ hr.2)
  exact ⟨(lt_div_iff₀ B.logCenter_pos).1 h.1, (lt_div_iff₀ B.logCenter_pos).1 h.2⟩

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.AxisHeightBounds.envelope
#print axioms EffectiveHeights.Squares22.coupling_of_axis_height_bounds
