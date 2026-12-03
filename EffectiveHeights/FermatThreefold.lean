import EffectiveHeights.SemiMagic
import Mathlib.Algebra.Polynomial.SpecificDegree
import Mathlib.Basic.Complex.Basic
import Mathlib.FieldTheory.Minpoly.Field
import Mathlib.NumberTheory.FLT.Three
import Mathlib.Tactic.ComputeDegree
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace EffectiveHeights

open Polynomial

/-- The two defining equations on the positive chart of the empty threefold.
The ruling parameter may be complex. The four selected additive cells are
`A = grid₀₀`, `64D = grid₂₂`, `b = grid₀₁`, and `c = grid₁₀`. -/
def OnEmptyFermatThreefold (grid : Cell → ℚ) : Prop :=
  ∃ t : ℂ,
    (grid (0, 1) : ℂ) = t ^ 6 * (grid (0, 0) + grid (2, 2) / 64 : ℚ) ∧
    (grid (1, 0) : ℂ) = (t + 1) ^ 3 * (grid (0, 0) + 7 * grid (2, 2) / 64 : ℚ)

private def rulingConstant (U V : ℚ) := V ^ 2 - 20 * V + 1 - U
private def rulingLinear (V : ℚ) := 15 * V - 6
private def rulingQuadratic (V : ℚ) := 15 - 6 * V

private theorem ruling_remainder (U V : ℚ) (s : ℂ)
    (hs : s ^ 3 = (V : ℂ)) (ht : (s - 1) ^ 6 = (U : ℂ)) :
    (rulingQuadratic V : ℂ) * s ^ 2 + (rulingLinear V : ℂ) * s + (rulingConstant U V : ℂ) = 0 := by
  unfold rulingQuadratic rulingLinear rulingConstant
  push_cast
  linear_combination ht - (s ^ 3 + (V : ℂ) - 6 * s ^ 2 + 15 * s - 20) * hs

private theorem cubic_has_rational_root (U V : ℚ) (s : ℂ)
    (hs : s ^ 3 = (V : ℂ)) (ht : (s - 1) ^ 6 = (U : ℂ)) : ∃ ρ : ℚ, ρ ^ 3 = V := by
  let f : ℚ[X] := X ^ 3 - C V
  let g : ℚ[X] := C (rulingQuadratic V) * X ^ 2 + C (rulingLinear V) * X + C (rulingConstant U V)
  have fmonic : f.Monic := monic_X_pow_sub_C _ (by decide)
  have fdegree : f.natDegree = 3 := natDegree_X_pow_sub_C _
  have gne : g ≠ 0 := by
    intro h
    have h₁ := congrArg (fun p : ℚ[X] => p.coeff 1) h
    have h₂ := congrArg (fun p : ℚ[X] => p.coeff 2) h
    simp only [g, coeff_add, coeff_C_mul, coeff_X_pow, coeff_X, coeff_C, coeff_zero] at h₁ h₂
    norm_num [rulingLinear, rulingQuadratic] at h₁ h₂
    linarith
  have hgdegree : g.natDegree ≤ 2 := by
    dsimp only [g]
    compute_degree!
  have hf : aeval s f = 0 := by
    simpa [f, sub_eq_zero] using hs
  have hg : aeval s g = 0 := by
    simpa [g] using ruling_remainder U V s hs ht
  by_contra! h
  have hirr : Irreducible f := irreducible_of_degree_le_three_of_not_isRoot
    (by rw [fdegree]; decide) (fun x hx => h x (by simpa [f, IsRoot, sub_eq_zero] using hx))
  have hdvd := minpoly.dvd ℚ s hg
  rw [← minpoly.eq_of_irreducible_of_monic hirr hf fmonic] at hdvd
  have hh := natDegree_le_of_dvd hdvd gne
  omega

