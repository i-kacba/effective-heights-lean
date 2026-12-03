import RankOneCore

/-! The two- and three-torsion equations on a short Mordell model, derived
directly from the tangent formula. -/

namespace EffectiveHeights.RankOne

open WeierstrassCurve.Affine

theorem mordell_affine_equation {k x y : ℚ} (h : (mordell k).Nonsingular x y) :
    y^2 = x^3+k := by
  simpa [equation_iff,mordell] using h.1

theorem mordell_two_nsmul_iff {k x y : ℚ} (h : (mordell k).Nonsingular x y) :
    (2 : ℕ) • Point.some x y h = 0 ↔ y = 0 := by
  rw [two_nsmul]
  constructor
  · intro H
    by_contra hy
    have hn : y ≠ (mordell k).negY x y := by
      intro he
      simp [mordell,negY] at he
      exact hy (by linear_combination he / 2)
    rw [Point.add_self_of_Y_ne hn] at H
    cases H
  · intro hy
    subst y
    exact Point.add_self_of_Y_eq (by simp [mordell,negY])

private theorem mordell_tangent_den_ne {k y x : ℚ} (hy : y ≠ 0) :
    y ≠ (mordell k).negY x y := by
  intro h
  simp [mordell,negY] at h
  exact hy (by linear_combination h / 2)

/-- The abscissa of the tangent double on the short Mordell model. -/
theorem mordell_double_x {k x y : ℚ} (h : (mordell k).Nonsingular x y) (hy : y ≠ 0) :
    pointAbscissa ((2 : ℕ) • Point.some x y h) = x*(x^3-8*k)/(4*(x^3+k)) := by
  have hn := mordell_tangent_den_ne (k := k) (x := x) hy
  rw [two_nsmul,Point.add_self_of_Y_ne hn]
  change (mordell k).addX x x ((mordell k).slope x x y y) = _
  have hs : (mordell k).slope x x y y = (3*x^2)/(2*y) := by
    rw [slope_of_Y_ne rfl hn]
    simp [mordell,negY,two_mul,sub_eq_add_neg]
  rw [hs]
  simp only [mordell,addX,zero_mul,add_zero,sub_zero]
  calc
    (3*x^2/(2*y))^2-x-x = x*(9*x^3-8*y^2)/(4*y^2) := by
      field_simp [hy]
      ring
    _ = x*(x^3-8*k)/(4*(x^3+k)) := by
      rw [mordell_affine_equation h]
      ring

theorem mordell_neg_x {k : ℚ} (P : MordellPoint k) : pointAbscissa (-P) = pointAbscissa P := by
  cases P with
  | zero => rfl
  | some x y h => rw [Point.neg_some]; rfl

theorem mordell_three_nsmul_iff {k x y : ℚ} (h : (mordell k).Nonsingular x y) :
    (3 : ℕ) • Point.some x y h = 0 ↔ y ≠ 0 ∧ (x = 0 ∨ x^3 = -4*k) := by
  let P : MordellPoint k := .some x y h
  change (3 : ℕ) • P = 0 ↔ _
  have hn : P ≠ 0 := Point.some_ne_zero h
  have he := mordell_affine_equation h
  have hthree : (3 : ℕ) • P = (2 : ℕ) • P + P := succ_nsmul P 2
  constructor
  · intro H
    have H' := eq_neg_of_add_eq_zero_left (hthree ▸ H)
    have hy : y ≠ 0 := by
      intro hy
      have h₂ := (mordell_two_nsmul_iff h).mpr hy
      exact hn (by rw [hthree,h₂,zero_add] at H; exact H)
    have hX := mordell_double_x h hy
    change pointAbscissa ((2 : ℕ) • P) = _ at hX
    rw [H',mordell_neg_x] at hX
    change x = _ at hX
    have hd : 4*(x^3+k) ≠ 0 := by rw [← he]; exact mul_ne_zero (by norm_num) (pow_ne_zero _ hy)
    have hwnd := (eq_div_iff hd).mp hX
    have heq : x*(x^3+4*k) = 0 := by linear_combination hwnd / 3
    exact ⟨hy,(mul_eq_zero.mp heq).imp_right (by intro h0; linarith only [h0])⟩
  · rintro ⟨hy,hx⟩
    have hd : 4*(x^3+k) ≠ 0 := by rw [← he]; exact mul_ne_zero (by norm_num) (pow_ne_zero _ hy)
    have hX : pointAbscissa ((2 : ℕ) • P) = x := by
      rw [show pointAbscissa ((2 : ℕ) • P) = _ from mordell_double_x h hy]
      apply (div_eq_iff hd).mpr
      rcases hx with rfl | hx
      · simp
      · have : x^3+4*k=0 := by linarith only [hx]
        linear_combination -3*x*this
    have hP₂ : (2 : ℕ) • P ≠ 0 :=
      fun h0 => hy ((mordell_two_nsmul_iff h).mp h0)
    cases hQ : (2 : ℕ) • P with
    | zero => exact (hP₂ hQ).elim
    | some X Y H =>
      have hxx : X = x := by simpa [hQ,pointAbscissa] using hX
      rcases (Point.X_eq_iff.mp hxx : Point.some X Y H = P ∨ Point.some X Y H = -P) with eqP | eqNeg
      · have hself : P+P=P := by simpa only [two_nsmul] using hQ.trans eqP
        exact (hn (add_left_cancel (hself.trans (add_zero P).symm))).elim
      · rw [hthree,hQ,eqNeg,neg_add_cancel]

#print axioms mordell_two_nsmul_iff
#print axioms mordell_three_nsmul_iff

end EffectiveHeights.RankOne
