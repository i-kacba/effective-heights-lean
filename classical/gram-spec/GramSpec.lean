import Mathlib

/-!
The common numerical interface for the nine marks of an additive cube grid.
See SPEC.md for the rational interpretation and status of the inputs.
-/

open scoped BigOperators NNReal

namespace EffectiveHeights.GramSpec

abbrev Cell := Fin 3 × Fin 3
abbrev Transversal := Equiv.Perm (Fin 3)

def mark (σ : Transversal) (i : Fin 3) : Cell := (i, σ i)

def sameAxis (i j : Cell) : Prop := i.1 = j.1 ∨ i.2 = j.2

inductive Phase
  | one
  | omega
  deriving DecidableEq

def Phase.transversalWeight : Phase → ℝ
  | .one => 2
  | .omega => -1

/-- Finite data for a rational grid. Retain all places where the depth data contribute.
Local depths and bonuses include the logarithmic weights. -/
structure GramData (n : ℕ) where
  discriminant : ℝ
  discriminant_ne_zero : discriminant ≠ 0
  depth : Fin n → Cell → ℝ≥0
  formalPlace : Fin n → Bool
  transversalPhase : Fin n → Transversal → Fin 3 → Phase
  axisPhase : Fin n → Sym2 Cell → Phase
  axisBonus : Fin n → Sym2 Cell → ℝ≥0
  axisAtTwo : Sym2 Cell → ℝ
  axisAtThree : Sym2 Cell → ℝ
  axisAtInfinity : Sym2 Cell → ℝ
  lineSize : Transversal → ℝ
  lineB : Transversal → Fin 3 → ℝ
  height : Cell → ℝ
  pairing : Sym2 Cell → ℝ
  nonidentity : (Cell → ℤ) → Prop
  nontorsion : (Cell → ℤ) → Prop

namespace GramData

variable {n : ℕ} (d : GramData n)

noncomputable def minimum (v : Fin n) : ℝ :=
  (Finset.univ : Finset Cell).inf' Finset.univ_nonempty fun i => (d.depth v i : ℝ)

noncomputable def commonDepth : ℝ := ∑ v, d.minimum v

noncomputable def excess (i : Cell) : ℝ := ∑ v, ((d.depth v i : ℝ) - d.minimum v)

noncomputable def formalDepth : ℝ :=
  ∑ v, if d.formalPlace v then d.minimum v else 0

noncomputable def transversalMinimum (v : Fin n) (σ : Transversal) : ℝ :=
  min (d.depth v (mark σ 0) : ℝ)
    (min (d.depth v (mark σ 1) : ℝ) (d.depth v (mark σ 2) : ℝ))

noncomputable def transversalLocalExcess (v : Fin n) (σ : Transversal) (k : Fin 3) : ℝ :=
  (d.depth v (mark σ k) : ℝ) - d.transversalMinimum v σ

noncomputable def transversalExcess (σ : Transversal) (k : Fin 3) : ℝ :=
  ∑ v, d.transversalLocalExcess v σ k

noncomputable def transversalCommon (σ : Transversal) : ℝ :=
  ∑ v, d.transversalMinimum v σ

noncomputable def transversalMain (σ : Transversal) (k : Fin 3) : ℝ :=
  ∑ v, (d.transversalPhase v σ k).transversalWeight * d.transversalLocalExcess v σ k

/-- The pairing opposite the kth cell of a transversal. -/
def transversalPairing (σ : Transversal) (k : Fin 3) : ℝ :=
  d.pairing (Sym2.mk (mark σ (k + 1)) (mark σ (k + 2)))

noncomputable def axisMass (phase : Phase) (e : Sym2 Cell) : ℝ :=
  ∑ v, if d.axisPhase v e = phase then (d.axisBonus v e : ℝ) else 0

noncomputable def axisMain (e : Sym2 Cell) : ℝ :=
  -2 / 3 * d.axisMass .one e + 1 / 3 * d.axisMass .omega e +
    d.axisAtTwo e + d.axisAtThree e + d.axisAtInfinity e

