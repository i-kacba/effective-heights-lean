import EffectiveHeights.Depth
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Basic.Real.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Module

namespace EffectiveHeights.Squares

/-- The tangent identities for the doubled point on the congruent-number twist. -/
theorem congruent_tangent {R : Type*} [CommRing R] (a b c D : R)
    (ha : D = c ^ 2 - a ^ 2) (hb : D = b ^ 2 - c ^ 2) :
    let U := (c + a) * (c + b)
    let V := U * (a + b)
    let l := a + b + c
    V ^ 2 = U ^ 3 - D ^ 2 * U ∧ 2 * V * l = 3 * U ^ 2 - D ^ 2 ∧
      l ^ 2 - 2 * U = c ^ 2 ∧ l * (U - c ^ 2) - V = a * b * c := by
  dsimp only
  have hprod : (c ^ 2 - a ^ 2) * (c ^ 2 - b ^ 2) = -D ^ 2 := by
    rw [← ha, show c ^ 2 - b ^ 2 = -D by linear_combination hb]
    ring
  have hsq : (a + b) ^ 2 - (c + a) * (c + b) = (c - a) * (c - b) := by
    linear_combination ha - hb
  have ht : 2 * (a + b) * (a + b + c) - 3 * ((c + a) * (c + b)) = (c - a) * (c - b) := by
    linear_combination 2 * (ha - hb)
  have hU : (c + a) * (c + b) * ((c - a) * (c - b)) = -D ^ 2 := by
    linear_combination hprod
  refine ⟨?_, ?_, ?_, ?_⟩
  · linear_combination ((c + a) * (c + b)) ^ 2 * hsq + ((c + a) * (c + b)) * hU
  · linear_combination ((c + a) * (c + b)) * ht + hU
  · linear_combination ha - hb
  · ring

def doublingNumerator {R : Type*} [CommRing R] (A B : R) : R := (A ^ 2 + B ^ 2) ^ 2

def doublingDenominator {R : Type*} [CommRing R] (A B : R) : R := 4 * A * B * (A ^ 2 - B ^ 2)

theorem doubling_sum {R : Type*} [CommRing R] (A B : R) :
    doublingNumerator A B + doublingDenominator A B = (A + B) ^ 4 - 4 * A * B ^ 2 * (A + 2 * B) := by
  unfold doublingNumerator doublingDenominator
  ring

theorem doubling_sup_norm (A B : ℝ) :
    max |doublingNumerator A B| |doublingDenominator A B| = doublingNumerator A B := by
  rw [abs_of_nonneg (sq_nonneg _), max_eq_left_iff]
  apply abs_le.mpr
  unfold doublingNumerator doublingDenominator
  constructor
  · nlinarith only [sq_nonneg (A ^ 2 + 2 * A * B - B ^ 2)]
  · nlinarith only [sq_nonneg (A ^ 2 - 2 * A * B - B ^ 2)]

/-- The six row and column signs are determined by the nine products and the
column parity constraint. -/
theorem six_signs_trivial : ∀ u v : Fin 3 → ZMod 2,
    (∀ i j, u i + v j = 0) → v 0 + v 1 + v 2 = 0 →
      (∀ i, u i = 0) ∧ (∀ j, v j = 0) := by
  decide

theorem eight_signs_trivial : ∀ (u v : Fin 3 → ZMod 2) (d : Fin 2 → ZMod 2),
    (∀ i j, u i + v j = 0) → v 0 + v 1 + v 2 = 0 → d 0 = 0 → d 1 = 0 →
      (∀ i, u i = 0) ∧ (∀ j, v j = 0) ∧ ∀ k, d k = 0 := by
  intro u v d huv hv h₀ h₁
  obtain ⟨hu, hv'⟩ := six_signs_trivial u v huv hv
  exact ⟨hu, hv', Fin.forall_fin_succ.mpr ⟨h₀, Fin.forall_fin_one.mpr h₁⟩⟩