/-- A positive point of the ruling curve has a rational parameter. The cubic
equation and its quadratic remainder give a rational cube root of V. The two
other cube roots can satisfy the remainder only at U = -27. -/
theorem empty_fermat_parameter_rational (U V : ℚ) (hU : 0 < U) (hV : 0 < V) (t : ℂ)
    (ht : t ^ 6 = (U : ℂ)) (hv : (t + 1) ^ 3 = (V : ℂ)) : ∃ u : ℚ, (u : ℂ) = t := by
  let s := t + 1
  have hs : s ^ 3 = (V : ℂ) := hv
  have ht' : (s - 1) ^ 6 = (U : ℂ) := by simpa [s] using ht
  obtain ⟨ρ, hρ⟩ := cubic_has_rational_root U V s hs ht'
  have hρpos : 0 < ρ := (show Odd (3 : ℕ) by decide).pow_pos_iff.mp (by simpa only [hρ] using hV)
  have hρC : (ρ : ℂ) ^ 3 = (V : ℂ) := by exact_mod_cast hρ
  suffices hh : s = (ρ : ℂ) by
    refine ⟨ρ - 1, ?_⟩
    push_cast
    rw [← hh]
    simp [s]
  by_contra hne
  have hquad : s ^ 2 + (ρ : ℂ) * s + (ρ : ℂ) ^ 2 = 0 := by
    have hprod : (s - (ρ : ℂ)) * (s ^ 2 + (ρ : ℂ) * s + (ρ : ℂ) ^ 2) = 0 := by
      linear_combination hs - hρC
    exact (mul_eq_zero.mp hprod).resolve_left (sub_ne_zero.mpr hne)
  let A := rulingConstant U V - rulingQuadratic V * ρ ^ 2
  let B := rulingLinear V - rulingQuadratic V * ρ
  have hrem := ruling_remainder U V s hs ht'
  have hlin : (B : ℂ) * s + (A : ℂ) = 0 := by
    dsimp only [A, B]
    push_cast
    linear_combination hrem - (rulingQuadratic V : ℂ) * hquad
  by_cases hb : B = 0
  · have hb' : (ρ - 1) * (ρ + 1) * (2 * ρ + 1) * (ρ + 2) = 0 := by
      unfold B rulingLinear rulingQuadratic at hb
      rw [← hρ] at hb
      linear_combination (1 / 3 : ℚ) * hb
    have hρ1 : ρ = 1 := by
      have h₂ : ρ + 1 ≠ 0 := by positivity
      have h₃ : 2 * ρ + 1 ≠ 0 := by positivity
      have h₄ : ρ + 2 ≠ 0 := by positivity
      exact sub_eq_zero.mp (((mul_eq_zero.mp ((mul_eq_zero.mp
        ((mul_eq_zero.mp hb').resolve_right h₄)).resolve_right h₃)).resolve_right h₂))
    have hV1 : V = 1 := by simpa [hρ1] using hρ.symm
    rw [hρ1] at hquad
    have he : (U : ℂ) = -27 := by
      norm_num [hV1, rulingQuadratic, rulingLinear, rulingConstant] at hrem hquad
      linear_combination 9 * hquad - hrem
    have he' : U = -27 := by exact_mod_cast he
    linarith
  · have hbC : (B : ℂ) ≠ 0 := by exact_mod_cast hb
    have hqs : ((-A / B : ℚ) : ℂ) = s := by
      push_cast
      apply (div_eq_iff hbC).mpr
      linear_combination -hlin
    have hc : (-A / B : ℚ) ^ 3 = V := by exact_mod_cast (by rw [hqs] ; exact hs :
      ((-A / B : ℚ) : ℂ) ^ 3 = (V : ℂ))
    have hh := (show Odd (3 : ℕ) by decide).pow_injective (hc.trans hρ.symm)
    exact hne (by rw [← hqs, hh])

private theorem exclusion_for_four_cubes (a b c d : ℚ)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) (t : ℂ)
    (h₁ : (b : ℂ) ^ 3 = t ^ 6 * (a ^ 3 + d ^ 3 / 64 : ℚ))
    (h₂ : (c : ℂ) ^ 3 = (t + 1) ^ 3 * (a ^ 3 + 7 * d ^ 3 / 64 : ℚ)) : False := by
  let U := b ^ 3 / (a ^ 3 + d ^ 3 / 64)
  let V := c ^ 3 / (a ^ 3 + 7 * d ^ 3 / 64)
  have hU : 0 < U := by dsimp [U]; positivity
  have hV : 0 < V := by dsimp [V]; positivity
  have hU' : t ^ 6 = (U : ℂ) := by
    dsimp [U]
    rw [Rat.cast_div]
    exact (eq_div_iff (by exact_mod_cast (show a ^ 3 + d ^ 3 / 64 ≠ 0 by positivity))).mpr
      (by push_cast; simpa only [Rat.cast_add, Rat.cast_div, Rat.cast_pow, Rat.cast_ofNat] using h₁.symm)
  have hV' : (t + 1) ^ 3 = (V : ℂ) := by
    dsimp [V]
    rw [Rat.cast_div]
    exact (eq_div_iff (by exact_mod_cast (show a ^ 3 + 7 * d ^ 3 / 64 ≠ 0 by positivity))).mpr
      (by push_cast; simpa only [Rat.cast_add, Rat.cast_div, Rat.cast_pow, Rat.cast_mul, Rat.cast_ofNat] using h₂.symm)
  obtain ⟨u, hu⟩ := empty_fermat_parameter_rational U V hU hV t hU' hV'
  have hEq : b ^ 3 = u ^ 6 * (a ^ 3 + d ^ 3 / 64) := by
    rw [← hu] at h₁
    exact_mod_cast h₁
  have hu0 : u ≠ 0 := by
    intro hu0
    rw [hu0, zero_pow (by decide), zero_mul] at hEq
    exact (pow_ne_zero _ hb.ne') hEq
  apply fermatLastTheoremFor_iff_rat.mp fermatLastTheoremThree a (d / 4) (b / u ^ 2)
    ha.ne' (by positivity) (div_ne_zero hb.ne' (pow_ne_zero _ hu0))
  field_simp [hu0]
  linear_combination -64 * hEq

/-- The specified threefold carries no positive rational cube grid. Only the
four ruling cells are needed, so distinctness is unnecessary. -/
theorem additive_cube_grid_fermat_exclusion (r : Cell → ℚ) (hpos : ∀ p, 0 < r p)
    (_hadd : IsAdditiveGrid (fun p => r p ^ 3)) : ¬ OnEmptyFermatThreefold (fun p => r p ^ 3) := by
  rintro ⟨t, h₁, h₂⟩
  exact exclusion_for_four_cubes (r (0, 0)) (r (0, 1)) (r (1, 0)) (r (2, 2))
    (hpos _) (hpos _) (hpos _) (hpos _) t (by simpa using h₁) (by simpa using h₂)

theorem additive_integer_cube_fermat_exclusion (r : Cell → ℕ) (hpos : ∀ p, 0 < r p)
    (hadd : IsAdditiveGrid (fun p => (r p : ℚ) ^ 3)) :
    ¬ OnEmptyFermatThreefold (fun p => (r p : ℚ) ^ 3) :=
  additive_cube_grid_fermat_exclusion (fun p => (r p : ℚ)) (fun p => by exact_mod_cast hpos p) hadd

/-- In original semi-magic order the ruling cells are 00, 21, 22 and 20. -/
theorem semi_magic_cube_fermat_exclusion (r : Cell → ℕ) (hpos : ∀ p, 0 < r p)
    (hmagic : IsSemiMagicGrid (fun p => (r p : ℚ) ^ 3)) :
    ¬ OnEmptyFermatThreefold (semiMagicToAdditive (fun p => (r p : ℚ) ^ 3)) := by
  let x (p : Cell) : ℚ := r (2 * (p.1 + p.2), 2 * (p.1 - p.2))
  have hx (p : Cell) : 0 < x p := by
    change (0 : ℚ) < (r (2 * (p.1 + p.2), 2 * (p.1 - p.2)) : ℚ)
    exact_mod_cast hpos (2 * (p.1 + p.2), 2 * (p.1 - p.2))
  exact additive_cube_grid_fermat_exclusion x hx ((semi_magic_iff_additive _).mp hmagic)

end EffectiveHeights
