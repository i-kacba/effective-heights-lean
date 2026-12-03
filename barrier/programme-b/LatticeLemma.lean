import Mathlib.Analysis.InnerProductSpace.Orientation
import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.Tactic

/-! Small independent relations in a Euclidean lattice. Columns are ordered with
any nonsingular minor first. A basis of the integral lattice is supplied by its
real basis vectors. Hermite's inequality is the sole geometric input supplied by
the caller. The positive parameters `radius`, `shortest`, and `g` are lengths:
their squares are the maximum height, minimum positive height and Hermite
constant, respectively. -/

namespace EffectiveHeights.ProgrammeB

open scoped BigOperators
open Matrix Module

variable {r k : ℕ}

private def word (A : Matrix (Fin r) (Fin r) ℤ) (V : Fin k → Fin r → ℤ)
    (j : Fin k) : Fin r ⊕ Fin k → ℤ :=
  Sum.elim (fun i => -(A.cramer (V j) i)) (fun l => if l = j then A.det else 0)

private theorem cramerWords (A : Matrix (Fin r) (Fin r) ℤ) (V : Fin k → Fin r → ℤ)
    (hpiv : A.det ≠ 0) :
    LinearIndependent ℤ (word A V) ∧ ∀ j i,
      (∑ l : Fin r ⊕ Fin k, word A V j l *
        Sum.elim (fun c => A i c) (fun c => V c i) l) = 0 := by
  classical
  constructor
  · apply Fintype.linearIndependent_iff.mpr
    intro f hf j
    have hj := congrFun hf (.inr j)
    simp [word, Finset.sum_apply] at hj
    exact hj.resolve_right hpiv
  · intro j i
    have hh := congrFun (Matrix.mulVec_cramer A (V j)) i
    simp [word, Fintype.sum_sum_type, Matrix.mulVec, dotProduct, mul_comm,
      Finset.sum_neg_distrib, Pi.smul_apply] at hh ⊢
    linarith

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [Fact (finrank ℝ E = r)]

/-- The element with the given integral coordinates in the lattice basis. -/
noncomputable def latticePoint (b : Basis (Fin r) ℝ E) (z : Fin r → ℤ) : E :=
  b.equivFun.symm (fun i => (z i : ℝ))

private theorem minorBound (b : Basis (Fin r) ℝ E) (o : Orientation ℝ E (Fin r))
    (M : Matrix (Fin r) (Fin r) ℤ) (radius δ : ℝ) (hδ : 0 < δ)
    (hcovol : δ ≤ |o.volumeForm b|)
    (hcol : ∀ j, ‖latticePoint b (fun i => M i j)‖ ≤ radius) :
    |(M.det : ℝ)| ≤ radius ^ r / δ := by
  classical
  let v := fun j => latticePoint b (fun i => M i j)
  have heq : b.toMatrix v = M.map (Int.castRingHom ℝ) := by
    ext i j
    change b.equivFun (b.equivFun.symm _) i = _
    exact congrFun (b.equivFun.apply_symm_apply _) i
  have heval : o.volumeForm v = o.volumeForm b * (M.det : ℝ) := by
    calc
      o.volumeForm v = (o.volumeForm b • b.det) v :=
        congrArg (fun f : E [⋀^Fin r]→ₗ[ℝ] ℝ => f v) (o.volumeForm.eq_smul_basis_det b)
      _ = _ := by
        change o.volumeForm b * (b.toMatrix v).det = _
        rw [heq]
        exact congrArg (fun x : ℝ => o.volumeForm b * x) ((Int.castRingHom ℝ).map_det M).symm
  have hprod : ∏ j, ‖v j‖ ≤ radius ^ r := by
    simpa using Finset.prod_le_prod (s := Finset.univ)
      (fun j _ => norm_nonneg (v j)) (fun j _ => hcol j)
  have hh := (o.abs_volumeForm_apply_le v).trans hprod
  rw [heval, abs_mul] at hh
  exact (le_div_iff₀ hδ).2 ((mul_le_mul_of_nonneg_left hcovol (abs_nonneg _)).trans
    ((mul_comm _ _).le.trans hh))

