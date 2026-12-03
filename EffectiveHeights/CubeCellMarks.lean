module

public import EffectiveHeights.CubicExclusions
public import EffectiveHeights.Mordell
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

@[expose] public section

namespace EffectiveHeights

open WeierstrassCurve.Affine

/-- A rational additive board with specified cube roots. -/
structure CubeGrid where
  row : Fin 3 → ℚ
  col : Fin 3 → ℚ
  root : (Fin 3 × Fin 3) → ℚ
  cube : ∀ i j, root (i, j) ^ 3 = row i - col j

namespace CubeGrid

private theorem exists_third : ∀ i j : Fin 3, i ≠ j → ∃ k, k ≠ i ∧ k ≠ j := by decide

private theorem other_product {R : Type*} [CommMonoid R] (f : Fin 3 → R)
    {i j k : Fin 3} (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    f (i + 1) * f (i + 2) = f j * f k := by
  have order : ∀ i j k : Fin 3, i ≠ j → i ≠ k → j ≠ k →
      (i + 1 = j ∧ i + 2 = k) ∨ (i + 1 = k ∧ i + 2 = j) := by decide
  rcases order i j k hij hik hjk with ⟨h₁,h₂⟩ | ⟨h₁,h₂⟩
  · rw [h₁,h₂]
  · rw [h₁,h₂,mul_comm]

def transpose (B : CubeGrid) : CubeGrid where
  row i := -B.col i
  col j := -B.row j
  root c := B.root c.swap
  cube i j := by simpa [sub_eq_add_neg, add_comm] using B.cube j i

@[simp] theorem transpose_cellY (B : CubeGrid) (i j : Fin 3) :
    cellY B.transpose.row B.transpose.col j i = cellY B.row B.col i j := by
  unfold cellY transpose
  dsimp only
  ring

private theorem ordinate_row_sum (B : CubeGrid) {i j k n : Fin 3}
    (hjk : j ≠ k) (hjn : j ≠ n) (hkn : k ≠ n) :
    cellY B.row B.col i j + cellY B.row B.col i k =
      8 * ((B.row (i + 1) - B.row i) * (B.row (i + 2) - B.row i) -
        (B.row i - B.col j) * (B.row i - B.col k)) := by
  unfold cellY
  rw [other_product (fun x => B.col j - B.col x) hjk hjn hkn,
    other_product (fun x => B.col k - B.col x) hjk.symm hkn hjn]
  ring

private theorem ordinate_row_sub (B : CubeGrid) {i j k n : Fin 3}
    (hjk : j ≠ k) (hjn : j ≠ n) (hkn : k ≠ n) :
    cellY B.row B.col i j - cellY B.row B.col i k =
      8 * (B.row i - B.col n) * (B.col j - B.col k) := by
  unfold cellY
  rw [other_product (fun x => B.col j - B.col x) hjk hjn hkn,
    other_product (fun x => B.col k - B.col x) hjk.symm hkn hjn]
  ring

private theorem ordinate_row_sum_ne_zero (B : CubeGrid) (hn : ∀ p, B.root p ≠ 0)
    (i : Fin 3) {j k : Fin 3} (hjk : j ≠ k) :
    cellY B.row B.col i j + cellY B.row B.col i k ≠ 0 := by
  intro h
  obtain ⟨n, hnj, hnk⟩ := exists_third j k hjk
  rw [B.ordinate_row_sum hjk hnj.symm hnk.symm] at h
  have hprod : (B.row (i + 1) - B.row i) * (B.row (i + 2) - B.row i) =
      (B.row i - B.col j) * (B.row i - B.col k) := by linarith
  have hr : B.row (i + 1) - B.row i ≠ 0 := by
    intro hz
    rw [hz, zero_mul, ← B.cube i j, ← B.cube i k] at hprod
    exact (mul_ne_zero (pow_ne_zero _ (hn _)) (pow_ne_zero _ (hn _))) hprod.symm
  have hgap : B.root (i + 1, j) ^ 3 - B.root (i, j) ^ 3 = B.row (i + 1) - B.row i := by
    rw [B.cube, B.cube]
    ring
  apply nonzero_cube_gap_not_cube _ _ (hn (i, j)) (hn (i + 1, j)) (hgap.symm ▸ hr)
  refine ⟨B.root (i, k) * B.root (i + 1, j) / B.root (i + 2, k), ?_⟩
  rw [hgap, div_pow, mul_pow, div_eq_iff (pow_ne_zero _ (hn _)), B.cube, B.cube, B.cube]
  linear_combination -hprod

private theorem off_axis_ordinate_sum (B : CubeGrid) {i k j l : Fin 3}
    (hik : i ≠ k) (hjl : j ≠ l) :
    cellY B.row B.col i j + cellY B.row B.col k l =
      -8 * (B.row i - B.col l) * (B.row k - B.col j) := by
  obtain ⟨m, hmi, hmk⟩ := exists_third i k hik
  obtain ⟨n, hnj, hnl⟩ := exists_third j l hjl
  unfold cellY
  rw [other_product (fun x => B.row x - B.row i) hik hmi.symm hmk.symm,
    other_product (fun x => B.row x - B.row k) hik.symm hmk.symm hmi.symm,
    other_product (fun x => B.col j - B.col x) hjl hnj.symm hnl.symm,
    other_product (fun x => B.col l - B.col x) hjl.symm hnl.symm hnj.symm]
  ring

private theorem ordinate_ne_zero (B : CubeGrid) (hn : ∀ p, B.root p ≠ 0) (i j : Fin 3) :
    cellY B.row B.col i j ≠ 0 := by
  intro h
  let σ : Equiv.Perm (Fin 3) := Equiv.swap i j
  have hσ : σ i = j := by simp [σ]
  rw [← hσ, ← line_mark_y B.row B.col B.root B.cube σ i] at h
  have hc (a : Fin 3) : lineCoeff B.root σ a ≠ 0 := mul_ne_zero (hn _) (hn _)
  have hs : lineCoeff B.root σ i ^ 3 - lineCoeff B.root σ (i + 1) ^ 3 =
      lineCoeff B.root σ (i + 2) ^ 3 := by unfold markY at h; linarith
  exact nonzero_cube_gap_not_cube _ _ (hc _) (hc _) (hs.symm ▸ pow_ne_zero _ (hc _)) ⟨_,hs.symm⟩

/-- All two cell ordinates, even at the same cell, have nonzero sum.
The Fermat obstruction only uses nonvanishing of the roots. -/
theorem ordinate_sum_ne_zero (B : CubeGrid) (hn : ∀ p, B.root p ≠ 0) (a b : Fin 3 × Fin 3) :
    cellY B.row B.col a.1 a.2 + cellY B.row B.col b.1 b.2 ≠ 0 := by
  rcases a with ⟨i,j⟩
  rcases b with ⟨k,l⟩
  by_cases hik : i = k
  · subst k
    by_cases hjl : j = l
    · subst l
      rw [← two_mul]
      exact mul_ne_zero (by norm_num) (B.ordinate_ne_zero hn i j)
    · exact B.ordinate_row_sum_ne_zero hn i hjl
  · by_cases hjl : j = l
    · subst l
      simpa only [transpose_cellY] using
        B.transpose.ordinate_row_sum_ne_zero (fun c => hn c.swap) j hik
    · rw [B.off_axis_ordinate_sum hik hjl, ← B.cube, ← B.cube]
      exact mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero _ (hn _))) (pow_ne_zero _ (hn _))