theorem secant_product {R : Type*} [CommRing R] (x z y w : R)
    (hy : y ^ 2 = x ^ 3 - x) (hw : w ^ 2 = z ^ 3 - z) :
    let B := (x + z) * (x * z - 1)
    let C := 2 * y * w
    (B - C) * (B + C) = (x - z) ^ 2 * (x * z + 1) ^ 2 := by
  dsimp only
  have hp : (y * w) ^ 2 = (x ^ 3 - x) * (z ^ 3 - z) := by rw [mul_pow, hy, hw]
  linear_combination -4 * hp

theorem secant_positive_bound (x z y w : ℝ) (hx : 1 < x) (hz : 1 < z)
    (hy : y ^ 2 = x ^ 3 - x) (hw : w ^ 2 = z ^ 3 - z) :
    0 < |2 * y * w| ∧ |2 * y * w| ≤ (x + z) * (x * z - 1) := by
  have hy₀ (t u : ℝ) (ht : 1 < t) (hu : u ^ 2 = t ^ 3 - t) : u ≠ 0 := by
    intro e
    have hsq : 0 < (t - 1) * (t + 1) := mul_pos (by linarith) (by linarith)
    have hp : 0 < t * ((t - 1) * (t + 1)) := mul_pos (by linarith) hsq
    rw [e] at hu
    nlinarith only [hp, hu]
  have hB : 0 ≤ (x + z) * (x * z - 1) := by
    have h : 1 * 1 ≤ x * z := mul_le_mul hx.le hz.le (by norm_num) (by linarith)
    exact mul_nonneg (by linarith) (by linarith)
  refine ⟨abs_pos.mpr (mul_ne_zero (mul_ne_zero (by norm_num) (hy₀ x y hx hy)) (hy₀ z w hz hw)), ?_⟩
  apply (sq_le_sq₀ (abs_nonneg _) hB).mp
  rw [sq_abs]
  have h := secant_product x z y w hy hw
  nlinarith only [h, mul_nonneg (sq_nonneg (x - z)) (sq_nonneg (x * z + 1))]

private theorem product_eq_scaled_min {Γ₀ : Type*} [LinearOrderedCommGroupWithZero Γ₀]
    (a b c d : Γ₀) (hab : max a b = d) (hac : max a c = d) (hbc : max b c = d) :
    a * b * c = d ^ 2 * min a (min b c) := by
  have ha : a ≤ d := hab ▸ le_max_left a b
  have hb : b ≤ d := hab ▸ le_max_right a b
  have hc : c ≤ d := hac ▸ le_max_right a c
  have h : (a = d ∧ b = d) ∨ (a = d ∧ c = d) ∨ (b = d ∧ c = d) := by
    rcases max_choice a b with h | h <;> rcases max_choice a c with h' | h' <;>
      rcases max_choice b c with h'' | h'' <;> grind
  rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · simp [min_eq_right hc, pow_two]
  · simp [min_eq_left hb, min_eq_right hb, pow_two, mul_comm, mul_left_comm]
  · simp [min_eq_left ha, pow_two, mul_comm, mul_left_comm]

