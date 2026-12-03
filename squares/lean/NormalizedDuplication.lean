import DuplicationOrbit
import EffectiveHeights.SquaresDuplication
import EffectiveHeights.SquaresRankTwo.Reduction
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination


namespace EffectiveHeights.Squares22

open WeierstrassCurve.Affine WeierstrassCurve.Affine.Point
open EffectiveHeights.Squares (doublingNumerator doublingDenominator doubling_gcd_and_parity
  doubling_sup_norm)

/-- Reduced homogeneous coordinates of `x/d`, with positive denominator at
finite points and `[1 : 0]` at infinity. -/
noncomputable def normalizedAbscissa {d : ℚ} (P : (congruentCurve d).Point) : ℤ × ℤ :=
  if P = 0 then (1, 0) else ((P.xRep 0 / d).num, (P.xRep 0 / d).den)

@[simp] theorem normalizedAbscissa_zero (d : ℚ) :
    normalizedAbscissa (0 : (congruentCurve d).Point) = (1, 0) := by
  simp [normalizedAbscissa]

theorem normalizedAbscissa_coprime {d : ℚ} (P : (congruentCurve d).Point) :
    Int.gcd (normalizedAbscissa P).1 (normalizedAbscissa P).2 = 1 := by
  by_cases h : P = 0
  · simp [h]
  · simp only [normalizedAbscissa, if_neg h]
    exact (P.xRep 0 / d).reduced.gcd_eq_one

/-- The sum and difference of the two duplication forms are squares. -/
theorem doubling_forms_sq {R : Type*} [CommRing R] (a b : R) :
    doublingNumerator a b + doublingDenominator a b = (a^2 + 2*a*b - b^2)^2 ∧
    doublingNumerator a b - doublingDenominator a b = (a^2 - 2*a*b - b^2)^2 := by
  unfold doublingNumerator doublingDenominator
  constructor <;> ring

