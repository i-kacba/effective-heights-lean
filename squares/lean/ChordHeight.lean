module

public import FiniteChordHeight
public import RealChordHeight
public import HeightPolarization
import Mathlib.Tactic.Linarith

public section

namespace EffectiveHeights.Squares22

private theorem normalizedXHeight_eq_rationalLogHeight {d : ℚ} {P : (congruentCurve d).Point}
    (hP : P ≠ 0) : normalizedXHeight P = rationalLogHeight (P.xRep 0 / d) := by
  simp only [normalizedXHeight, abscissaSize, normalizedAbscissa, if_neg hP, rationalLogHeight]

/-- Lemma 4.1 on a nonzero double: the naive term separates into its
finite denominator and real abscissa terms. -/
private theorem double_height_places {d : ℚ} (hd : d ≠ 0)
    {h : (congruentCurve d).Point → ℝ} (hh : IsDoublingHeight h)
    {P : (congruentCurve d).Point} (hP : P ≠ 0) (hdouble : IsDouble P) :
    let x := P.xRep 0 / d
    0 ≤ doublingCorrection P ∧ doublingCorrection P ≤ Real.log 2/3 ∧
      h P = (Real.log x.den + Real.log (max 1 |(x : ℝ)|))/2 + doublingCorrection P := by
  obtain ⟨Q,hQ⟩ := hdouble
  have H := hh.double_comparison hd Q
  rw [← hQ, normalizedXHeight_eq_rationalLogHeight hP,
    rationalLogHeight_eq_log_den_add_real] at H
  exact H

/-- Corollary 4.6: finite coupling, the real chord bound, and the difference
of the two doubling corrections give the off-diagonal entry bound. -/
theorem Board.offDiagonal_of_doublingHeight (B : Board) (hB : Primitive B.m B.D B.S)
    {h : (congruentCurve (B.D : ℚ)).Point → ℝ} (hh : IsDoublingHeight h)
    (i j : Fin 3) (hij : i ≠ j) :
    |heightPolarization h (B.mark i) (B.mark j)| ≤
      B.transpose.firstAxisDepth/2 + Real.log (6*(B.e:ℝ)^2/B.S)/4 - Real.log 2/6 := by
  let P := B.mark i+B.mark j
  let Q := B.mark i-B.mark j
  let X := B.chordPlusX i j
  let Y := B.chordMinusX i j
  let f := Real.log X.den-Real.log Y.den
  let r := Real.log (max 1 |(X : ℝ)|)-Real.log (max 1 |(Y : ℝ)|)
  let c := doublingCorrection P-doublingCorrection Q
  let T := Real.log (6*(B.e:ℝ)^2/B.S)
  have hd : (B.D : ℚ) ≠ 0 := by exact_mod_cast B.stepD_pos.ne'
  obtain ⟨⟨hp0,hpd⟩,⟨hq0,hqd⟩⟩ := B.mark_chord_doubles hij
  obtain ⟨hc₁,hc₂,hp⟩ := double_height_places hd hh hp0 hpd
  obtain ⟨hd₁,hd₂,hq⟩ := double_height_places hd hh hq0 hqd
  change h P = (Real.log X.den + Real.log (max 1 |(X : ℝ)|))/2 + doublingCorrection P at hp
  change h Q = (Real.log Y.den + Real.log (max 1 |(Y : ℝ)|))/2 + doublingCorrection Q at hq
  have he : heightPolarization h (B.mark i) (B.mark j) = (f+r)/8+c/4 := by
    change (h P-h Q)/4 = _
    rw [hp,hq]
    unfold f r c
    ring
  have hfin : |f| ≤ 4*B.transpose.firstAxisDepth-2*Real.log 2 := B.finite_chord_height_bound hB hij
  have hreal : |r| < 2*T := B.real_chord_height_bound hij
  have hcor : |c| ≤ Real.log 2/3 := by
    unfold c
    exact abs_le.mpr ⟨by linarith only [hc₁,hd₂], by linarith only [hc₂,hd₁]⟩
  rw [he]
  calc
    _ ≤ |(f+r)/8| + |c/4| := abs_add_le _ _
    _ ≤ (|f| + |r|)/8 + |c|/4 := by
      rw [abs_div,abs_div,abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 8),abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 4)]
      exact add_le_add (div_le_div_of_nonneg_right (abs_add_le f r)
        (by norm_num : (0 : ℝ) ≤ 8)) le_rfl
    _ ≤ _ := by
      change _ ≤ B.transpose.firstAxisDepth/2 + T/4 - Real.log 2/6
      linarith only [hfin,hreal.le,hcor]

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.Board.offDiagonal_of_doublingHeight
