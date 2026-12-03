module

public import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Field.ZMod
public import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Lean.Elab.Tactic.Omega
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.LinearAlgebra.Dimension.Finrank

public section

namespace EffectiveHeights.GramTwoPlace

abbrev IVec (n : ℕ) := Fin n → ℤ
def toRat {n : ℕ} (x : IVec n) : Fin n → ℚ := fun i => x i
def length {n : ℕ} (x : IVec n) : ℕ := ∑ i, (x i).natAbs

/-- Rational-lattice evaluation and its two finite quotient maps. Good
    reduction and the disappearance of rational torsion give pFactors and
    qFactors. The remaining height inputs are stated on the generated lattice. -/
structure Data (ell : ℕ) where
  evalZ : IVec 9 → IVec 2
  evalQ : (Fin 9 → ℚ) →ₗ[ℚ] (Fin 2 → ℚ)
  agreement : ∀ w, evalQ (toRat w) = toRat (evalZ w)
  rankTwo : Module.finrank ℚ (LinearMap.range evalQ) = 2
  atP : IVec 9 → ZMod ell
  atQ : IVec 9 → ZMod ell
  a : ZMod ell
  b : ZMod ell
  c : ZMod ell
  d : ZMod ell
  pFactors : ∀ w, atP w = a * (evalZ w 0 : ZMod ell) + b * (evalZ w 1 : ZMod ell)
  qFactors : ∀ w, atQ w = c * (evalZ w 0 : ZMod ell) + d * (evalZ w 1 : ZMod ell)
  independentRows : a*d-b*c ≠ 0
  height : IVec 2 → ℝ
  heightMultiple : ∀ x, height (fun j => (ell : ℤ)*x j) = (ell:ℝ)^2 * height x
  h : ℝ
  mu : ℝ
  hNonneg : 0 ≤ h
  muPos : 0 < mu
  minimum : ∀ x, x ≠ 0 → mu ≤ height x
  triangleBound : ∀ w, height (evalZ w) ≤ (length w : ℝ)^2*h

theorem divisible {ell : ℕ} [Fact ell.Prime] (s : Data ell) (w : IVec 9)
    (hp : s.atP w = 0) (hq : s.atQ w = 0) :
    ∃ z : IVec 2, s.evalZ w = fun j => (ell : ℤ)*z j := by
  rw [s.pFactors] at hp
  rw [s.qFactors] at hq
  have x : (s.a*s.d-s.b*s.c)*(s.evalZ w 0 : ZMod ell) = 0 := by
    linear_combination s.d*hp-s.b*hq
  have y : (s.a*s.d-s.b*s.c)*(s.evalZ w 1 : ZMod ell) = 0 := by
    linear_combination s.a*hq-s.c*hp
  have hx := (mul_eq_zero.mp x).resolve_left s.independentRows
  have hy := (mul_eq_zero.mp y).resolve_left s.independentRows
  have hf (i : Fin 2) : (s.evalZ w i : ZMod ell) = 0 := by fin_cases i <;> assumption
  choose z hz using fun i => (ZMod.intCast_zmod_eq_zero_iff_dvd _ ell).mp (hf i)
  exact ⟨z,funext hz⟩