theorem doubling_common_prime_eq_two {a b : ℤ} (hab : Int.gcd a b = 1) {p : ℕ}
    (hp : p.Prime) (hN : (p : ℤ) ∣ doublingNumerator a b)
    (hD : (p : ℤ) ∣ doublingDenominator a b) : p = 2 := by
  have hg := (doubling_gcd_and_parity a b hab).1
  have hdiv := Int.dvd_gcd hN hD
  split_ifs at hg
  · rw [hg] at hdiv
    rw [show (4 : ℕ) = 2*2 by decide, hp.dvd_mul, or_self] at hdiv
    exact (Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp hdiv
  · rw [hg] at hdiv
    exact (hp.ne_one (Nat.dvd_one.mp hdiv)).elim

private theorem tangent_data {d x y : ℚ} (h : (congruentCurve d).Nonsingular x y) :
    y^2 = x^3 - d^2*x ∧
    ((.some x y h : (congruentCurve d).Point) + .some x y h = 0 ↔ y = 0) := by
  have he := ((congruentCurve d).equation_iff x y).mp h.1
  simp [congruentCurve] at he
  refine ⟨by linear_combination he, ?_⟩
  have hn : (congruentCurve d).negY x y = -y := by simp [congruentCurve, negY]
  by_cases hy : y = 0
  · exact iff_of_true (add_self_of_Y_eq (by rw [hn, hy, _root_.neg_zero])) hy
  · have hnot : y ≠ (congruentCurve d).negY x y := by rw [hn]; intro h'; apply hy; linarith
    rw [add_self_of_Y_ne hnot]
    exact iff_of_false (some_ne_zero _) hy

private theorem tangent_x {d x y : ℚ} (h : (congruentCurve d).Nonsingular x y)
    (hy : y ≠ 0) :
    4*y^2 * ((.some x y h : (congruentCurve d).Point) + .some x y h).xRep 0 = (x^2+d^2)^2 := by
  have hn : (congruentCurve d).negY x y = -y := by simp [congruentCurve, negY]
  have hnot : y ≠ (congruentCurve d).negY x y := by rw [hn]; intro h'; apply hy; linarith
  have hall := (tangent_data h).1
  rw [add_self_of_Y_ne hnot]
  simp only [xRep_some, Matrix.cons_val_zero]
  rw [addX, slope_of_Y_ne rfl hnot, hn]
  simp only [congruentCurve, mul_zero, zero_mul, add_zero, sub_zero, sub_neg_eq_add]
  have hy2 : y+y ≠ 0 := by intro hf; apply hy; linarith
  have cancel : 4*y^2*((3*x^2-d^2)/(y+y))^2 = (3*x^2-d^2)^2 := by
    rw [div_pow]
    field_simp [hy2]
    ring
  linear_combination cancel - 8*x*hall

/-- The homogeneous duplication formula, also at two-torsion and infinity. -/
theorem normalizedAbscissa_double_cross {d : ℚ} (hd : d ≠ 0)
    (P : (congruentCurve d).Point) :
    let a := (normalizedAbscissa P).1
    let b := (normalizedAbscissa P).2
    let u := (normalizedAbscissa (P + P)).1
    let v := (normalizedAbscissa (P + P)).2
    doublingNumerator a b * v = doublingDenominator a b * u := by
  cases P with
  | zero =>
    rw [← Point.zero_def, zero_add]
    simp [doublingNumerator, doublingDenominator]
  | some x y h =>
    let P : (congruentCurve d).Point := .some x y h
    let q := x/d
    have hp : normalizedAbscissa P = (q.num, (q.den : ℤ)) := by
      change (if P = 0 then (1,0) else ((P.xRep 0/d).num, ((P.xRep 0/d).den : ℤ))) = _
      rw [if_neg (some_ne_zero h)]
      rfl
    have hx : (q.num : ℚ) * d = (q.den : ℚ) * x := by
      have hden : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_ne_zero
      have hj := (div_eq_div_iff hden hd).mp q.num_div_den
      simpa [q, mul_comm] using hj
    have hx' : (q.num : ℚ) = (q.den : ℚ)*x/d := (eq_div_iff hd).2 hx
    have hN : ((doublingNumerator q.num (q.den : ℤ) : ℤ) : ℚ) =
        (q.den : ℚ)^4 * (x^2+d^2)^2 / d^4 := by
      push_cast [doublingNumerator]
      rw [hx']
      field_simp
    have hD : ((doublingDenominator q.num (q.den : ℤ) : ℤ) : ℚ) =
        (q.den : ℚ)^4 * (4*y^2) / d^3 := by
      push_cast [doublingDenominator]
      rw [hx']
      field_simp
      have he := (tangent_data h).1
      linear_combination -he
    change doublingNumerator (normalizedAbscissa P).1 (normalizedAbscissa P).2 *
      (normalizedAbscissa (P+P)).2 = doublingDenominator (normalizedAbscissa P).1
        (normalizedAbscissa P).2 * (normalizedAbscissa (P+P)).1
    rw [hp]
    by_cases hy : y = 0
    · rw [(tangent_data h).2.mpr hy, normalizedAbscissa_zero]
      have hz : ((doublingDenominator q.num (q.den : ℤ) : ℤ) : ℚ) = 0 := by simp [hD, hy]
      norm_cast at hz
      simp [hz]
    · have hfin : P + P ≠ 0 := fun hh => hy ((tangent_data h).2.mp hh)
      let q' := (P+P).xRep 0/d
      have hcoord : normalizedAbscissa (P+P) = (q'.num, (q'.den : ℤ)) := by
        simp [normalizedAbscissa, hfin, q']
      rw [hcoord]
      have hden : (q'.den : ℚ) ≠ 0 := by exact_mod_cast q'.den_ne_zero
      have hj := (div_eq_div_iff hden hd).mp q'.num_div_den
      change (q'.num : ℚ) * d = (P+P).xRep 0 * q'.den at hj
      have hj' : (q'.num : ℚ) = (P+P).xRep 0 * q'.den / d := (eq_div_iff hd).2 hj
      have ht := tangent_x h hy
      change 4*y^2*(P+P).xRep 0 = _ at ht
      have hcross : ((doublingNumerator q.num (q.den : ℤ) : ℤ) : ℚ) * (q'.den : ℚ) =
          ((doublingDenominator q.num (q.den : ℤ) : ℤ) : ℚ) * (q'.num : ℚ) := by
        rw [hN,hD,hj']
        field_simp
        linear_combination -ht
      dsimp only
      exact_mod_cast hcross

/-- The common factor of the two homogeneous coordinates has absolute value
equal to the exact gcd of the integer forms. -/
theorem normalizedAbscissa_double_factor {d : ℚ} (hd : d ≠ 0)
    (P : (congruentCurve d).Point) :
    let a := (normalizedAbscissa P).1
    let b := (normalizedAbscissa P).2
    let u := (normalizedAbscissa (P + P)).1
    let v := (normalizedAbscissa (P + P)).2
    let N := doublingNumerator a b
    let D := doublingDenominator a b
    ∃ c : ℤ, N = c*u ∧ D = c*v ∧ c.natAbs = Int.gcd N D := by
  let a := (normalizedAbscissa P).1
  let b := (normalizedAbscissa P).2
  let u := (normalizedAbscissa (P+P)).1
  let v := (normalizedAbscissa (P+P)).2
  let N := doublingNumerator a b
  let D := doublingDenominator a b
  have hcop : IsCoprime u v := Int.isCoprime_iff_gcd_eq_one.mpr (normalizedAbscissa_coprime (P+P))
  have hcross : N*v = D*u := normalizedAbscissa_double_cross hd P
  obtain ⟨s,t,h⟩ := hcop
  let c := s*N+t*D
  have hN : N = c*u := by unfold c; linear_combination -N*h + t*hcross
  have hD : D = c*v := by unfold c; linear_combination -D*h - s*hcross
  have hG : (Int.gcd N D : ℤ) = c.natAbs := by
    rw [hN,hD,Int.coe_gcd,gcd_mul_left,← Int.coe_gcd,show Int.gcd u v = 1 from normalizedAbscissa_coprime (P+P)]
    simp [← Int.abs_eq_normalize]
  exact ⟨c,hN,hD,by exact_mod_cast hG.symm⟩

/-- Every rational double has an odd numerator and an even denominator in the
normalized abscissa, including the homogeneous representative of infinity. -/
theorem normalizedAbscissa_double_parity {d : ℚ} (hd : d ≠ 0)
    (P : (congruentCurve d).Point) :
    Odd (normalizedAbscissa (P+P)).1 ∧ Even (normalizedAbscissa (P+P)).2 := by
  let a := (normalizedAbscissa P).1
  let b := (normalizedAbscissa P).2
  let u := (normalizedAbscissa (P+P)).1
  let v := (normalizedAbscissa (P+P)).2
  let N := doublingNumerator a b
  let D := doublingDenominator a b
  let g := Int.gcd N D
  obtain ⟨hg,ho,he⟩ := doubling_gcd_and_parity a b (normalizedAbscissa_coprime P)
  obtain ⟨c,hN,hD,hc⟩ := normalizedAbscissa_double_factor hd P
  change c.natAbs = g at hc
  change N = c*u at hN
  change D = c*v at hD
  have hg0 : (g : ℤ) ≠ 0 := by
    change g = _ at hg
    split_ifs at hg <;> rw [hg] <;> decide
  change Odd (N / (g : ℤ)) at ho
  change Even (D / (g : ℤ)) at he
  change Odd u ∧ Even v
  rcases Int.natAbs_eq_iff.mp hc with hc' | hc'
  · rw [hN,hc',Int.mul_ediv_cancel_left _ hg0] at ho
    rw [hD,hc',Int.mul_ediv_cancel_left _ hg0] at he
    exact ⟨ho,he⟩
  · rw [hN,hc',neg_mul,← mul_neg,Int.mul_ediv_cancel_left _ hg0] at ho
    rw [hD,hc',neg_mul,← mul_neg,Int.mul_ediv_cancel_left _ hg0] at he
    exact ⟨by simpa using ho, by simpa using he⟩

/-- Multiplicative naïve height of the normalized homogeneous abscissa. -/
noncomputable def abscissaSize {d : ℚ} (P : (congruentCurve d).Point) : ℝ :=
  max |((normalizedAbscissa P).1 : ℝ)| |((normalizedAbscissa P).2 : ℝ)|

noncomputable def abscissaRatio {d : ℚ} (P : (congruentCurve d).Point) : ℝ :=
  min |((normalizedAbscissa P).1 : ℝ)| |((normalizedAbscissa P).2 : ℝ)| / abscissaSize P

noncomputable def duplicationCancellation {d : ℚ} (P : (congruentCurve d).Point) : ℕ :=
  let (a,b) := normalizedAbscissa P
  Int.gcd (doublingNumerator a b) (doublingDenominator a b)

theorem duplicationCancellation_eq {d : ℚ} (P : (congruentCurve d).Point) :
    duplicationCancellation P =
      if Odd (normalizedAbscissa P).1 ∧ Odd (normalizedAbscissa P).2 then 4 else 1 := by
  exact (doubling_gcd_and_parity _ _ (normalizedAbscissa_coprime P)).1

private theorem abscissaSize_pos {d : ℚ} (P : (congruentCurve d).Point) : 0 < abscissaSize P := by
  have h := normalizedAbscissa_coprime P
  by_contra! hz
  have h₁ : (normalizedAbscissa P).1 = 0 := by
    exact_mod_cast abs_nonpos_iff.mp ((le_max_left _ _).trans hz)
  have h₂ : (normalizedAbscissa P).2 = 0 := by
    exact_mod_cast abs_nonpos_iff.mp ((le_max_right _ _).trans hz)
  simp [h₁,h₂] at h

private theorem abscissaRatio_bounds {d : ℚ} (P : (congruentCurve d).Point) :
    0 ≤ abscissaRatio P ∧ abscissaRatio P ≤ 1 := by
  refine ⟨div_nonneg (le_min (abs_nonneg _) (abs_nonneg _)) (abscissaSize_pos P).le, ?_⟩
  apply (div_le_one (abscissaSize_pos P)).mpr
  exact (min_le_left ..).trans (le_max_left ..)

private theorem doublingNumerator_eq_size {d : ℚ} (P : (congruentCurve d).Point) :
    doublingNumerator ((normalizedAbscissa P).1 : ℝ) ((normalizedAbscissa P).2 : ℝ) =
      abscissaSize P^4 * (1 + abscissaRatio P^2)^2 := by
  let a : ℝ := (normalizedAbscissa P).1
  let b : ℝ := (normalizedAbscissa P).2
  have hm : max |a| |b| ≠ 0 := (abscissaSize_pos P).ne'
  have h : a^2+b^2 = (max |a| |b|)^2 + (min |a| |b|)^2 := by
    rcases le_total |a| |b| with h | h
    · rw [max_eq_right h,min_eq_left h,sq_abs,sq_abs,add_comm]
    · rw [max_eq_left h,min_eq_right h,sq_abs,sq_abs]
  change (a^2+b^2)^2 = (max |a| |b|)^4 * (1 + (min |a| |b| / max |a| |b|)^2)^2
  rw [h]
  field_simp

private theorem abscissaSize_double {d : ℚ} (hd : d ≠ 0) (P : (congruentCurve d).Point) :
    (duplicationCancellation P : ℝ) * abscissaSize (P+P) =
      doublingNumerator ((normalizedAbscissa P).1 : ℝ) ((normalizedAbscissa P).2 : ℝ) := by
  obtain ⟨c,hN,hD,hg⟩ := normalizedAbscissa_double_factor hd P
  rw [← doubling_sup_norm, show (duplicationCancellation P : ℝ) = |(c : ℝ)| by
    change c.natAbs = duplicationCancellation P at hg
    rw [← hg]
    rw [← Int.cast_abs, ← Int.natCast_natAbs, Int.cast_natCast]]
  unfold abscissaSize
  rw [mul_max_of_nonneg _ _ (abs_nonneg _), ← abs_mul, ← abs_mul]
  have hN' := congrArg (fun z : ℤ => (z : ℝ)) hN
  have hD' := congrArg (fun z : ℤ => (z : ℝ)) hD
  push_cast [doublingNumerator, doublingDenominator] at hN' hD' ⊢
  rw [← hN', ← hD']

private theorem doubleIter_succ {d : ℚ} (P : (congruentCurve d).Point) (i : ℕ) :
    (2^(i+1) : ℕ) • P = (2^i : ℕ) • P + (2^i : ℕ) • P := by
  rw [pow_succ', mul_nsmul, two_nsmul, nsmul_add]

/-- The actual curve orbit instantiates the multiplicative recurrence. -/
noncomputable def normalizedDoublingOrbit {d : ℚ} (hd : d ≠ 0)
    (P : (congruentCurve d).Point) : DuplicationOrbit where
  size i := abscissaSize ((2^i : ℕ) • P)
  ratio i := abscissaRatio ((2^i : ℕ) • P)
  cancellation i := duplicationCancellation ((2^i : ℕ) • P)
  size_pos _ := abscissaSize_pos _
  ratio_bounds _ := abscissaRatio_bounds _
  cancellation_pos i := by rw [duplicationCancellation_eq]; split_ifs <;> decide
  size_step i := by
    rw [doubleIter_succ, abscissaSize_double hd, doublingNumerator_eq_size]

/-- All iterates of a point with even normalized denominator have no common
factor in the duplication step. This applies to every rational double. -/
theorem normalizedDoublingOrbit_uncancelled {d : ℚ} (hd : d ≠ 0)
    (P : (congruentCurve d).Point) (hP : Even (normalizedAbscissa P).2) :
    ∀ i, (normalizedDoublingOrbit hd P).cancellation i = 1 := by
  intro i
  change duplicationCancellation ((2^i : ℕ) • P) = 1
  cases i with
  | zero =>
    rw [pow_zero, one_nsmul, duplicationCancellation_eq,
      if_neg (fun h => (Int.not_even_iff_odd.mpr h.2) hP)]
  | succ i =>
    rw [doubleIter_succ]
    have he := (normalizedAbscissa_double_parity hd ((2^i : ℕ) • P)).2
    rw [duplicationCancellation_eq, if_neg (fun h => (Int.not_even_iff_odd.mpr h.2) he)]

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.normalizedAbscissa_double_cross
#print axioms EffectiveHeights.Squares22.normalizedAbscissa_double_factor
#print axioms EffectiveHeights.Squares22.normalizedAbscissa_double_parity
#print axioms EffectiveHeights.Squares22.doubling_forms_sq
#print axioms EffectiveHeights.Squares22.doubling_common_prime_eq_two
#print axioms EffectiveHeights.Squares.doubling_gcd_and_parity
#print axioms EffectiveHeights.Squares.doubling_sup_norm
#print axioms EffectiveHeights.Squares22.duplicationCancellation_eq
#print axioms EffectiveHeights.Squares22.normalizedDoublingOrbit
#print axioms EffectiveHeights.Squares22.normalizedDoublingOrbit_uncancelled