/-- The common Mordell parameter after scaling abscissae by `s²` and ordinates by `s³`. -/
def twist (B : CubeGrid) (s : ℚ) : ℚ := gridDiscriminant B.row B.col / s ^ 6

/-- A cell mark on the commonly scaled model, with the raw model at `s = 1`. -/
def mark (B : CubeGrid) (hn : ∀ p, B.root p ≠ 0) (s : ℚ) (hs : s ≠ 0) (a : Fin 3 × Fin 3) :
    (mordellModel (16 * B.twist s)).Point := by
  refine Point.some (cellX B.root a.1 a.2 / s ^ 2) (cellY B.row B.col a.1 a.2 / s ^ 3)
    (mordell_nonsingular ?_ ?_)
  · exact mul_ne_zero (by norm_num) (div_ne_zero
      (rational_cube_grid_discriminant_ne_zero B.root hn B.row B.col B.cube) (pow_ne_zero _ hs))
  · unfold twist
    have h := cell_on_mordell B.row B.col B.root B.cube a.1 a.2
    field_simp [hs]
    linear_combination h

theorem mark_ne_neg (B : CubeGrid) (hn : ∀ p, B.root p ≠ 0) (s : ℚ) (hs : s ≠ 0)
    (a b : Fin 3 × Fin 3) : B.mark hn s hs a ≠ -B.mark hn s hs b := by
  intro h
  rw [mark, mark, Point.neg_some, Point.some.injEq] at h
  refine B.ordinate_sum_ne_zero hn a b ?_
  have hy := h.2
  simp only [negY, mordellModel, zero_mul, sub_zero, ← neg_div] at hy
  rw [(div_left_inj' (pow_ne_zero _ hs)).mp hy, neg_add_cancel]

/-- Two marks coincide precisely when their raw abscissae coincide. -/
theorem mark_eq_iff_cellX_eq (B : CubeGrid) (hn : ∀ p, B.root p ≠ 0) (s : ℚ) (hs : s ≠ 0)
    (a b : Fin 3 × Fin 3) :
    B.mark hn s hs a = B.mark hn s hs b ↔ cellX B.root a.1 a.2 = cellX B.root b.1 b.2 := by
  constructor
  · intro h
    rw [mark, mark, Point.some.injEq] at h
    exact (div_left_inj' (pow_ne_zero _ hs)).mp h.1
  · intro hx
    have h : B.mark hn s hs a = B.mark hn s hs b ∨
        B.mark hn s hs a = -B.mark hn s hs b := by
      rw [mark, mark]
      exact Point.X_eq_iff.mp (by rw [hx])
    exact h.resolve_right (B.mark_ne_neg hn s hs a b)

private theorem row_ordinates_ne (B : CubeGrid) (hn : ∀ p, B.root p ≠ 0)
    (i : Fin 3) {j k : Fin 3} (hjk : B.col j ≠ B.col k) :
    cellY B.row B.col i j ≠ cellY B.row B.col i k := by
  obtain ⟨n, hnj, hnk⟩ := exists_third j k (ne_of_apply_ne B.col hjk)
  intro h
  have he := B.ordinate_row_sub (i := i) (ne_of_apply_ne B.col hjk) hnj.symm hnk.symm
  rw [h, sub_self, ← B.cube] at he
  exact mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero _ (hn _))) (sub_ne_zero.mpr hjk) he.symm

/-- On a board with distinct labels on each axis, equal marks at different cells
are off both axes. -/
theorem equal_marks_off_axes (B : CubeGrid) (hn : ∀ p, B.root p ≠ 0) (s : ℚ) (hs : s ≠ 0)
    (hr : Function.Injective B.row) (hc : Function.Injective B.col)
    {a b : Fin 3 × Fin 3} (hne : a ≠ b) (h : B.mark hn s hs a = B.mark hn s hs b) :
    a.1 ≠ b.1 ∧ a.2 ≠ b.2 := by
  rcases a with ⟨i,j⟩
  rcases b with ⟨k,l⟩
  rw [mark, mark, Point.some.injEq] at h
  have he := (div_left_inj' (pow_ne_zero _ hs)).mp h.2
  constructor
  · rintro rfl
    exact B.row_ordinates_ne hn i (fun h => hne (Prod.ext rfl (hc h))) he
  · rintro rfl
    apply B.transpose.row_ordinates_ne (fun c => hn c.swap) j
      (fun h => hne (Prod.ext (hr (neg_injective h)) rfl))
    simpa only [transpose_cellY] using he

/-- Equality of off-axis marks is equivalent to proportional Fermat readings
in the remaining row and column. The same factor cubes to the ratio of
the corresponding row and column gaps. -/
theorem equal_marks_iff_matched_readings (B : CubeGrid) (hn : ∀ p, B.root p ≠ 0)
    (s : ℚ) (hs : s ≠ 0) {i k m j l n : Fin 3}
    (hik : i ≠ k) (him : i ≠ m) (hkm : k ≠ m) (hjl : j ≠ l) (hjn : j ≠ n) (hln : l ≠ n) :
    B.mark hn s hs (i,j) = B.mark hn s hs (k,l) ↔
      ∃ ρ : ℚ, ρ ≠ 0 ∧ B.root (i,n) = ρ * B.root (m,l) ∧ B.root (k,n) = ρ * B.root (m,j) ∧
        B.row k - B.row i = ρ ^ 3 * (B.col l - B.col j) := by
  rw [B.mark_eq_iff_cellX_eq]
  let factor := 4 * B.root (k,j) * B.root (i,l)
  have hf : factor ≠ 0 := mul_ne_zero (mul_ne_zero (by norm_num) (hn _)) (hn _)
  have hx₁ : cellX B.root i j = factor * (B.root (m,j) * B.root (i,n)) := by
    unfold cellX factor
    rw [other_product (fun u => B.root (u,j)) hik him hkm,
      other_product (fun u => B.root (i,u)) hjl hjn hln]
    ring
  have hx₂ : cellX B.root k l = factor * (B.root (m,l) * B.root (k,n)) := by
    unfold cellX factor
    rw [other_product (fun u => B.root (u,l)) hik.symm hkm him,
      other_product (fun u => B.root (k,u)) hjl.symm hln hjn]
    ring
  rw [hx₁, hx₂]
  constructor
  · intro h
    have hp := mul_left_cancel₀ hf h
    let ρ := B.root (i,n) / B.root (m,l)
    have h₁ : B.root (i,n) = ρ * B.root (m,l) := (div_mul_cancel₀ _ (hn _)).symm
    have h₂ : B.root (k,n) = ρ * B.root (m,j) := by
      apply mul_left_cancel₀ (hn (m,l))
      linear_combination -hp + B.root (m,j) * h₁
    refine ⟨ρ, div_ne_zero (hn _) (hn _), h₁, h₂, ?_⟩
    calc
      _ = B.root (k,n) ^ 3 - B.root (i,n) ^ 3 := by rw [B.cube, B.cube]; ring
      _ = _ := by rw [h₁,h₂,mul_pow,mul_pow,B.cube,B.cube]; ring
  · rintro ⟨ρ, _, h₁, h₂, _⟩
    rw [h₁,h₂]
    ring

/-- Distinct labels and disjoint row and column gap classes give pairwise distinct
cell abscissae. The gap hypothesis compares every nonzero row gap to every
nonzero column gap up to a nonzero rational cube multiplier. -/
theorem cellX_injective_of_disjoint_gap_classes (B : CubeGrid) (hn : ∀ p, B.root p ≠ 0)
    (hr : Function.Injective B.row) (hc : Function.Injective B.col)
    (hgap : ∀ i k j l : Fin 3, i ≠ k → j ≠ l →
      ¬ ∃ ρ : ℚ, ρ ≠ 0 ∧ B.row k - B.row i = ρ ^ 3 * (B.col l - B.col j)) :
    Function.Injective (fun c : Fin 3 × Fin 3 => cellX B.root c.1 c.2) := by
  intro a b hx
  by_contra hne
  have h := (B.mark_eq_iff_cellX_eq hn 1 one_ne_zero a b).mpr hx
  obtain ⟨hi,hj⟩ := B.equal_marks_off_axes hn 1 one_ne_zero hr hc hne h
  obtain ⟨m, hma, hmb⟩ := exists_third _ _ hi
  obtain ⟨n, hna, hnb⟩ := exists_third _ _ hj
  obtain ⟨ρ, hρ, _, _, hscale⟩ := (B.equal_marks_iff_matched_readings hn 1 one_ne_zero
    hi hma.symm hmb.symm hj hna.symm hnb.symm).mp h
  exact hgap _ _ _ _ hi hj ⟨ρ,hρ,hscale⟩

end CubeGrid

end EffectiveHeights
