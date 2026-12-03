module

public import ChordPoleOrder
public import CongruentHeight
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

public section

namespace EffectiveHeights.Squares22

open WeierstrassCurve.Affine.Point

/-- Lemma 3.2(1): a finite double has absolute normalised abscissa at least one. -/
theorem abs_double_xRep_div_ge_one {d : ℚ} (hd : d ≠ 0) {P : (congruentCurve d).Point}
    (hP : P ≠ 0) (hh : IsDouble P) : 1 ≤ |((P.xRep 0 / d : ℚ) : ℝ)| := by
  obtain ⟨Q,hQ⟩ := hh
  let a := (normalizedAbscissa Q).1
  let b := (normalizedAbscissa Q).2
  let u := (normalizedAbscissa (Q+Q)).1
  let w := (normalizedAbscissa (Q+Q)).2
  obtain ⟨c,hN,hD,hg⟩ := normalizedAbscissa_double_factor hd Q
  change doublingNumerator a b = c*u at hN
  change doublingDenominator a b = c*w at hD
  have hc : c ≠ 0 := by
    intro H
    change c.natAbs = duplicationCancellation Q at hg
    rw [H,Int.natAbs_zero,duplicationCancellation_eq] at hg
    split_ifs at hg
  have hN' := congrArg (fun z : ℤ => (z : ℝ)) hN
  have hD' := congrArg (fun z : ℤ => (z : ℝ)) hD
  push_cast [doublingNumerator,doublingDenominator] at hN' hD'
  have heN : doublingNumerator (a:ℝ) (b:ℝ) = (c:ℝ)*u := by exact hN'
  have heD : doublingDenominator (a:ℝ) (b:ℝ) = (c:ℝ)*w := by exact hD'
  have hn : 0 ≤ doublingNumerator (a:ℝ) (b:ℝ) := sq_nonneg _
  have hle : |doublingDenominator (a:ℝ) (b:ℝ)| ≤ doublingNumerator (a:ℝ) (b:ℝ) := by
    rw [← doubling_sup_norm (a:ℝ) (b:ℝ)]
    exact le_max_right _ _
  rw [← abs_of_nonneg hn,heN,heD,abs_mul,abs_mul] at hle
  have hwu : |(w:ℝ)| ≤ |(u:ℝ)| :=
    le_of_mul_le_mul_left hle (abs_pos.mpr (by exact_mod_cast hc))
  let q := P.xRep 0 / d
  change |((normalizedAbscissa (Q+Q)).2 : ℝ)| ≤ |((normalizedAbscissa (Q+Q)).1 : ℝ)| at hwu
  rw [← hQ, normalizedAbscissa, if_neg hP] at hwu
  change |((q.den : ℤ) : ℝ)| ≤ |(q.num : ℝ)| at hwu
  have hden : 0 < (q.den : ℝ) := by exact_mod_cast q.pos
  rw [Int.cast_natCast, abs_of_pos hden] at hwu
  change 1 ≤ |(q : ℝ)|
  rw [Rat.cast_def, abs_div, abs_of_pos hden, one_le_div hden]
  exact hwu