/-- Multiplicative form of the opposite-axis valuation identity at odd places.
The unit condition on 2 ensures that at most one of the three arguments can have
valuation strictly larger than that of the step when the centre is integral
relative to the step. The formulation also covers a zero argument. -/
theorem opposite_axis_depth {K Γ₀ : Type*} [Field K] [LinearOrderedCommGroupWithZero Γ₀]
    (v : Valuation K Γ₀) (m D S : K) (hD : D ≠ 0) (hS : S ≠ 0) (h2 : v 2 = 1) :
    max 1 (min (v (m - D)) (min (v m) (v (m + D))) / v S) =
      if v D < v m ∧ v S < v m then v m / v S
      else if v S < v D ∧ v m ≤ v D then
        max 1 (v D * v ((m / D) ^ 3 - m / D) / v S)
      else 1 := by
  have hD₀ : v D ≠ 0 := v.ne_zero_iff.mpr hD
  have hS₀ : 0 < v S := pos_iff_ne_zero.mpr (v.ne_zero_iff.mpr hS)
  by_cases hm : v D < v m
  · rw [v.map_sub_eq_of_lt_left hm, v.map_add_eq_of_lt_left hm, min_self, min_self]
    by_cases hsm : v S < v m
    · rw [ite_eq_left ⟨hm, hsm⟩, max_eq_right (one_le_div₀ hS₀ |>.mpr hsm.le)]
    · rw [ite_eq_right (fun h => hsm h.2), ite_eq_right (fun h => hm.not_ge h.2),
        max_eq_left (div_le_one₀ hS₀ |>.mpr (le_of_not_gt hsm))]
  · have hm' : v m ≤ v D := le_of_not_gt hm
    rw [ite_eq_right (fun h => hm h.1)]
    by_cases hs : v S < v D
    · rw [ite_eq_left ⟨hs, hm'⟩]
      have hminus := v.map_sub_le hm' (le_refl (v D))
      have hplus := v.map_add_le hm' (le_refl (v D))
      have paired {x y : K} (hx : v x ≤ v D) (hy : v y ≤ v D) (hxy : v (x - y) = v D) :
          max (v x) (v y) = v D := le_antisymm (max_le hx hy) (hxy ▸ v.map_sub x y)
      have h₁ : max (v (m - D)) (v m) = v D := by
        apply paired hminus hm'
        rw [show (m - D) - m = -D by ring, v.map_neg]
      have h₂ : max (v (m - D)) (v (m + D)) = v D := by
        apply paired hminus hplus
        rw [show (m - D) - (m + D) = -(2 * D) by ring, v.map_neg, map_mul, h2, one_mul]
      have h₃ : max (v m) (v (m + D)) = v D := by
        apply paired hm' hplus
        rw [show m - (m + D) = -D by ring, v.map_neg]
      have hprod := product_eq_scaled_min _ _ _ _ h₁ h₂ h₃
      have hpoly : (m / D) ^ 3 - m / D = (m - D) * m * (m + D) / D ^ 3 := by
        field_simp [hD]
        ring
      have heq : v ((m / D) ^ 3 - m / D) = min (v (m - D)) (min (v m) (v (m + D))) / v D := by
        rw [hpoly, v.map_div, v.map_pow, map_mul, map_mul, hprod]
        apply (div_eq_div_iff (pow_ne_zero _ hD₀) hD₀).mpr
        rw [pow_succ (v D) 2]
        ac_rfl
      rw [heq, mul_div_cancel₀ _ hD₀]
    · rw [ite_eq_right (fun h => hs h.1), max_eq_left]
      apply (div_le_one₀ hS₀).mpr
      exact (min_le_right _ _).trans ((min_le_left _ _).trans (hm'.trans (le_of_not_gt hs)))

abbrev AxisPolynomial := MvPolynomial (Fin 2) ℚ

private noncomputable def axisNumerator (i : Fin 8) : AxisPolynomial :=
  let r := MvPolynomial.X 0
  let t := MvPolynomial.X 1
  ![r - t, r, r + t, r - 1, r, r + 1, r, r] i

private noncomputable def axisDenominator (i : Fin 8) : AxisPolynomial :=
  let t := MvPolynomial.X 1
  ![1, 1, 1, t, t, t, t - 1, t + 1] i

private noncomputable def clearedPartial (i : Fin 8) (v : Fin 2) : AxisPolynomial :=
  MvPolynomial.pderiv v (axisNumerator i) * axisDenominator i -
    axisNumerator i * MvPolynomial.pderiv v (axisDenominator i)

/-- The numerator of the two-by-two Jacobian after clearing the squares of the
two abscissa denominators. Indices 0 through 2 denote the rows, 3 through 5 the
columns, and 6 and 7 the two diagonals. -/
noncomputable def axisJacobianNumerator (i j : Fin 8) : AxisPolynomial :=
  clearedPartial i 0 * clearedPartial j 1 - clearedPartial i 1 * clearedPartial j 0

private def jacobianSample : AxisPolynomial →+* ℚ := MvPolynomial.eval ![5, 7]

private theorem clearedPartial_sample (i : Fin 8) :
    jacobianSample (clearedPartial i 0) = ![1, 1, 1, 7, 7, 7, 6, 8] i ∧
      jacobianSample (clearedPartial i 1) = ![-1, 0, 1, -4, -5, -6, -5, -5] i := by
  fin_cases i <;> norm_num [jacobianSample, clearedPartial, axisNumerator, axisDenominator,
    MvPolynomial.pderiv_X]

/-- Every pair has a nonzero Jacobian numerator, detected at `(r,t)=(5,7)`. -/
theorem axis_jacobian_nonzero (i j : Fin 8) (hij : i ≠ j) : axisJacobianNumerator i j ≠ 0 := by
  have hsample : ∀ i j : Fin 8, i ≠ j →
      (![1, 1, 1, 7, 7, 7, 6, 8] : Fin 8 → ℚ) i * (![-1, 0, 1, -4, -5, -6, -5, -5] : Fin 8 → ℚ) j -
      (![-1, 0, 1, -4, -5, -6, -5, -5] : Fin 8 → ℚ) i * (![1, 1, 1, 7, 7, 7, 6, 8] : Fin 8 → ℚ) j ≠ 0 := by
    intro a b hab
    fin_cases a <;> fin_cases b <;> first | exact (hab rfl).elim | norm_num
  intro hz
  have hz' := congrArg jacobianSample hz
  simp only [axisJacobianNumerator, map_zero, map_sub, map_mul,
    (clearedPartial_sample i).1, (clearedPartial_sample i).2,
    (clearedPartial_sample j).1, (clearedPartial_sample j).2] at hz'
  exact hsample i j hij hz'

/-- Sign projections isolate a single summand whose character is unique. In
particular, a nonzero wedge term carrying its own character cannot cancel. -/
theorem distinct_sign_sum_ne_zero {F V ι σ : Type*} [Field F] [CharZero F]
    [AddCommGroup V] [Module F V] [Fintype ι] [Fintype σ]
    (χ : ι → σ → Bool) (hχ : Function.Injective χ) (T : σ → V →ₗ[F] V)
    (w : ι → V) (hT : ∀ s j, T s (w j) = if χ j s then -w j else w j)
    (a : ι → F) (i : ι) (ha : a i ≠ 0) (hw : w i ≠ 0) : ∑ j, a j • w j ≠ 0 := by
  classical
  let proj (s : σ) : V →ₗ[F] V :=
    (1 / 2 : F) • (LinearMap.id + if χ i s then -T s else T s)
  have proj_apply (s : σ) (j : ι) :
      proj s (w j) = if χ i s = χ j s then w j else 0 := by
    cases hi : χ i s <;> cases hj : χ j s <;>
      simp [proj, hT, hi, hj] <;> module
  let combined (l : List σ) : V →ₗ[F] V := l.foldr (fun s f => (proj s).comp f) LinearMap.id
  have combined_apply (l : List σ) (j : ι) :
      combined l (w j) = if ∀ s ∈ l, χ i s = χ j s then w j else 0 := by
    induction l with
    | nil => simp [combined]
    | cons s l ih =>
      simp only [combined, List.foldr_cons, LinearMap.comp_apply] at ih ⊢
      rw [ih]
      simp only [List.forall_mem_cons]
      by_cases hl : ∀ t ∈ l, χ i t = χ j t
      · rw [ite_eq_left hl, proj_apply]
        by_cases hs : χ i s = χ j s
        · rw [ite_eq_left hs, ite_eq_left ⟨hs, hl⟩]
        · rw [ite_eq_right hs, ite_eq_right (fun h => hs h.1)]
      · rw [ite_eq_right hl, map_zero, ite_eq_right (fun h => hl h.2)]
  let P := combined (Finset.univ : Finset σ).toList
  have hP (j : ι) : P (w j) = if i = j then w j else 0 := by
    change combined (Finset.univ : Finset σ).toList (w j) = _
    rw [combined_apply]
    simp only [Finset.mem_toList, Finset.mem_univ, true_implies]
    have heq : (∀ s, χ i s = χ j s) ↔ i = j := ⟨fun h => hχ (funext h), fun h => h ▸ fun _ => rfl⟩
    by_cases hij : i = j
    · rw [ite_eq_left (heq.mpr hij), ite_eq_left hij]
    · rw [ite_eq_right (fun h => hij (heq.mp h)), ite_eq_right hij]
  intro hz
  have heval := congrArg P hz
  simp only [map_sum, map_smul, hP, smul_ite, smul_zero, Finset.sum_ite_eq,
    Finset.mem_univ, ite_true, map_zero] at heval
  exact (smul_ne_zero ha hw) heval

end EffectiveHeights.Squares
