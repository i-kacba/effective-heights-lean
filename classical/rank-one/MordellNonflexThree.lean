import MordellSmallOrders
import Mathlib.NumberTheory.FLT.Three

/-! The additional three-torsion abscissa occurs only on the sextic class of
the Fermat cubic, where every rational point is torsion. -/

namespace EffectiveHeights.RankOne

open WeierstrassCurve.Affine

theorem mordell_rescale_equation {k a s x y : ℚ} (hs : s ≠ 0) (hk : k = a*s^6)
    (h : y^2 = x^3+k) : (y/s^3)^2 = (x/s^2)^3+a := by
  rw [div_pow,div_pow,← pow_mul,← pow_mul]
  change y^2/s^6 = x^3/s^6+a
  rw [h,add_div,hk,mul_div_cancel_right₀ _ (pow_ne_zero _ hs)]

private theorem abscissa_neg432 {x y : ℚ} (hx : x ≠ 0) (hxy : y^2 = x^3-432) :
    x^3 = 1728 := by
  let d := (6 : ℚ)*x
  have hd : d ≠ 0 := mul_ne_zero (by norm_num) hx
  let a := (36+y)/d
  let b := (36-y)/d
  have h : a^3+b^3 = (1 : ℚ)^3 := by
    dsimp [a,b]
    rw [div_pow,div_pow,← add_div]
    apply (div_eq_iff (pow_ne_zero _ hd)).mpr
    dsimp [d]
    linear_combination 216*hxy
  have hz : a = 0 ∨ b = 0 := by
    by_contra! hn
    exact (fermatLastTheoremFor_iff_rat.mp fermatLastTheoremThree)
      a b 1 hn.1 hn.2 one_ne_zero h
  have hy : y = -36 ∨ y = 36 := by
    rcases hz with h₁ | h₂
    · have h₀ := (div_eq_zero_iff.mp h₁).resolve_right hd
      exact Or.inl (by linarith only [h₀])
    · have h₀ := (div_eq_zero_iff.mp h₂).resolve_right hd
      exact Or.inr (by linarith only [h₀])
  rcases hy with rfl | rfl <;> norm_num at hxy <;> linarith only [hxy]

theorem mordell_torsion_of_nonflex_coefficient {k s : ℚ} (hs : s ≠ 0)
    (hk : k = -432*s^6) (P : MordellPoint k) : IsTorsion P := by
  have hs₆ : 0 < s^6 := by
    rw [show (6 : ℕ) = 2*3 by decide,pow_mul]
    exact pow_pos (sq_pos_of_ne_zero hs) _
  have hkneg : k < 0 := by rw [hk]; exact mul_neg_of_neg_of_pos (by norm_num) hs₆
  cases P with
  | zero => exact ⟨1,by decide,by simp [← Point.zero_def]⟩
  | some x y h =>
    have he := mordell_affine_equation h
    have hx : x ≠ 0 := by
      intro hx
      rw [hx,zero_pow (by decide : (3 : ℕ) ≠ 0),zero_add] at he
      exact hkneg.not_ge (he ▸ sq_nonneg y)
    have hX : x/s^2 ≠ 0 := div_ne_zero hx (pow_ne_zero _ hs)
    have hxy := mordell_rescale_equation hs hk he
    have hxcube := abscissa_neg432 hX (by simpa [sub_eq_add_neg] using hxy)
    rw [div_pow,← pow_mul] at hxcube
    change x^3/s^6 = 1728 at hxcube
    have hxc := (div_eq_iff hs₆.ne').mp hxcube
    have hcond : x^3 = -4*k := by rw [hk]; linear_combination hxc
    have hy : y ≠ 0 := by
      intro hz
      rw [hz,zero_pow (by decide : (2 : ℕ) ≠ 0),hcond] at he
      linarith only [he,hkneg]
    exact ⟨3,by decide,(mordell_three_nsmul_iff h).mpr ⟨hy,Or.inr hcond⟩⟩

theorem mordell_nonflex_three_forces_torsion {k e f : ℚ} (he : e ≠ 0)
    (hxy : f^2 = e^3+k) (hx : e^3 = -4*k) (P : MordellPoint k) : IsTorsion P := by
  have hf₂ : f^2 = 3*e^3/4 := by linear_combination hxy + hx/4
  have hf : f ≠ 0 := by
    intro hz
    rw [hz,zero_pow (by decide : (2 : ℕ) ≠ 0)] at hf₂
    exact (pow_ne_zero 3 he) (by linarith only [hf₂])
  let s := f/(3*e)
  have hs : s ≠ 0 := div_ne_zero hf (mul_ne_zero (by norm_num) he)
  have hs₂ : s^2 = e/12 := by
    dsimp [s]
    rw [div_pow,hf₂]
    field_simp [he]
    <;> ring
  have heq : e = 12*s^2 := by linear_combination -12*hs₂
  have hk : k = -432*s^6 := by
    rw [heq] at hx
    linear_combination hx/4
  exact mordell_torsion_of_nonflex_coefficient hs hk P

#print axioms mordell_torsion_of_nonflex_coefficient
#print axioms mordell_nonflex_three_forces_torsion

end EffectiveHeights.RankOne