noncomputable def lineBRatio (σ : Transversal) : ℝ :=
  let a := d.lineB σ 0
  let b := d.lineB σ 1
  let c := d.lineB σ 2
  let largest := max a (max b c)
  let smallest := min a (min b c)
  largest * (a + b + c - largest - smallest) / smallest

/-- True Gram matrix, with the height normalization on the diagonal. -/
noncomputable def gram : Matrix Cell Cell ℝ :=
  fun i j => if i = j then d.height i else d.pairing (Sym2.mk i j)

/-- Each off-axis pair is opposite one and only one cell of one transversal. -/
noncomputable def leading : Matrix Cell Cell ℝ := by
  classical
  exact fun i j =>
    if i = j then d.commonDepth + d.excess i
    else if sameAxis i j then d.axisMain (Sym2.mk i j) / 2
    else (∑ σ : Transversal, ∑ k : Fin 3,
      if Sym2.mk (mark σ (k + 1)) (mark σ (k + 2)) = Sym2.mk i j
      then d.transversalMain σ k else 0) / 2

def quadratic (M : Matrix Cell Cell ℝ) (x : Cell → ℝ) : ℝ :=
  ∑ i, ∑ j, x i * M i j * x j

noncomputable def combinationHeight (a : Cell → ℤ) : ℝ :=
  quadratic d.gram fun i => (a i : ℝ)

end GramData

/-- Each field is a numerical statement in the safe list of SPEC.md.
The rational geometric interpretation of the fields of GramData is external. -/
structure GramHypotheses {n : ℕ} (d : GramData n) : Prop where
  /-- Prior Gram referee, Safe inequalities, and this attack's same-axis review §3. -/
  diagonal : ∀ i,
    (if 0 < d.discriminant then -0.5216 else -0.50571) ≤
      d.height i - (d.commonDepth + d.excess i) ∧
    d.height i - (d.commonDepth + d.excess i) ≤ 0.36621
  /-- Prior Gram referee, Safe inequalities, for twice the pairing opposite k. -/
  transversalError : ∀ σ k,
    -4.504 ≤ 2 * d.transversalPairing σ k - d.transversalMain σ k ∧
    2 * d.transversalPairing σ k - d.transversalMain σ k ≤ 2.825
  /-- Same-axis referee in this attack, Safe statements, for twice the pairing. -/
  axisError : ∀ i j, i ≠ j → sameAxis i j →
    -0.695 < 2 * d.pairing (Sym2.mk i j) - d.axisMain (Sym2.mk i j) ∧
    2 * d.pairing (Sym2.mk i j) - d.axisMain (Sym2.mk i j) < 0.592
  /-- Corrected line comparison, general/gram-formula and the proof in SPEC.md. -/
  lineBRatioBounds : ∀ σ,
    d.lineSize σ ^ 6 / 2 ≤ d.lineBRatio σ ∧ d.lineBRatio σ ≤ 5 * d.lineSize σ ^ 6
  /-- Prior Gram referee's interval, with the corrected real contribution in SPEC.md. -/
  naiveHeightBounds : ∀ σ,
    Real.log (d.lineSize σ) - Real.log 8 / 6 ≤
      d.transversalCommon σ + ∑ k, d.transversalExcess σ k ∧
    d.transversalCommon σ + ∑ k, d.transversalExcess σ k ≤
      Real.log (d.lineSize σ) + Real.log 5 / 6
  /-- Prior Gram referee §4, using the common formal subgroup at p ≥ 5. -/
  formalFloor : ∀ a, d.nonidentity a →
    d.formalDepth - (if 0 < d.discriminant then 0.354 else Real.log 2 / 3) ≤
      d.combinationHeight a
  /-- Prior Packet report §3 and its referee, as recorded in prior-cubes-vectors. -/
  uniformFloor : ∀ a, d.nontorsion a → (0.074 : ℝ) < d.combinationHeight a
  /-- Same-axis referee §3. This Rayleigh inequality is the least-eigenvalue bound. -/
  leadingSpectralFloor : ∀ x : Cell → ℝ,
    (-10.932 : ℝ) * (∑ i, (x i)^2) ≤ GramData.quadratic d.leading x

