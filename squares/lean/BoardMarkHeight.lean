module

public import HeightUpper
public import BoardDoubles
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases

public section

namespace EffectiveHeights.Squares22

open WeierstrassCurve.Affine.Point

private theorem middle_gt_step (B : Board) (i : Fin 3) : B.D < middle B.m B.S i := by
  have h := B.steps_lt
  have hs := B.stepS_pos
  fin_cases i <;> norm_num [middle,offset,Board.m] <;> omega

private theorem middle_add_step_lt (B : Board) (i : Fin 3) :
    middle B.m B.S i+B.D < 2*B.e^2 := by
  have h := B.steps_lt
  have hs := B.stepS_pos
  fin_cases i <;> norm_num [middle,offset,Board.m] <;> omega

theorem Board.mark_reduced_coordinates (B : Board) (i : Fin 3) :
    ((normalizedAbscissa (B.mark i)).1 : ℝ) =
      (middle B.m B.S i : ℝ)/(content B.m B.D B.S i : ℝ) ∧
    ((normalizedAbscissa (B.mark i)).2 : ℝ) =
      (B.D : ℝ)/(content B.m B.D B.S i : ℝ) := by
  let M := middle B.m B.S i
  let g := content B.m B.D B.S i
  have hg : 0 < g := Int.gcd_pos_iff.mpr (Or.inr B.stepD_pos.ne')
  obtain ⟨a,b,hab,ha,hb⟩ := Int.exists_gcd_one (m := M) (n := B.D) hg
  change M = a*(g : ℤ) at ha
  change B.D = b*(g : ℤ) at hb
  have hgi : (0 : ℤ) < (g : ℤ) := by exact_mod_cast hg
  have hb₀ : 0 < b := pos_of_mul_pos_left (by rw [← hb]; exact B.stepD_pos) hgi.le
  have hgq : (g : ℚ) ≠ 0 := by exact_mod_cast hgi.ne'
  have he : (M : ℚ)/(B.D : ℚ) = (a : ℚ)/(b : ℚ) := by
    have ha' := congrArg (fun z : ℤ => (z : ℚ)) ha
    have hb' := congrArg (fun z : ℤ => (z : ℚ)) hb
    push_cast at ha' hb'
    rw [ha',hb',mul_div_mul_right _ _ hgq]
  have hm : B.mark i ≠ 0 := some_ne_zero _
  have hq : normalizedAbscissa (B.mark i) = (a,b) := by
    unfold normalizedAbscissa
    rw [if_neg hm]
    change (((M:ℚ)/(B.D:ℚ)).num, (((M:ℚ)/(B.D:ℚ)).den : ℤ)) = (a,b)
    rw [he, Rat.num_div_eq_of_coprime hb₀ hab, Rat.den_div_eq_of_coprime hb₀ hab]
  have hgr : (g : ℝ) ≠ 0 := by exact_mod_cast hgi.ne'
  have ha' := congrArg (fun z : ℤ => (z : ℝ)) ha
  have hb' := congrArg (fun z : ℤ => (z : ℝ)) hb
  push_cast at ha' hb'
  change ((normalizedAbscissa (B.mark i)).1 : ℝ) = (M : ℝ)/(g : ℝ) ∧
    ((normalizedAbscissa (B.mark i)).2 : ℝ) = (B.D : ℝ)/(g : ℝ)
  rw [hq]
  exact ⟨(eq_div_iff hgr).2 ha'.symm, (eq_div_iff hgr).2 hb'.symm⟩

/-- Lemma 3.4 for any height with the ordinary half-scaled doubling limit. -/
theorem Board.diagonal_height_bounds (B : Board)
    {h : (congruentCurve (B.D : ℚ)).Point → ℝ} (hh : IsDoublingHeight h) (i : Fin 3) :
    Real.log ((middle B.m B.S i : ℝ)/(content B.m B.D B.S i : ℝ))/2 ≤ h (B.mark i) ∧
      h (B.mark i) < Real.log ((middle B.m B.S i : ℝ)+B.D)/(2:ℝ) -
        Real.log (content B.m B.D B.S i : ℝ)/2 ∧
      h (B.mark i) < Real.log (B.e : ℝ) + Real.log 2/2 := by
  let M : ℝ := middle B.m B.S i
  let g : ℝ := content B.m B.D B.S i
  let P := B.mark i
  have hD : 0 < B.D := B.stepD_pos
  have hDq : (B.D : ℚ) ≠ 0 := by exact_mod_cast hD.ne'
  have hDr : (0 : ℝ) < B.D := by exact_mod_cast hD
  have hMr : (B.D : ℝ) < M := by
    dsimp [M]
    exact_mod_cast middle_gt_step B i
  have hM : 0 < M := hDr.trans hMr
  have hgN : 0 < content B.m B.D B.S i := Int.gcd_pos_iff.mpr (Or.inr hD.ne')
  have hg : 0 < g := by
    dsimp [g]
    exact_mod_cast hgN
  have hg₁ : 1 ≤ g := by
    dsimp [g]
    exact_mod_cast (show (1 : ℕ) ≤ _ from hgN)
  have ⟨ha,hb⟩ := B.mark_reduced_coordinates i
  change ((normalizedAbscissa P).1 : ℝ) = M/g at ha
  change ((normalizedAbscissa P).2 : ℝ) = (B.D : ℝ)/g at hb
  have ha₀ : 0 < ((normalizedAbscissa P).1 : ℝ) := by rw [ha]; exact div_pos hM hg
  have hb₀ : 0 < ((normalizedAbscissa P).2 : ℝ) := by rw [hb]; exact div_pos hDr hg
  have hsize : abscissaSize P = M/g := by
    rw [abscissaSize, abs_of_pos ha₀, abs_of_pos hb₀, ha, hb]
    exact max_eq_left (div_le_div_of_nonneg_right hMr.le hg.le)
  have hsum : abscissaSum P = (M+B.D)/g := by
    rw [abscissaSum, abs_of_pos ha₀, abs_of_pos hb₀, ha, hb, add_div]
  have hU := hh.lt_log_abscissaSum hDq P (by exact_mod_cast ha₀.ne') (by exact_mod_cast hb₀.ne')
  rw [hsum] at hU
  have hU' := hU
  rw [Real.log_div (add_pos hM hDr).ne' hg.ne',sub_div] at hU'
  refine ⟨?_,hU',?_⟩
  · obtain ⟨Q,hQ⟩ := B.mark_is_double i
    obtain ⟨hξ,_,he⟩ := hh.double_comparison hDq Q
    change P = Q+Q at hQ
    rw [← hQ] at hξ
    rw [← hQ, normalizedXHeight,hsize] at he
    linarith only [hξ,he]
  · have hm : M+B.D < 2*(B.e : ℝ)^2 := by
      dsimp [M]
      exact_mod_cast middle_add_step_lt B i
    have hl := Real.log_lt_log (div_pos (add_pos hM hDr) hg)
      ((div_le_self (add_pos hM hDr).le hg₁).trans_lt hm)
    rw [Real.log_mul (by norm_num) (by exact_mod_cast (pow_pos B.center_pos 2).ne'),
      Real.log_pow] at hl
    push_cast at hl
    linarith only [hU,hl]

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.Board.mark_reduced_coordinates
#print axioms EffectiveHeights.Squares22.Board.diagonal_height_bounds
