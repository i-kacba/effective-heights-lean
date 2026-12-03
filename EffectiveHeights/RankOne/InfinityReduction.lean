import EffectiveHeights.RankOne.AffineReduction

/-! Specialization in the infinity chart for the short Weierstrass addition
law. An affine anchor suffices for composing words in the two charts. -/

namespace EffectiveHeights.ClearedReduction

open WeierstrassCurve.Affine

/-- Adding a rational point reducing to infinity preserves an affine residue. -/
theorem affine_add_infinity {F : Type*} [Field F] [DecidableEq F]
    {a b : ℚ} {a' b' : F} (ha : HasResidue a a') (hb : HasResidue b b')
    {P R : (shortCurve a b).Point} {Q : (shortCurve a' b').Point}
    (hP : AffineResidue P Q) (hQ : Q ≠ 0) (hR : InfinityResidue F R) :
    AffineResidue (P+R) Q := by
  cases Q with
  | zero => exact (hQ rfl).elim
  | some u v hu =>
    cases P with
    | zero => exact hP.elim
    | some x y hxy =>
      cases R with
      | zero => simpa only [← Point.zero_def,add_zero] using hP
      | some X Y hXY =>
        obtain ⟨hx,hy⟩ := hP
        obtain ⟨hY,hU,hV⟩ := hR
        let U := X/Y
        let V := 1/Y
        change HasResidue U (0 : F) at hU
        change HasResidue V (0 : F) at hV
        have hV₀ : V ≠ 0 := one_div_ne_zero hY
        have he : Y^2 = X^3+a*X+b := by
          simpa [shortCurve,WeierstrassCurve.Affine.equation_iff] using hXY.1
        let B := 1-a*U*V-b*V^2
        have h₁ : HasResidue (1 : ℚ) (1 : F) := by simpa using residue_int F 1
        have h₂ : HasResidue (2 : ℚ) (2 : F) := by simpa using residue_int F 2
        have h₃ : HasResidue (3 : ℚ) (3 : F) := by simpa using residue_int F 3
        have hB : HasResidue B (1 : F) := by
          simpa [B,pow_two] using (h₁.minus ((ha.times hU).times hV)).minus (hb.times (hV.times hV))
        have hB₀ := hB.rational_ne_zero one_ne_zero
        have hUV : V*B = U^3 := by
          dsimp [U,V,B]
          field_simp [hY]
          linear_combination he
        have hU₀ : U ≠ 0 := by
          intro h
          exact (mul_ne_zero hV₀ hB₀) (hUV.trans (by simp [h]))
        let w := 1/B
        have hw : HasResidue w (1 : F) := by simpa [w] using h₁.quotient hB one_ne_zero
        have hVw : V = U^3*w := by
          dsimp [w]
          rw [← hUV]
          field_simp
        let A := 1-x*(U^2*w)
        have hA : HasResidue A (1 : F) := by
          simpa [A,pow_two] using h₁.minus (hx.times ((hU.times hU).times hw))
        have hA₀ := hA.rational_ne_zero one_ne_zero
        let D := U-x*V
        have hD : D = U*A := by dsimp [D,A]; rw [hVw]; ring
        have hD₀ : D ≠ 0 := by rw [hD]; exact mul_ne_zero hU₀ hA₀
        have hXV : X = U/V := by dsimp [U,V]; field_simp
        have hYV : Y = 1/V := by simp [V]
        have hne : x ≠ X := by
          intro h
          apply hD₀
          dsimp [D]
          rw [h,hXV]
          field_simp
          simp
        let L := (1-y*V)/D
        have hL : (Y-y)/(X-x) = L := by
          rw [hXV,hYV]
          dsimp [L,D]
          field_simp [hD₀,sub_ne_zero.mpr hne.symm]
          <;> ring
        let C := x + ((a+x^2)*U-2*y)*(U*w) + (b+y^2-x^3)*(U^2*w)^2
        let E := 2*y-(3*x^2+a)*U+(2*x^3-b-y^2)*V
        have hC : HasResidue C u := by
          have hxs := hx.times hx
          have hx3 := hxs.times hx
          simpa [C,pow_two,pow_succ] using
            (hx.plus ((((ha.plus hxs).times hU).minus (h₂.times hy)).times (hU.times hw))).plus
              (((hb.plus (hy.times hy)).minus hx3).times
                (((hU.times hU).times hw).times ((hU.times hU).times hw)))
        have hE : HasResidue E (2*v) := by
          simpa [E,pow_succ] using
            ((h₂.times hy).minus (((h₃.times (hx.times hx)).plus ha).times hU)).plus
              (((((h₂.times ((hx.times hx).times hx)).minus hb).minus (hy.times hy))).times hV)
        let M := x*U^2 + ((a+x^2)*U-2*y)*V + (b+y^2-x^3)*V^2
        have hM : M = U^2*C := by dsimp [M,C]; rw [hVw]; ring
        have hVE : x*D^2-M = V*E := by dsimp [D,M,E]; ring
        have hlX : L^2-x-X = M/D^2 := by
          rw [hXV]
          dsimp [L]
          field_simp [hV₀,hD₀]
          dsimp [M,D]
          linear_combination hUV
        have hsX : L*L-x-X = C/A^2 := by
          rw [← pow_two,hlX,hM,hD]
          field_simp
        have hsY : L*(x-(L*L-x-X))-y = (1-y*V)*w*E/A^3-y := by
          rw [← pow_two,hlX]
          dsimp [L]
          congr 1
          calc
            (1-y*V)/D*(x-M/D^2) = (1-y*V)*(x*D^2-M)/D^3 := by field_simp
            _ = (1-y*V)*w*E/A^3 := by rw [hVE,hD,hVw]; field_simp
        rw [Point.add_of_X_ne hne]
        simp only [AffineResidue,slope_secant hne,addX_short,addY_short,hL,hsY]
        constructor
        · rw [← pow_two]
          simpa [hsX,pow_two] using hC.quotient (hA.times hA) (by simp)
        · have hf : HasResidue (1-y*V) (1 : F) := by simpa using h₁.minus (hy.times hV)
          have hG := (((hf.times hw).times hE).quotient ((hA.times hA).times hA) (by simp)).minus hy
          simpa [pow_succ,two_mul] using hG