/-- For r+k integer columns of rank r, the k bounded words are independent and
annihilate the columns in integral coordinates. Reordering the inputs can always
place a nonsingular minor first. The span need not be saturated in an ambient
lattice. -/
theorem smallRelations (b : Basis (Fin r) ℝ E) (o : Orientation ℝ E (Fin r))
    (A : Matrix (Fin r) (Fin r) ℤ) (V : Fin k → Fin r → ℤ) (hpiv : A.det ≠ 0)
    (radius shortest g : ℝ) (hshortest : 0 < shortest) (hg : 0 < g)
    (hmin : ∀ z ≠ 0, shortest ≤ ‖latticePoint b z‖)
    (hermite : ∀ u : ℝ, (∀ z ≠ 0, u ≤ ‖latticePoint b z‖) →
      (u / g) ^ r ≤ |o.volumeForm b|)
    (hA : ∀ j, ‖latticePoint b (fun i => A i j)‖ ≤ radius)
    (hV : ∀ j, ‖latticePoint b (V j)‖ ≤ radius) :
    ∃ w : Fin k → (Fin r ⊕ Fin k → ℤ), LinearIndependent ℤ w ∧
      (∀ j i, (∑ l : Fin r ⊕ Fin k, w j l *
        Sum.elim (fun c => A i c) (fun c => V c i) l) = 0) ∧
      ∀ j l, |(w j l : ℝ)| ≤ radius ^ r / (shortest / g) ^ r := by
  classical
  have hδ := pow_pos (div_pos hshortest hg) r
  have hcov := hermite shortest hmin
  have hdet := minorBound b o A radius _ hδ hcov hA
  obtain ⟨hli, hrel⟩ := cramerWords A V hpiv
  refine ⟨word A V, hli, hrel, ?_⟩
  intro j l
  cases l with
  | inl t =>
    simp only [word, Sum.elim_inl, Int.cast_neg, abs_neg, Matrix.cramer_apply]
    apply minorBound b o _ radius _ hδ hcov
    intro s
    by_cases h : s = t
    · subst s
      simpa [Matrix.updateCol] using hV j
    · simpa [Matrix.updateCol, h] using hA s
  | inr t =>
    by_cases h : t = j
    · simpa [word, h] using hdet
    · simpa [word, h] using (abs_nonneg (A.det : ℝ)).trans hdet

#print axioms smallRelations

/-- Recombine the four Tamagawa alternatives after reducing the coefficient 16d.
The slopes and offsets in the disjunction are rounded outwards. -/
theorem recombineLang (L mu : ℝ) (hpos : 0 < mu)
    (vy : L / 6 - 1.524 < mu ∨ L / 24 - 0.360 < mu ∨
      L / 18 - 0.511 < mu ∨ L / 36 - 0.265 < mu) :
    L / 36 - 0.265 < mu := by
  by_cases low : L ≤ 9.54
  · linarith
  · rcases vy with h | h | h | h <;> linarith

/-- Arithmetic transfer from the cell upper bound, the Lang and common-pole
floors, and the two explicit sector inequalities. -/
theorem favourableRatio (h mu L F S rho : ℝ)
    (floor : 0.074 ≤ mu) (lang : L / 36 - 0.265 ≤ mu)
    (pole : F - 0.354 ≤ mu)
    (height : h ≤ L / 6 + F + S + rho + 0.635)
    (finitePart : S ≤ max 1 (max (L / 6) F))
    (realPart : rho ≤ max 1 (max (L / 6) F)) :
    h / mu < 97 := by
  have cap : max 1 (max (L / 6) F) ≤ 6 * mu + 1.59 := by
    refine max_le ?_ (max_le ?_ ?_) <;> linarith
  apply (div_lt_iff₀ (by linarith : 0 < mu)).2
  linarith [finitePart.trans cap, realPart.trans cap]

#print axioms recombineLang
#print axioms favourableRatio


end EffectiveHeights.ProgrammeB

