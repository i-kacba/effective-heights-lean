import Mathlib.MeasureTheory.Covering.BesicovitchVectorSpace
import Mathlib.Combinatorics.Pigeonhole

/-! The volume argument of Mathlib's `Besicovitch.card_le_of_separated` with
variable radii, followed by the finite-fibre count used for twist classes. -/

open Metric MeasureTheory Module Set

namespace TwistPacking

/-- A ball of radius R contains at most (1 + 2R/s)^rank points with separation s.
This applies to a finite part of a lattice whose nonzero vectors have norm ≥ s. -/
theorem separatedBall {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    [FiniteDimensional ℝ V] (points : Finset V) {R s : ℝ} (hR : 0 ≤ R) (hs : 0 < s)
    (bound : ∀ x ∈ points, ‖x‖ ≤ R)
    (sep : ∀ x ∈ points, ∀ y ∈ points, x ≠ y → s ≤ dist x y) :
    (points.card : ℝ) ≤ (1 + 2 * R / s) ^ finrank ℝ V := by
  borelize V
  let μ : Measure V := Measure.addHaar
  let a := s / 2
  have ha : 0 < a := half_pos hs
  have hRa : 0 < R + a := by linarith
  have hd : (points : Set V).PairwiseDisjoint (fun x => ball x a) := by
    intro x hx y hy hxy
    apply ball_disjoint_ball
    simpa [a] using sep x hx y hy hxy
  have inside : (⋃ x ∈ points, ball x a) ⊆ ball (0 : V) (R + a) := by
    refine iUnion₂_subset fun x hx => ball_subset_ball' ?_
    rw [dist_zero_right]
    linarith [bound x hx]
  have volumeBound := measure_mono (μ := μ) inside
  rw [measure_biUnion_finset hd (fun _ _ => measurableSet_ball)] at volumeBound
  simp only [μ.addHaar_ball_of_pos _ ha, μ.addHaar_ball_of_pos _ hRa,
    Finset.sum_const, nsmul_eq_mul, ← mul_assoc] at volumeBound
  have cancel := (ENNReal.mul_le_mul_iff_left
    (measure_ball_pos μ (0 : V) zero_lt_one).ne' (measure_ball_lt_top (μ := μ)).ne).1 volumeBound
  have realBound := ENNReal.toReal_le_of_le_ofReal (pow_nonneg hRa.le _) cancel
  have hprod : (points.card : ℝ) * a ^ finrank ℝ V ≤ (R + a) ^ finrank ℝ V := by
    simpa [ENNReal.toReal_mul, ENNReal.toReal_ofReal (pow_nonneg ha.le _)] using realBound
  have ratio : (R + a) / a = 1 + 2 * R / s := by
    dsimp [a]
    field_simp
    ring
  rw [← ratio, div_pow]
  exact (le_div_iff₀ (pow_pos ha _)).2 hprod

/-- For one class, J choices per tuple and N choices in each of n positions. -/
theorem countTuples {B P : Type*} [DecidableEq P] [Fintype P]
    (points : Finset B) {n J : ℕ} (coordinates : B → Fin n → P)
    (fibres : ∀ t, (points.filter (fun b => coordinates b = t)).card ≤ J) :
    points.card ≤ Fintype.card P ^ n * J := by
  classical
  by_contra! h
  have h' : (Finset.univ : Finset (Fin n → P)).card * J < points.card := by simpa using h
  obtain ⟨t, _, ht⟩ := Finset.exists_lt_card_fiber_of_mul_lt_card_of_maps_to
    (f := coordinates) (fun _ _ => Finset.mem_univ _) h'
  exact (fibres t).not_gt ht

end TwistPacking

#print axioms TwistPacking.separatedBall
#print axioms TwistPacking.countTuples