namespace GramData

variable {n : ℕ} {d : GramData n}

lemma minimum_le (v : Fin n) (i : Cell) : d.minimum v ≤ d.depth v i := by
  unfold minimum
  exact Finset.inf'_le _ (Finset.mem_univ i)

lemma excess_nonneg (i : Cell) : 0 ≤ d.excess i := by
  exact Finset.sum_nonneg fun v _ => sub_nonneg.mpr (minimum_le v i)

lemma transversalLocalExcess_nonneg (v : Fin n) (σ : Transversal) (k : Fin 3) :
    0 ≤ d.transversalLocalExcess v σ k := by
  fin_cases k <;> unfold transversalLocalExcess transversalMinimum <;>
    exact sub_nonneg.mpr (by simp)

lemma transversalExcess_le (σ : Transversal) (k : Fin 3) :
    d.transversalExcess σ k ≤ d.excess (mark σ k) := by
  apply Finset.sum_le_sum
  intro v _
  exact sub_le_sub_left (le_min (minimum_le _ _) (le_min (minimum_le _ _) (minimum_le _ _))) _

lemma transversalMain_bounds (σ : Transversal) (k : Fin 3) :
    -d.transversalExcess σ k ≤ d.transversalMain σ k ∧
    d.transversalMain σ k ≤ 2 * d.transversalExcess σ k := by
  have pointwise (v : Fin n) :
      -d.transversalLocalExcess v σ k ≤
        (d.transversalPhase v σ k).transversalWeight * d.transversalLocalExcess v σ k ∧
      (d.transversalPhase v σ k).transversalWeight * d.transversalLocalExcess v σ k ≤
        2 * d.transversalLocalExcess v σ k := by
    have hex := transversalLocalExcess_nonneg (d := d) v σ k
    cases d.transversalPhase v σ k <;> simp only [Phase.transversalWeight] <;> constructor <;> linarith
  unfold transversalMain transversalExcess
  rw [← Finset.sum_neg_distrib, Finset.mul_sum]
  exact ⟨Finset.sum_le_sum fun v _ => (pointwise v).1, Finset.sum_le_sum fun v _ => (pointwise v).2⟩

end GramData

namespace GramHypotheses

variable {n : ℕ} {d : GramData n} (h : GramHypotheses d)
include h

/-- Zero excess on the opposite cell gives the full two-sided interval. -/
theorem transversal_no_excess (σ : Transversal) (k : Fin 3)
    (hx : d.transversalExcess σ k = 0) :
    -2.252 ≤ d.transversalPairing σ k ∧ d.transversalPairing σ k ≤ 1.4125 := by
  have ⟨hl, hu⟩ := d.transversalMain_bounds σ k
  rw [hx] at hl hu
  have ⟨he₁, he₂⟩ := h.transversalError σ k
  constructor <;> linarith

/-- A bound in terms of the excess over the whole-grid minimum. -/
theorem transversal_pairing_abs (σ : Transversal) (k : Fin 3) :
    |d.transversalPairing σ k| ≤ d.excess (mark σ k) + 2.252 := by
  have ⟨hl, hu⟩ := d.transversalMain_bounds σ k
  have ⟨he₁, he₂⟩ := h.transversalError σ k
  have hx := d.transversalExcess_le σ k
  have hp := d.excess_nonneg (mark σ k)
  exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem height_lower (i : Cell) : d.commonDepth - 0.5216 ≤ d.height i := by
  have hx := d.excess_nonneg i
  have hd := (h.diagonal i).1
  split at hd <;> linarith