/-- An affine seed lets two infinity inputs be handled by regrouping and
then applying the vertical affine calculation. -/
theorem infinityInputAddition_of_anchor {F : Type*} [Field F] [DecidableEq F]
    {a b : ℚ} {a' b' : F} (ha : HasResidue a a') (hb : HasResidue b b')
    {S : (shortCurve a b).Point} {T : (shortCurve a' b').Point}
    (hS : AffineResidue S T) (hT : T ≠ 0) : InfinityInputAddition a b a' b' := by
  intro P P' Q Q' hp hp' hP hP' hzero
  have inf {R : (shortCurve a b).Point} (hr : R ≠ 0) (h : PointResidue R (0 : (shortCurve a' b').Point)) :
      InfinityResidue F R := by
    rcases h with h | h
    · cases R
      · exact (hr rfl).elim
      · exact h.elim
    · exact h.2
  by_cases hq : Q = 0
  · subst Q
    have hI := inf hp hP
    by_cases hq' : Q' = 0
    · subst Q'
      have hI' := inf hp' hP'
      have h₁ := affine_add_infinity ha hb hS hT hI'
      have h₂ := affine_add_infinity ha hb h₁ hT hI
      have h₃ := affineResidue_add_vertical ha h₂ (affineResidue_neg hS) (add_neg_cancel T)
      refine Or.inr ⟨by simp,?_⟩
      convert h₃ using 1
      abel
    · have hA := hP'.resolve_right (fun g => hq' g.1)
      exact Or.inl (by simpa only [zero_add,add_comm P P'] using affine_add_infinity ha hb hA hq' hI)
  · obtain hq' := hzero.resolve_left hq
    subst Q'
    have hA := hP.resolve_right (fun g => hq g.1)
    exact Or.inl (by simpa only [add_zero] using affine_add_infinity ha hb hA hq (inf hp' hP'))

theorem anchored_word_ordinate_specializes {F : Type*} [Field F] [DecidableEq F]
    {a b : ℚ} {a' b' : F} (ha : HasResidue a a') (hb : HasResidue b b')
    {G T : (shortCurve a b).Point} {g t : (shortCurve a' b').Point}
    (hG : AffineResidue G g) (hg : g ≠ 0) (hT : AffineResidue T t)
    {n : ℤ} {j : ℕ} {y : ℚ} {v : F}
    (hy : affineOrdinate (n • G + j • T) = some y)
    (hv : affineOrdinate (n • g + j • t) = some v) : HasResidue y v :=
  word_ordinate_specializes ha (infinityInputAddition_of_anchor ha hb hG hg)
    (Or.inl hG) (Or.inl hT) n j hy hv

/-- Reduce a three-point relation from affine residues of its inputs.
Intermediate multiples and partial sums can pass through infinity. -/
theorem affine_three_relation_specializes {F : Type*} [Field F] [DecidableEq F]
    {a b : ℚ} {a' b' : F} (ha : HasResidue a a') (hb : HasResidue b b')
    (P : Fin 3 → (shortCurve a b).Point) (Q : Fin 3 → (shortCurve a' b').Point)
    (hP : ∀ i, AffineResidue (P i) (Q i)) (hQ : Q 0 ≠ 0) (n : Fin 3 → ℤ)
    (hrel : n 0 • P 0 + n 1 • P 1 + n 2 • P 2 = 0) :
    n 0 • Q 0 + n 1 • Q 1 + n 2 • Q 2 = 0 := by
  have hinf := infinityInputAddition_of_anchor ha hb (hP 0) hQ
  have h (i : Fin 3) := pointResidue_zsmul ha hinf (Or.inl (hP i)) (n i)
  have hsum := pointResidue_add ha hinf (pointResidue_add ha hinf (h 0) (h 1)) (h 2)
  rw [hrel] at hsum
  rcases hsum with hh | hh
  · generalize n 0 • Q 0 + n 1 • Q 1 + n 2 • Q 2 = R at hh ⊢
    cases R
    · rfl
    · exact hh.elim
  · exact hh.1

#print axioms affine_add_infinity
#print axioms infinityInputAddition_of_anchor
#print axioms anchored_word_ordinate_specializes
#print axioms affine_three_relation_specializes

end EffectiveHeights.ClearedReduction
