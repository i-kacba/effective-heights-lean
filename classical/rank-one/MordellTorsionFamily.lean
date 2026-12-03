import MordellTorsionOrder
import MordellNonflexThree

/-! The three possible families of offsets of a rank-positive Mordell model.
The remaining input is the rational abscissa statement for the fixed curve
of conductor 36. -/

namespace EffectiveHeights.RankOne

open WeierstrassCurve.Affine

/-- On the fixed Mordell curve of coefficient one, the affine points off
the coordinate axes have abscissa two. -/
def MordellOneAbscissa : Prop :=
  ∀ x y : ℚ, y^2 = x^3+1 → x ≠ 0 → y ≠ 0 → x = 2

private theorem mordell_torsion_sixth_power (hone : MordellOneAbscissa)
    {k s : ℚ} (hs : s ≠ 0) (hk : k = s^6) (P : MordellPoint k) : IsTorsion P := by
  have hk₀ : k ≠ 0 := by rw [hk]; exact pow_ne_zero _ hs
  cases P with
  | zero => exact ⟨1,by decide,by simp [← Point.zero_def]⟩
  | some x y h =>
    let P : MordellPoint k := .some x y h
    change IsTorsion P
    by_cases hy : y = 0
    · exact ⟨2,by decide,(mordell_two_nsmul_iff h).mpr hy⟩
    by_cases hx : x = 0
    · exact ⟨3,by decide,(mordell_three_nsmul_iff h).mpr ⟨hy,Or.inl hx⟩⟩
    have H := mordell_rescale_equation hs (a := 1) (by rwa [one_mul])
      (mordell_affine_equation h)
    have hX := hone _ _ H (div_ne_zero hx (pow_ne_zero _ hs)) (div_ne_zero hy (pow_ne_zero _ hs))
    have hx' := (div_eq_iff (pow_ne_zero 2 hs)).mp hX
    have hx8 : x^3 = 8*k := by rw [hx',hk]; ring
    have hD : pointAbscissa ((2 : ℕ) • P) = 0 := by
      change pointAbscissa ((2 : ℕ) • Point.some x y h) = 0
      rw [mordell_double_x h hy,hx8,sub_self,mul_zero,zero_div]
    cases hQ : (2 : ℕ) • P with
    | zero => exact ⟨2,by decide,hQ⟩
    | some X Y H =>
      have hX0 : X = 0 := by simpa [hQ,pointAbscissa] using hD
      have hy' : Y ≠ 0 := by
        intro hz
        have hbad := mordell_affine_equation H
        simp [hX0,hz] at hbad
        exact hk₀ hbad.symm
      have h3 := (mordell_three_nsmul_iff H).mpr ⟨hy',Or.inl hX0⟩
      refine ⟨6,by decide,?_⟩
      change ((3 : ℕ) * 2) • P = 0
      rw [← smul_smul,hQ]
      exact h3

private theorem mordell_torsion_of_square_cube (hone : MordellOneAbscissa)
    {k e m : ℚ} (hk : k ≠ 0) (he : e^3 = -k) (hm : m^2 = k)
    (P : MordellPoint k) : IsTorsion P := by
  let c := -e
  have hc : c^3 = k := by dsimp [c]; linear_combination -he
  have hc₀ : c ≠ 0 := by intro h; exact hk (by simpa [h] using hc.symm)
  have hm₀ : m ≠ 0 := by intro h; exact hk (by simpa [h] using hm.symm)
  let s := m/c
  have hs : s ≠ 0 := div_ne_zero hm₀ hc₀
  have hs₂ : s^2 = c := by
    dsimp [s]
    rw [div_pow,hm,← hc]
    field_simp [hc₀]
  have hk' : k = s^6 := by
    rw [show (6 : ℕ) = 2*3 by decide,pow_mul,hs₂,hc]
  exact mordell_torsion_sixth_power hone hs hk' P

private theorem two_torsion_point {k : ℚ} (hk : k ≠ 0) (T : MordellPoint k)
    (h₂ : (2 : ℕ) • T = 0) (hn : T ≠ 0) :
    ∃ (e : ℚ) (he : e^3 = -k),
      T = shortPoint k hk e 0 (by linarith only [he]) := by
  cases T with
  | zero => exact (hn rfl).elim
  | some x y hx =>
    have hy := (mordell_two_nsmul_iff hx).mp h₂
    subst y
    have h := mordell_affine_equation hx
    refine ⟨x, by linarith only [h],?_⟩
    rfl

private theorem rank_positive_three_torsion_point {k : ℚ} (hk : k ≠ 0)
    {G : MordellPoint k} (hG : ¬ IsTorsion G) (T : MordellPoint k)
    (h₃ : (3 : ℕ) • T = 0) (hn : T ≠ 0) :
    ∃ (m : ℚ) (hm : m^2 = k),
      T = shortPoint k hk 0 m (by simpa using hm) := by
  cases T with
  | zero => exact (hn rfl).elim
  | some x y h =>
    have he := mordell_affine_equation h
    by_cases hx : x=0
    · subst x
      refine ⟨y,by simpa using he,?_⟩
      rfl
    · exact (hG (mordell_nonflex_three_forces_torsion hx he
        (((mordell_three_nsmul_iff h).mp h₃).2.resolve_left hx) G)).elim

/-- The factorisation of six is applied to the three given offsets. A
nonzero two-part and a nonzero three-part would force the rank-zero class
of the curve of coefficient one. -/
theorem offsetFamily_of_six (hone : MordellOneAbscissa)
    (L : Line) (P : CyclicPresentation L) (h₆ : ∀ i, (6 : ℕ) • P.offset i = 0) :
    OffsetFamily L P := by
  let U (i : Fin 3) := (3 : ℕ) • P.offset i
  let V (i : Fin 3) := -((2 : ℕ) • P.offset i)
  have hU (i : Fin 3) : (2 : ℕ) • U i = 0 := by
    change (2 : ℕ) • ((3 : ℕ) • P.offset i) = 0
    rw [smul_smul]
    exact h₆ i
  have hV (i : Fin 3) : (3 : ℕ) • V i = 0 := by
    change (3 : ℕ) • -((2 : ℕ) • P.offset i) = 0
    have hneg (Q : MordellPoint L.k) : (3 : ℕ) • -Q = -((3 : ℕ) • Q) := by
      rw [succ_nsmul (-Q) 2,succ_nsmul Q 2]
      simp only [two_nsmul]
      abel
    rw [hneg,smul_smul,show (3 : ℕ)*2=6 by decide,h₆ i,neg_zero]
  have ht (i : Fin 3) : P.offset i = U i+V i := by
    dsimp only [U,V]
    rw [succ_nsmul (P.offset i) 2]
    abel
  by_cases hu : ∀ i, U i = 0
  · have hEq (i : Fin 3) : P.offset i = V i := by rw [ht i,hu i,zero_add]
    by_cases hv : ∀ i, V i = 0
    · exact Or.inl (fun i => (hEq i).trans (hv i))
    · obtain ⟨i,hi⟩ := not_forall.mp hv
      obtain ⟨m,hm,_⟩ := rank_positive_three_torsion_point L.k_ne_zero
        P.generator_nontorsion (V i) (hV i) hi
      refine Or.inr (Or.inr ⟨m,hm,?_⟩)
      intro j
      rw [hEq j]
      by_cases hj : V j = 0
      · exact Or.inl hj
      · obtain ⟨m',hm',hP⟩ := rank_positive_three_torsion_point L.k_ne_zero
          P.generator_nontorsion (V j) (hV j) hj
        have hsame : (m'-m)*(m'+m) = 0 := by linear_combination hm'-hm
        rcases mul_eq_zero.mp hsame with h₀ | h₀
        · have e := sub_eq_zero.mp h₀
          subst m'
          exact Or.inr (Or.inl hP)
        · have e := eq_neg_of_add_eq_zero_left h₀
          subst m'
          exact Or.inr (Or.inr hP)
  · obtain ⟨i,hi⟩ := not_forall.mp hu
    obtain ⟨e,he,_⟩ := two_torsion_point L.k_ne_zero (U i) (hU i) hi
    have hv (j : Fin 3) : V j = 0 := by
      by_contra h
      obtain ⟨m,hm,_⟩ := rank_positive_three_torsion_point L.k_ne_zero
        P.generator_nontorsion (V j) (hV j) h
      exact P.generator_nontorsion
        (mordell_torsion_of_square_cube hone L.k_ne_zero he hm P.generator)
    refine Or.inr (Or.inl ⟨e,he,?_⟩)
    intro j
    rw [ht j,hv j,add_zero]
    by_cases hj : U j = 0
    · exact Or.inl hj
    · obtain ⟨f,hf,hP⟩ := two_torsion_point L.k_ne_zero (U j) (hU j) hj
      have hef : f = e := (Odd.strictMono_pow (show Odd 3 by decide)).injective (hf.trans he.symm)
      subst f
      exact Or.inr hP

theorem mordellTorsionFamily_of_one (hone : MordellOneAbscissa)
    (L : Line) (P : CyclicPresentation L) : OffsetFamily L P :=
  offsetFamily_of_six hone L P (fun i => mordell_six_nsmul_torsion L.k_ne_zero (P.offset_torsion i))

#print axioms offsetFamily_of_six
#print axioms mordellTorsionFamily_of_one

end EffectiveHeights.RankOne