theorem eightWords {ell N : ℕ} [Fact ell.Prime] (s : Data ell)
    (w : Fin 8 → IVec 9) (hind : LinearIndependent ℚ (toRat ∘ w))
    (pZero : ∀ i, s.atP (w i) = 0) (qZero : ∀ i, s.atQ (w i) = 0)
    (short : ∀ i, length (w i) ≤ N) (hn : 0 < N) :
    ((ell:ℝ)/N)^2 ≤ s.h/s.mu := by
  classical
  have escape : ∃ i, s.evalZ (w i) ≠ 0 := by
    by_contra! hz
    have hk (i) : toRat (w i) ∈ LinearMap.ker s.evalQ := by
      change s.evalQ (toRat (w i)) = 0
      rw [s.agreement, hz i]
      ext
      simp [toRat]
    let u : Fin 8 → LinearMap.ker s.evalQ := fun i => ⟨_,hk i⟩
    have hu : LinearIndependent ℚ u := LinearIndependent.of_comp (LinearMap.ker s.evalQ).subtype hind
    have hc := hu.fintype_card_le_finrank
    have hd := s.evalQ.finrank_range_add_finrank_ker
    simp [s.rankTwo] at hc hd
    omega
  obtain ⟨i,hi⟩ := escape
  obtain ⟨z,he⟩ := divisible s (w i) (pZero i) (qZero i)
  have hz : z ≠ 0 := by
    rintro rfl
    apply hi
    ext j
    simpa using congrFun he j
  have hfloor : (ell:ℝ)^2*s.mu ≤ s.height (s.evalZ (w i)) := by
    rw [he,s.heightMultiple]
    exact mul_le_mul_of_nonneg_left (s.minimum z hz) (sq_nonneg _)
  have hlen : (length (w i) : ℝ) ≤ N := by exact_mod_cast short i
  have hs : (length (w i) : ℝ)^2 ≤ (N:ℝ)^2 := by gcongr
  have ht := (hfloor.trans (s.triangleBound (w i))).trans
    (mul_le_mul_of_nonneg_right hs s.hNonneg)
  have hn' : 0 < (N:ℝ) := by exact_mod_cast hn
  rw [div_pow, div_le_div_iff₀ (sq_pos_of_pos hn') s.muPos]
  linarith

/-- The images of d independent words span at least d + r - 9 directions
    when the evaluation map has rank r. This supplies two or three
    independent images for the rank-three volume arguments. -/
theorem dimensionOfWordImages {r d : ℕ} (f : (Fin 9 → ℚ) →ₗ[ℚ] (Fin r → ℚ))
    (w : Fin d → Fin 9 → ℚ) (hi : LinearIndependent ℚ w) :
    d + Module.finrank ℚ f.range ≤ 9 + Module.finrank ℚ
      (f.comp (Submodule.span ℚ (Set.range w)).subtype).range := by
  let W := Submodule.span ℚ (Set.range w)
  let g := f.comp W.subtype
  have inc : g.ker.map W.subtype ≤ f.ker := by
    rintro y ⟨x,hx,rfl⟩
    exact hx
  have mono := Submodule.finrank_mono inc
  simp only [Submodule.finrank_map_subtype_eq] at mono
  have allDims := f.finrank_range_add_finrank_ker
  have subDims := g.finrank_range_add_finrank_ker
  have dimW : Module.finrank ℚ W = d := by simpa [W] using finrank_span_eq_card hi
  simp at allDims
  change d + _ ≤ 9 + Module.finrank ℚ g.range
  omega

theorem eightWordsRankThree {ell N mu h A : ℝ} (hN : 0 < N) (hm : 0 < mu)
    (hermite : 3*mu^2 ≤ 4*A^2) (area : ell^2*A^2 ≤ N^4*h^2) :
    (3*ell^2)/(4*N^4) ≤ (h/mu)^2 := by
  rw [div_pow, div_le_div_iff₀ (by positivity) (by positivity)]
  have he := mul_le_mul_of_nonneg_left hermite (show 0 ≤ ell^2 by positivity)
  linarith

/-- Squared index/Hadamard and the dimension-three Hermite inequality
    imply the rank-three alternative. -/
theorem nineWordsRankThree {ell N mu h A : ℝ} (hN : 0 < N) (hm : 0 < mu)
    (hermite : mu^3 ≤ 2*A^2) (volume : ell^4*A^2 ≤ N^6*h^3) :
    ell^4/(2*N^6) ≤ (h/mu)^3 := by
  rw [div_pow, div_le_div_iff₀ (by positivity) (by positivity)]
  have he := mul_le_mul_of_nonneg_left hermite (show 0 ≤ ell^4 by positivity)
  linarith

end EffectiveHeights.GramTwoPlace
