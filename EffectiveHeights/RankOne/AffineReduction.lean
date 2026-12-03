import EffectiveHeights.RankOne.ClearedReduction
import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Point

/-! Regular affine specialization for the short Weierstrass point law.
This applies to both the Mordell and congruent-number models. -/

namespace EffectiveHeights.ClearedReduction

open WeierstrassCurve.Affine

theorem HasResidue.unique {F : Type*} [Field F] {x : ℚ} {u v : F}
    (hu : HasResidue x u) (hv : HasResidue x v) : u = v := by
  obtain ⟨a,ha,had,hur⟩ := hu
  obtain ⟨b,hb,hbd,hvr⟩ := hv
  have ha₀ : (a.den : ℚ) ≠ 0 := by
    intro hz
    have hz' : a.den = 0 := by exact_mod_cast hz
    exact had (by simp [hz'])
  have hb₀ : (b.den : ℚ) ≠ 0 := by
    intro hz
    have hz' : b.den = 0 := by exact_mod_cast hz
    exact hbd (by simp [hz'])
  have h : (a.num : ℚ)/a.den = (b.num : ℚ)/b.den := ha.trans hb.symm
  have hi : a.num*b.den = b.num*a.den := by
    exact_mod_cast (div_eq_div_iff ha₀ hb₀).mp h
  rw [← hur, ← hvr, Fraction.val, Fraction.val, div_eq_div_iff had hbd]
  simpa only [Int.cast_mul] using congrArg (fun z : ℤ => (z : F)) hi

theorem hasResidue_num_den {F : Type*} [Field F] (q : ℚ) (hq : (q.den : F) ≠ 0) :
    HasResidue q ((q.num : F)/q.den) :=
  ⟨⟨q.num,q.den⟩,by simpa [Fraction.val] using Rat.num_div_den q,
    by simpa using hq,by simp [Fraction.val]⟩

def shortCurve {F : Type*} [Zero F] (a₄ a₆ : F) : WeierstrassCurve.Affine F :=
  ⟨0,0,0,a₄,a₆⟩

private theorem shortEquation {F : Type*} [Field F] {a₄ a₆ x y : F} :
    (shortCurve a₄ a₆).Equation x y ↔ y^2 = x^3+a₄*x+a₆ := by
  simp [WeierstrassCurve.Affine.equation_iff,shortCurve]

theorem shortEquationSpecializes {F : Type*} [Field F]
    {a₄ a₆ x y : ℚ} {b₄ b₆ u v : F}
    (ha : HasResidue a₄ b₄) (hb : HasResidue a₆ b₆)
    (hx : HasResidue x u) (hy : HasResidue y v)
    (he : (shortCurve a₄ a₆).Equation x y) :
    (shortCurve b₄ b₆).Equation u v := by
  rw [shortEquation] at he ⊢
  have hl : HasResidue (y^2) (v^2) := by simpa [pow_two] using hy.times hy
  have hr : HasResidue (x^3+a₄*x+a₆) (u^3+b₄*u+b₆) := by
    simpa [pow_succ] using (((hx.times hx).times hx).plus (ha.times hx)).plus hb
  rw [he] at hl
  exact hl.unique hr

/-- When the specialized affine coordinates are smooth, their two residue
equations give the corresponding Mathlib point. -/
theorem shortSmoothSpecializes {F : Type*} [Field F]
    {a₄ a₆ x y : ℚ} {b₄ b₆ u v : F}
    (ha : HasResidue a₄ b₄) (hb : HasResidue a₆ b₆)
    (hx : HasResidue x u) (hy : HasResidue y v)
    (he : (shortCurve a₄ a₆).Equation x y)
    (hs : 3*u^2+b₄ ≠ 0 ∨ 2*v ≠ 0) : (shortCurve b₄ b₆).Nonsingular u v := by
  rw [WeierstrassCurve.Affine.nonsingular_iff']
  exact ⟨shortEquationSpecializes ha hb hx hy he, by
    simpa only [shortCurve,zero_mul,mul_zero,zero_add,add_zero,zero_sub,neg_ne_zero] using hs⟩

/-- Specialization inside the affine chart, also relating the two group
identities to one another. -/
def AffineResidue {F : Type*} [Field F] {a₄ a₆ : ℚ} {b₄ b₆ : F}
    (P : (shortCurve a₄ a₆).Point) (Q : (shortCurve b₄ b₆).Point) : Prop :=
  match P,Q with
  | .zero,.zero => True
  | .some x y _,.some u v _ => HasResidue x u ∧ HasResidue y v
  | _,_ => False

theorem affineResidue_neg {F : Type*} [Field F] {a₄ a₆ : ℚ} {b₄ b₆ : F}
    {P : (shortCurve a₄ a₆).Point} {Q : (shortCurve b₄ b₆).Point}
    (h : AffineResidue P Q) : AffineResidue (-P) (-Q) := by
  cases P <;> cases Q
  · trivial
  · exact h.elim
  · exact h.elim
  · rw [Point.neg_some,Point.neg_some]
    simpa [AffineResidue,WeierstrassCurve.Affine.negY,shortCurve] using
      And.intro h.1 h.2.negative

theorem slope_secant {F : Type*} [Field F] [DecidableEq F] {a₄ a₆ x₁ x₂ y₁ y₂ : F}
    (hx : x₁ ≠ x₂) :
    (shortCurve a₄ a₆).slope x₁ x₂ y₁ y₂ = (y₂-y₁)/(x₂-x₁) := by
  rw [WeierstrassCurve.Affine.slope_of_X_ne hx,
    show y₂-y₁ = -(y₁-y₂) by ring, show x₂-x₁ = -(x₁-x₂) by ring, neg_div_neg_eq]

private theorem slope_tangent {F : Type*} [Field F] [DecidableEq F] {a₄ a₆ x v : F}
    (hv : 2*v ≠ 0) :
    (shortCurve a₄ a₆).slope x x v v = (3*x*x+a₄)/(2*v) := by
  have hn : v ≠ (shortCurve a₄ a₆).negY x v := by
    simp [shortCurve,WeierstrassCurve.Affine.negY]
    intro hv'
    exact hv (by linear_combination hv')
  rw [WeierstrassCurve.Affine.slope_of_Y_ne rfl hn]
  simp [shortCurve,WeierstrassCurve.Affine.negY,pow_two,two_mul,sub_eq_add_neg,mul_assoc]

theorem addX_short {F : Type*} [Field F] (a b x u l : F) :
    (shortCurve a b).addX x u l = l*l-x-u := by
  simp [shortCurve,WeierstrassCurve.Affine.addX,pow_two]

theorem addY_short {F : Type*} [Field F] (a b x u y l : F) :
    (shortCurve a b).addY x u y l = l*(x-(l*l-x-u))-y := by
  rw [WeierstrassCurve.Affine.addY,WeierstrassCurve.Affine.negAddY,addX_short]
  simp [WeierstrassCurve.Affine.negY,shortCurve]
  ring

/-- The actual point addition specializes whenever the residue sum stays
affine. This includes distinct rational lifts of a common residue point. -/
theorem affineResidue_add {F : Type*} [Field F] [DecidableEq F]
    {a₄ a₆ : ℚ} {b₄ b₆ : F}
    {P P' : (shortCurve a₄ a₆).Point} {Q Q' : (shortCurve b₄ b₆).Point}
    (ha : HasResidue a₄ b₄) (h : AffineResidue P Q) (h' : AffineResidue P' Q')
    (hs : Q+Q' ≠ 0) : AffineResidue (P+P') (Q+Q') := by
  cases P with
  | zero =>
    cases Q with
    | zero => simpa only [← Point.zero_def,zero_add] using h'
    | some => exact h.elim
  | some x y he =>
    cases Q with
    | zero => exact h.elim
    | some u v hu =>
      cases P' with
      | zero =>
        cases Q' with
        | zero => simpa only [← Point.zero_def,add_zero] using h
        | some => exact h'.elim
      | some x' y' he' =>
        cases Q' with
        | zero => exact h'.elim
        | some u' v' hu' =>
          obtain ⟨hx,hy⟩ := h
          obtain ⟨hx',hy'⟩ := h'
          by_cases hune : u ≠ u'
          · have hu₀ := sub_ne_zero.mpr hune.symm
            have hxne := sub_ne_zero.mp ((hx'.minus hx).rational_ne_zero hu₀)
            rw [Point.add_of_X_ne hxne.symm,Point.add_of_X_ne hune]
            simpa only [AffineResidue,slope_secant hxne.symm,slope_secant hune,addX_short,addY_short] using
              secant_affine_residues hx hy hx' hy' hu₀
          · have heq : u' = u := (not_ne_iff.mp hune).symm
            subst u'
            have hvne : v ≠ -v' := by
              intro hv'
              exact hs (Point.add_of_Y_eq rfl (by simpa [shortCurve,WeierstrassCurve.Affine.negY] using hv'))
            have hsF : v+v' ≠ 0 := fun hzero => hvne (eq_neg_of_add_eq_zero_left hzero)
            have hv' : v' = v := by
              have H := shortEquation.mp hu.1
              have H' := shortEquation.mp hu'.1
              have hh : (v'-v)*(v+v') = 0 := by linear_combination H' - H
              exact sub_eq_zero.mp ((mul_eq_zero.mp hh).resolve_right hsF)
            subst v'
            have hv₂ : 2*v ≠ 0 := by simpa [two_mul] using hsF
            rw [Point.add_self_of_Y_ne (show v ≠ (shortCurve b₄ b₆).negY u v by
              simpa [shortCurve,WeierstrassCurve.Affine.negY] using hvne)]
            by_cases hxne : x ≠ x'
            · rw [Point.add_of_X_ne hxne]
              simpa only [AffineResidue,slope_secant hxne,slope_tangent hv₂,addX_short,
                addY_short,sub_sub,two_mul] using secant_at_coincident_residues
                  (shortEquation.mp he.1) (shortEquation.mp he'.1) hxne.symm hx hx' hy hy' ha hv₂
            · have hxe : x' = x := (not_ne_iff.mp hxne).symm
              subst x'
              have hsQ : y+y' ≠ 0 :=
                (hy.plus hy').rational_ne_zero (by simpa [two_mul] using hv₂)
              have hye : y' = y := by
                have H := shortEquation.mp he.1
                have H' := shortEquation.mp he'.1
                have hh : (y'-y)*(y+y') = 0 := by linear_combination H' - H
                exact sub_eq_zero.mp ((mul_eq_zero.mp hh).resolve_right hsQ)
              subst y'
              have hy₂ : 2*y ≠ 0 := by simpa [two_mul] using hsQ
              have hyn : y ≠ (shortCurve a₄ a₆).negY x y := by
                simp [shortCurve,WeierstrassCurve.Affine.negY]
                intro ht
                exact hy₂ (by linear_combination ht)
              rw [Point.add_self_of_Y_ne hyn]
              simpa only [AffineResidue,slope_tangent hy₂,slope_tangent hv₂,addX_short,
                addY_short,sub_sub,two_mul] using tangent_affine_residues hx hy ha hv₂

/-- The projective chart `[x/y:1:1/y]` for reduction to infinity. -/
def InfinityResidue (F : Type*) [Field F] {a₄ a₆ : ℚ} (P : (shortCurve a₄ a₆).Point) : Prop :=
  match P with
  | .zero => True
  | .some x y _ => y ≠ 0 ∧ HasResidue (x/y) (0 : F) ∧ HasResidue (1/y) (0 : F)

def PointResidue {F : Type*} [Field F] {a₄ a₆ : ℚ} {b₄ b₆ : F}
    (P : (shortCurve a₄ a₆).Point) (Q : (shortCurve b₄ b₆).Point) : Prop :=
  AffineResidue P Q ∨ Q = 0 ∧ InfinityResidue F P

theorem residue_int (F : Type*) [Field F] (n : ℤ) :
    HasResidue (n : ℚ) (n : F) :=
  ⟨⟨n,1⟩,by simp [Fraction.val],by simp,by simp [Fraction.val]⟩

private theorem infinity_of_inverse_slope {F : Type*} [Field F]
    {x y x' l : ℚ} {u v u' : F} (hx : HasResidue x u) (hy : HasResidue y v)
    (hx' : HasResidue x' u') (hl : l ≠ 0) (hd : HasResidue l⁻¹ (0 : F)) :
    let X := l*l-x-x'
    let Y := l*(x-X)-y
    Y ≠ 0 ∧ HasResidue (X/Y) (0 : F) ∧ HasResidue (1/Y) (0 : F) := by
  dsimp only
  let d := l⁻¹
  let A := 1-(x+x')*d^2
  let B := (x+x+x')*d^2-1-y*d^3
  have h₁ : HasResidue (1 : ℚ) (1 : F) := by simpa using residue_int F 1
  have hA : HasResidue A (1 : F) := by
    simpa [A,pow_two] using h₁.minus ((hx.plus hx').times (hd.times hd))
  have hB : HasResidue B (-1 : F) := by
    simpa [B,pow_succ] using
      ((((hx.plus hx).plus hx').times (hd.times hd)).minus h₁).minus
        (hy.times ((hd.times hd).times hd))
  have hB₀ := hB.rational_ne_zero (neg_ne_zero.mpr one_ne_zero)
  have hX : l*l-x-x' = l^2*A := by dsimp [A,d]; field_simp; ring
  have hY : l*(x-(l*l-x-x'))-y = l^3*B := by dsimp [B,d]; field_simp; ring
  rw [hX,show l*(x-l^2*A)-y = l^3*B from hX ▸ hY]
  refine ⟨mul_ne_zero (pow_ne_zero _ hl) hB₀,?_ ,?_⟩
  · rw [show l^2*A/(l^3*B) = (d*A)/B by dsimp [d]; field_simp]
    simpa using (hd.times hA).quotient hB (neg_ne_zero.mpr one_ne_zero)
  · rw [show 1/(l^3*B) = d^3/B by dsimp [d]; field_simp]
    simpa [pow_succ] using ((hd.times hd).times hd).quotient hB (neg_ne_zero.mpr one_ne_zero)

private theorem smooth_short_dx {F : Type*} [Field F] {b₄ b₆ u v : F}
    (h : (shortCurve b₄ b₆).Nonsingular u v) (hv : 2*v = 0) :
    3*u*u+b₄ ≠ 0 := by
  rw [WeierstrassCurve.Affine.nonsingular_iff'] at h
  intro hz
  apply h.2.elim
  · intro hn
    apply hn
    simp only [shortCurve,zero_mul,mul_zero,zero_add,add_zero,zero_sub] 
    linear_combination -hz
  · intro hn
    exact hn (by simpa [shortCurve] using hv)

/-- Two affine lifts of opposite smooth residue points sum to the identity
or enter the chart at infinity. The reciprocal of the chord slope is regular. -/
theorem affineResidue_add_vertical {F : Type*} [Field F] [DecidableEq F]
    {a₄ a₆ : ℚ} {b₄ b₆ : F}
    {P P' : (shortCurve a₄ a₆).Point} {Q Q' : (shortCurve b₄ b₆).Point}
    (ha : HasResidue a₄ b₄) (h : AffineResidue P Q) (h' : AffineResidue P' Q')
    (hs : Q+Q' = 0) : InfinityResidue F (P+P') := by
  cases P with
  | zero =>
    cases Q with
    | some => exact h.elim
    | zero =>
      have hzero : Q' = 0 := by simpa only [← Point.zero_def,zero_add] using hs
      subst Q'
      cases P' with
      | zero => change InfinityResidue F (0+0); rw [add_zero]; trivial
      | some => exact h'.elim
  | some x y he =>
    cases Q with
    | zero => exact h.elim
    | some u v hu =>
      cases P' with
      | zero =>
        cases Q' with
        | some => exact h'.elim
        | zero => exact (Point.some_ne_zero hu (by simpa only [← Point.zero_def,add_zero] using hs)).elim
      | some x' y' he' =>
        cases Q' with
        | zero => exact h'.elim
        | some u' v' hu' =>
          obtain ⟨hx,hy⟩ := h
          have hQ : Point.some u' v' hu' =
              -(Point.some u v hu) := eq_neg_of_add_eq_zero_right hs
          rw [Point.neg_some] at hQ
          cases hQ
          obtain ⟨hx',hy'⟩ := h'
          change HasResidue x' u at hx'
          simp only [shortCurve,WeierstrassCurve.Affine.negY,zero_mul,zero_sub,sub_zero] at hy'
          have h₃ : HasResidue (3 : ℚ) (3 : F) := by simpa using residue_int F 3
          have h₂ : HasResidue (2 : ℚ) (2 : F) := by simpa using residue_int F 2
          by_cases hxx : x = x'
          · subst x'
            by_cases hyy : y = -y'
            · rw [Point.add_of_Y_eq rfl (by simpa [shortCurve,WeierstrassCurve.Affine.negY] using hyy)]
              trivial
            · have heq : y' = y := by
                have H := shortEquation.mp he.1
                have H' := shortEquation.mp he'.1
                have hh : (y'-y)*(y+y') = 0 := by linear_combination H' - H
                exact sub_eq_zero.mp ((mul_eq_zero.mp hh).resolve_right (fun hz =>
                  hyy (eq_neg_of_add_eq_zero_left hz)))
              subst y'
              have hv : 2*v = 0 := by
                have hh := hy.unique hy'
                linear_combination hh
              have hder := smooth_short_dx hu hv
              have hnum := (((h₃.times hx).times hx).plus ha)
              have hslope : (3*x*x+a₄)/(2*y) ≠ 0 :=
                div_ne_zero (hnum.rational_ne_zero hder) (by
                  intro hz
                  apply hyy
                  linear_combination hz)
              have hd : HasResidue ((3*x*x+a₄)/(2*y))⁻¹ (0 : F) := by
                simpa [hv] using (h₂.times hy).quotient hnum hder
              have hyn : y ≠ (shortCurve a₄ a₆).negY x y := by
                simpa [shortCurve,WeierstrassCurve.Affine.negY] using hyy
              rw [Point.add_self_of_Y_ne hyn]
              simpa only [InfinityResidue,slope_tangent (a₄ := a₄) (a₆ := a₆)
                (show 2*y ≠ 0 by intro hz; apply hyy; linear_combination hz),
                addX_short,addY_short,pow_two] using infinity_of_inverse_slope hx hy hx hslope hd
          · have hdx : x'-x ≠ 0 := sub_ne_zero.mpr (Ne.symm hxx)
            have heq : (y'-y)*(y'+y) = (x'-x)*(x'*x'+x*x'+x*x+a₄) := by
              linear_combination shortEquation.mp he'.1 - shortEquation.mp he.1
            have ⟨hdy,hd⟩ : y'-y ≠ 0 ∧ HasResidue ((y'-y)/(x'-x))⁻¹ (0 : F) := by
              by_cases hv : -v-v = 0
              · have hder := smooth_short_dx hu (by linear_combination -hv)
                have hr : HasResidue (x'*x'+x*x'+x*x+a₄) (3*u*u+b₄) := by
                  convert (((hx'.times hx').plus (hx.times hx')).plus (hx.times hx)).plus ha using 1 <;> ring
                have hR := hr.rational_ne_zero hder
                have hdy : y'-y ≠ 0 := fun hz => (mul_ne_zero hdx hR) (by simpa [hz] using heq.symm)
                refine ⟨hdy,?_⟩
                rw [inv_div,show (x'-x)/(y'-y) = (y'+y)/(x'*x'+x*x'+x*x+a₄) by
                  exact (div_eq_div_iff hdy hR).mpr (by rw [mul_comm (y'+y),heq])]
                simpa using (hy'.plus hy).quotient hr hder
              · have hR := hy'.minus hy
                exact ⟨hR.rational_ne_zero hv,by simpa using (hx'.minus hx).quotient hR hv⟩
            rw [Point.add_of_X_ne hxx]
            simpa only [InfinityResidue,slope_secant hxx,addX_short,addY_short,pow_two] using
              infinity_of_inverse_slope hx hy hx' (div_ne_zero hdy hdx) hd

/-- Addition with at least one finite rational input in the infinity chart.
Both rational arguments are nonzero. -/
def InfinityInputAddition {F : Type*} [Field F] [DecidableEq F]
    (a₄ a₆ : ℚ) (b₄ b₆ : F) : Prop :=
  ∀ (P P' : (shortCurve a₄ a₆).Point) (Q Q' : (shortCurve b₄ b₆).Point),
    P ≠ 0 → P' ≠ 0 → PointResidue P Q → PointResidue P' Q' →
    (Q = 0 ∨ Q' = 0) → PointResidue (P+P') (Q+Q')

theorem pointResidue_add {F : Type*} [Field F] [DecidableEq F]
    {a₄ a₆ : ℚ} {b₄ b₆ : F} (ha : HasResidue a₄ b₄)
    (hinf : InfinityInputAddition a₄ a₆ b₄ b₆)
    {P P' : (shortCurve a₄ a₆).Point} {Q Q' : (shortCurve b₄ b₆).Point}
    (h : PointResidue P Q) (h' : PointResidue P' Q') :
    PointResidue (P+P') (Q+Q') := by
  have eqZero {S : (shortCurve b₄ b₆).Point} (hS : PointResidue (0 : (shortCurve a₄ a₆).Point) S) :
      S = 0 := by
    rcases hS with hS | ⟨hS,_⟩
    · cases S with
      | zero => rfl
      | some => exact hS.elim
    · exact hS
  by_cases hP : P = 0
  · subst P
    rw [eqZero h,zero_add,zero_add]
    exact h'
  by_cases hP' : P' = 0
  · subst P'
    rw [eqZero h',add_zero,add_zero]
    exact h
  by_cases hh : Q = 0 ∨ Q' = 0
  · exact hinf P P' Q Q' hP hP' h h' hh
  push Not at hh
  have haP := h.resolve_right (fun g => hh.1 g.1)
  have haP' := h'.resolve_right (fun g => hh.2 g.1)
  by_cases hsum : Q+Q' = 0
  · exact Or.inr ⟨hsum,affineResidue_add_vertical ha haP haP' hsum⟩
  · exact Or.inl (affineResidue_add ha haP haP' hsum)

theorem pointResidue_nsmul {F : Type*} [Field F] [DecidableEq F]
    {a₄ a₆ : ℚ} {b₄ b₆ : F} (ha : HasResidue a₄ b₄)
    (hinf : InfinityInputAddition a₄ a₆ b₄ b₆)
    {P : (shortCurve a₄ a₆).Point} {Q : (shortCurve b₄ b₆).Point}
    (h : PointResidue P Q) (n : ℕ) : PointResidue (n • P) (n • Q) := by
  induction n with
  | zero =>
    simp only [zero_nsmul]
    exact Or.inl trivial
  | succ n ih =>
    rw [succ_nsmul,succ_nsmul]
    exact pointResidue_add ha hinf ih h

theorem pointResidue_neg {F : Type*} [Field F] {a₄ a₆ : ℚ} {b₄ b₆ : F}
    {P : (shortCurve a₄ a₆).Point} {Q : (shortCurve b₄ b₆).Point}
    (h : PointResidue P Q) : PointResidue (-P) (-Q) := by
  rcases h with ha | ⟨rfl,hi⟩
  · exact Or.inl (affineResidue_neg ha)
  · refine Or.inr ⟨Point.neg_zero,?_⟩
    cases P with
    | zero => trivial
    | some x y hy =>
      rw [Point.neg_some]
      obtain ⟨hyn,hx,ht⟩ := hi
      simpa [InfinityResidue,WeierstrassCurve.Affine.negY,shortCurve,div_neg] using
        And.intro (neg_ne_zero.mpr hyn) (And.intro hx.negative ht.negative)

theorem pointResidue_zsmul {F : Type*} [Field F] [DecidableEq F]
    {a₄ a₆ : ℚ} {b₄ b₆ : F} (ha : HasResidue a₄ b₄)
    (hinf : InfinityInputAddition a₄ a₆ b₄ b₆)
    {P : (shortCurve a₄ a₆).Point} {Q : (shortCurve b₄ b₆).Point}
    (h : PointResidue P Q) (n : ℤ) : PointResidue (n • P) (n • Q) := by
  cases n with
  | ofNat n =>
    change PointResidue ((n : ℤ) • P) ((n : ℤ) • Q)
    simpa only [natCast_zsmul] using pointResidue_nsmul ha hinf h n
  | negSucc n =>
    simpa only [negSucc_zsmul] using pointResidue_neg (pointResidue_nsmul ha hinf h (n+1))

def affineOrdinate {F : Type*} [Field F] {a₄ a₆ : F} :
    (shortCurve a₄ a₆).Point → Option F
  | .zero => none
  | .some _ y _ => some y

theorem pointResidue_ordinate {F : Type*} [Field F] {a₄ a₆ : ℚ} {b₄ b₆ : F}
    {P : (shortCurve a₄ a₆).Point} {Q : (shortCurve b₄ b₆).Point} {y : ℚ} {v : F}
    (h : PointResidue P Q) (hy : affineOrdinate P = some y) (hv : affineOrdinate Q = some v) :
    HasResidue y v := by
  cases P with
  | zero => cases hy
  | some x y' hp =>
    cases Q with
    | zero => cases hv
    | some u v' hq =>
      have h' := h.resolve_right (fun g => Point.some_ne_zero hq g.1)
      have hr : HasResidue y' v' := h'.2
      cases hy
      cases hv
      exact hr

/-- Once a normalized word is interpreted by the two point laws, only the
infinity-chart additions are needed to specialize its affine ordinate. -/
theorem word_ordinate_specializes {F : Type*} [Field F] [DecidableEq F]
    {a₄ a₆ : ℚ} {b₄ b₆ : F} (ha : HasResidue a₄ b₄)
    (hinf : InfinityInputAddition a₄ a₆ b₄ b₆)
    {G T : (shortCurve a₄ a₆).Point} {g t : (shortCurve b₄ b₆).Point}
    (hG : PointResidue G g) (hT : PointResidue T t)
    (n : ℤ) (j : ℕ) {y : ℚ} {v : F}
    (hy : affineOrdinate (n • G + j • T) = some y)
    (hv : affineOrdinate (n • g + j • t) = some v) : HasResidue y v :=
  pointResidue_ordinate (pointResidue_add ha hinf
    (pointResidue_zsmul ha hinf hG n) (pointResidue_nsmul ha hinf hT j)) hy hv

#print axioms shortSmoothSpecializes
#print axioms affineResidue_add
#print axioms affineResidue_add_vertical
#print axioms pointResidue_nsmul
#print axioms word_ordinate_specializes

end EffectiveHeights.ClearedReduction