/-- Every mark on a primitive transversal has the corresponding naive-size upper bound. -/
theorem height_le_line_size (σ : Transversal) (k : Fin 3) :
    d.height (mark σ k) ≤ Real.log (d.lineSize σ) + Real.log 5 / 6 + 0.36621 := by
  have hmin : d.commonDepth + d.excess (mark σ k) =
      d.transversalCommon σ + d.transversalExcess σ k := by
    unfold GramData.commonDepth GramData.excess GramData.transversalCommon
      GramData.transversalExcess GramData.transversalLocalExcess
    simp only [← Finset.sum_add_distrib, add_sub_cancel]
  have hx (j : Fin 3) : 0 ≤ d.transversalExcess σ j :=
    Finset.sum_nonneg fun v _ => d.transversalLocalExcess_nonneg v σ j
  have hk : d.transversalExcess σ k ≤ ∑ j, d.transversalExcess σ j :=
    Finset.single_le_sum (fun j _ => hx j) (Finset.mem_univ k)
  linarith [(h.diagonal (mark σ k)).2, (h.naiveHeightBounds σ).2]

omit h in
private lemma cross_lower {p a b t : ℝ} (ht : 0 ≤ t) (hp : |p| ≤ t) :
    -(t * (a^2 + b^2)) ≤ 2 * p * a * b := by
  have hab : 2 * |a * b| ≤ a^2 + b^2 := by
    rw [abs_mul]
    nlinarith [sq_nonneg (|a| - |b|), sq_abs a, sq_abs b]
  have h₁ := mul_le_mul_of_nonneg_right hp (abs_nonneg (a*b))
  have h₂ := mul_le_mul_of_nonneg_left hab ht
  have h₃ : -(|p| * |a*b|) ≤ p * a * b := by
    simpa only [abs_mul, mul_assoc] using neg_abs_le (p * (a*b))
  nlinarith only [h₁, h₂, h₃]

/-- Positivity of every transversal Gram form on nonzero real triples.
In the canonical-height interpretation this gives independence modulo torsion. -/
theorem transversal_diagonal_dominance (σ : Transversal)
    (hK : 6 ≤ d.commonDepth) (hX : ∀ i, d.excess i ≤ d.commonDepth / 20)
    (x₀ x₁ x₂ : ℝ) (hne : x₀ ≠ 0 ∨ x₁ ≠ 0 ∨ x₂ ≠ 0) :
    0 < d.height (mark σ 0) * x₀^2 + d.height (mark σ 1) * x₁^2 +
      d.height (mark σ 2) * x₂^2 +
      2 * d.transversalPairing σ 0 * x₁ * x₂ +
      2 * d.transversalPairing σ 1 * x₂ * x₀ +
      2 * d.transversalPairing σ 2 * x₀ * x₁ := by
  let t : ℝ := d.commonDepth / 20 + 2.252
  have ht : 0 ≤ t := by dsimp [t]; linarith
  have hb (k : Fin 3) : |d.transversalPairing σ k| ≤ t :=
    by dsimp [t]; linarith [h.transversal_pairing_abs σ k, hX (mark σ k)]
  have hc₀ := cross_lower (a := x₁) (b := x₂) ht (hb 0)
  have hc₁ := cross_lower (a := x₂) (b := x₀) ht (hb 1)
  have hc₂ := cross_lower (a := x₀) (b := x₁) ht (hb 2)
  have hd₀ := mul_le_mul_of_nonneg_right (h.height_lower (mark σ 0)) (sq_nonneg x₀)
  have hd₁ := mul_le_mul_of_nonneg_right (h.height_lower (mark σ 1)) (sq_nonneg x₁)
  have hd₂ := mul_le_mul_of_nonneg_right (h.height_lower (mark σ 2)) (sq_nonneg x₂)
  have hs : 0 < x₀^2 + x₁^2 + x₂^2 := by
    rcases hne with hx | hx | hx <;>
      linarith [sq_pos_of_ne_zero hx, sq_nonneg x₀, sq_nonneg x₁, sq_nonneg x₂]
  have hm : 0 < d.commonDepth - 0.5216 - 2*t := by dsimp [t]; linarith
  nlinarith only [hc₀, hc₁, hc₂, hd₀, hd₁, hd₂, mul_pos hm hs]

end GramHypotheses

#print axioms GramHypotheses.transversal_no_excess
#print axioms GramHypotheses.transversal_pairing_abs
#print axioms GramHypotheses.height_le_line_size
#print axioms GramHypotheses.transversal_diagonal_dominance

end EffectiveHeights.GramSpec