/-- Proposition 4.5: the real-place contribution of a mark pair, before
multiplication by the `1/4` in the definition of `A∞`. -/
theorem Board.real_chord_height_bound (B : Board) {i j : Fin 3} (hij : i ≠ j) :
    |Real.log (max 1 |(B.chordPlusX i j : ℝ)|)-Real.log (max 1 |(B.chordMinusX i j : ℝ)|)| <
      2*Real.log (6*(B.e : ℝ)^2/B.S) := by
  let a : ℝ := middle B.m B.S i
  let b : ℝ := middle B.m B.S j
  let d : ℝ := B.D
  let u : ℝ := B.markOrdinate i
  let v : ℝ := B.markOrdinate j
  let x : ℝ := B.chordPlusX i j
  let y : ℝ := B.chordMinusX i j
  let w := a*b+d^2
  let T := |a-b|
  let c := (a+b)*(a*b-d^2)
  let t := 2*u*v
  have hd : 0 < d := by
    dsimp [d]
    exact_mod_cast B.stepD_pos
  have hs : (0 : ℝ) < B.S := by exact_mod_cast B.stepS_pos
  have hmid (k : Fin 3) : B.D < middle B.m B.S k := by
    have hl := B.steps_lt
    have hS := B.stepS_pos
    fin_cases k <;> norm_num [middle,offset,Board.m] <;> omega
  have ha : d < a := by
    dsimp [d,a]
    exact_mod_cast hmid i
  have hb : d < b := by
    dsimp [d,b]
    exact_mod_cast hmid j
  have ha₀ := hd.trans ha
  have hb₀ := hd.trans hb
  have hab : a ≠ b := by
    dsimp [a,b]
    exact_mod_cast B.middle_ne hij
  have hu : 0 < u := by
    dsimp [u, Board.markOrdinate]
    exact_mod_cast (mul_pos (mul_pos (B.root_pos i 0) (B.root_pos i 1)) (B.root_pos i 2))
  have hv : 0 < v := by
    dsimp [v, Board.markOrdinate]
    exact_mod_cast (mul_pos (mul_pos (B.root_pos j 0) (B.root_pos j 1)) (B.root_pos j 2))
  have hw : 0 < w := by unfold w; positivity
  have hT : 0 < T := abs_pos.mpr (sub_ne_zero.mpr hab)
  have hden : 0 < d*(a-b)^2 := mul_pos hd (sq_pos_of_ne_zero (sub_ne_zero.mpr hab))
  have hc : 0 < c := by
    apply mul_pos (add_pos ha₀ hb₀)
    rw [pow_two]
    exact sub_pos.mpr ((mul_lt_mul_of_pos_right ha hd).trans (mul_lt_mul_of_pos_left hb ha₀))
  have ht : 0 < t := by unfold t; positivity
  obtain ⟨⟨hp0,hp⟩,⟨hm0,hm⟩⟩ := B.mark_chord_abscissae hij
  obtain ⟨hproduct,_⟩ := B.mark_chord_product_difference hij
  have hp' := congrArg (fun z : ℚ => (z : ℝ)) hp
  have hm' := congrArg (fun z : ℚ => (z : ℝ)) hm
  have hproduct' := congrArg (fun z : ℚ => (z : ℝ)) hproduct
  simp only [Rat.divInt_eq_div,shortChordNumerator,mul_neg,sub_neg_eq_add] at hp' hm'
  push_cast at hp' hm' hproduct'
  have hxdef : x = ((B.mark i+B.mark j).xRep 0 : ℝ)/d := by
    unfold x Board.chordPlusX d
    simp only [Rat.cast_div, Rat.cast_intCast]
  have hydef : y = ((B.mark i-B.mark j).xRep 0 : ℝ)/d := by
    unfold y Board.chordMinusX d
    simp only [Rat.cast_div, Rat.cast_intCast]
  rw [← hxdef] at hp' hproduct'
  rw [← hydef] at hm' hproduct'
  change x = (c-t)/(d*(a-b)^2) at hp'
  change y = (c+t)/(d*(a-b)^2) at hm'
  change x*y = (w/(d*(a-b)))^2 at hproduct'
  have hy : 0 < y := hm'.symm ▸ div_pos (add_pos hc ht) hden
  have hx : 0 < x := by
    apply pos_of_mul_pos_left _ hy.le
    rw [hproduct']
    exact sq_pos_of_ne_zero (div_ne_zero hw.ne' (mul_ne_zero hd.ne' (sub_ne_zero.mpr hab)))
  have hlt : x < y := by
    rw [hp',hm']
    exact div_lt_div_of_pos_right (by linarith only [ht]) hden
  obtain ⟨⟨_,hpd⟩,⟨_,hmd⟩⟩ := B.mark_chord_doubles hij
  have hDq : (B.D : ℚ) ≠ 0 := by exact_mod_cast B.stepD_pos.ne'
  have hx₁ : 1 ≤ x := by
    have H := abs_double_xRep_div_ge_one hDq hp0 hpd
    change 1 ≤ |x| at H
    simpa only [abs_of_pos hx] using H
  have hy₁ : 1 ≤ y := hx₁.trans hlt.le
  have hcn : 0 < c-t := by
    have H : 0 < (c-t)/(d*(a-b)^2) := hp' ▸ hx
    simpa only [zero_mul] using (lt_div_iff₀ hden).mp H
  have hxy : x*y = (w/(d*T))^2 := by
    rw [hproduct',div_pow,div_pow,mul_pow,mul_pow]
    unfold T
    rw [sq_abs]
  have hr : y/x = (y/(w/(d*T)))^2 := by
    rw [div_pow, ← hxy]
    field_simp [hx.ne',hy.ne']
  have hr' : y/(w/(d*T)) = (c+t)/(T*w) := by
    rw [hm',div_div_eq_mul_div, ← sq_abs (a-b)]
    change (c+t)/(d*T^2)*(d*T)/w = _
    field_simp [hT.ne',hw.ne',hd.ne']
  have he₁ : (c+t)/(T*w) < 2*(a+b)/T := by
    have h : c+t < (2*(a+b))*w := by
      calc
        c+t < 2*c := by linarith only [hcn]
        _ < (2*(a+b))*w := by
          dsimp [c,w]
          nlinarith only [mul_pos (add_pos ha₀ hb₀) (sq_pos_of_ne_zero hd.ne')]
    calc
      _ < (2*(a+b)*w)/(T*w) := div_lt_div_of_pos_right h (mul_pos hT hw)
      _ = _ := by field_simp [hT.ne',hw.ne']
  have habs : (B.S : ℝ) ≤ T := by
    have hgap := B.middle_sub_middle i j
    have hneq : offset i-offset j ≠ 0 := by
      intro H; exact (sub_ne_zero.mpr (B.middle_ne hij)) (by rw [hgap,H,zero_mul])
    have hone : (1 : ℤ) ≤ |offset i-offset j| := by
      have H := abs_pos.mpr hneq
      omega
    have h₁ : (1 : ℝ) ≤ |(offset i : ℝ)-(offset j : ℝ)| := by exact_mod_cast hone
    have hgap' := congrArg (fun z : ℤ => (z : ℝ)) hgap
    push_cast at hgap'
    change a-b = _ at hgap'
    unfold T
    rw [hgap',abs_mul,abs_of_pos hs]
    simpa only [one_mul] using mul_le_mul_of_nonneg_right h₁ hs.le
  have hsum : a+b ≤ 2*(B.e : ℝ)^2+B.S := by
    have h : middle B.m B.S i+middle B.m B.S j ≤ 2*B.e^2+B.S := by
      have hs := B.stepS_pos
      fin_cases i <;> fin_cases j <;> first
      | exact (hij rfl).elim
      | norm_num [middle,offset,Board.m] <;> omega
    dsimp [a,b]
    exact_mod_cast h
  have hS' : (B.S : ℝ) < (B.e : ℝ)^2 := by
    have H : B.S < B.e^2 := by have := B.steps_lt; have := B.stepD_pos; omega
    exact_mod_cast H
  have hboard : 2*(a+b)/T < 6*(B.e : ℝ)^2/B.S := by
    refine (div_le_div_of_nonneg_left (by positivity) hs habs).trans_lt ?_
    apply div_lt_div_of_pos_right _ hs
    linarith only [hsum,hS']
  have hl := Real.log_lt_log (div_pos (add_pos hc ht) (mul_pos hT hw)) (he₁.trans hboard)
  change |Real.log (max 1 |x|)-Real.log (max 1 |y|)| < _
  rw [abs_of_pos hx,abs_of_pos hy,max_eq_right hx₁,max_eq_right hy₁,
    abs_of_nonpos (sub_nonpos.mpr (Real.log_le_log hx hlt.le)), neg_sub,
    ← Real.log_div hy.ne' hx.ne',hr,hr',Real.log_pow]
  push_cast
  linarith only [hl]

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.abs_double_xRep_div_ge_one
#print axioms EffectiveHeights.Squares22.Board.real_chord_height_bound
