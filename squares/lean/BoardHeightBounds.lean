module

public import AssemblyRankTwoMetric
public import BoardGeometry
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

@[expose] public noncomputable section

namespace EffectiveHeights.Squares22

def Board.midReal (B : Board) (i : Fin 3) : ℝ := middle B.m B.S i
def Board.contentReal (B : Board) (i : Fin 3) : ℝ := content B.m B.D B.S i
def Board.logCenter (B : Board) : ℝ := Real.log (B.e : ℝ)

theorem Board.midReal_pos (B : Board) (i : Fin 3) : 0 < B.midReal i := by
  have hp := B.stepD_pos
  have hs := B.stepS_pos
  have h := B.steps_lt
  have h' : (0 : ℤ) < middle B.m B.S i := by
    fin_cases i <;> norm_num [middle, offset, Board.m] <;> omega
  unfold Board.midReal
  exact_mod_cast h'

theorem Board.contentReal_pos (B : Board) (i : Fin 3) : 0 < B.contentReal i := by
  have h : 0 < content B.m B.D B.S i := Int.gcd_pos_iff.mpr (Or.inr B.stepD_pos.ne')
  unfold Board.contentReal
  exact_mod_cast h

private theorem contents_product_dvd (B : Board) (hp : Primitive B.m B.D B.S) :
    (∏ i : Fin 3, (content B.m B.D B.S i : ℤ)) ∣ B.D := by
  have he := (B.modTwo hp).1
  have hs : Even B.S := even_iff_two_dvd.mpr ((by decide : (2 : ℤ) ∣ 8).trans (B.modTwo hp).2.2)
  let g (i : Fin 3) : ℤ := content B.m B.D B.S i
  have hg (i : Fin 3) : g i ∣ B.D := Int.gcd_dvd_right ..
  have hc (i j : Fin 3) (h : i ≠ j) : IsCoprime (g i) (g j) :=
    Int.isCoprime_iff_gcd_eq_one.mpr (by
      simpa [g] using (contents_pairwise hp (show Odd B.m from he.pow) hs h).gcd_eq_one)
  rw [Fin.prod_univ_three]
  exact ((hc 0 2 (by decide)).mul_left (hc 1 2 (by decide))).mul_dvd
    ((hc 0 1 (by decide)).mul_dvd (hg 0) (hg 1)) (hg 2)

theorem Board.firstAxisDepth_nonneg (B : Board) (hp : Primitive B.m B.D B.S) :
    0 ≤ B.firstAxisDepth := by
  change 0 ≤ Real.log ((B.D : ℝ) / ∏ i, B.contentReal i) / 2
  apply div_nonneg _ (by norm_num)
  apply Real.log_nonneg
  apply (le_div_iff₀ (Finset.prod_pos (fun i _ => B.contentReal_pos i))).2
  rw [one_mul]
  have h := Int.le_of_dvd B.stepD_pos (contents_product_dvd B hp)
  have hr : ((∏ i : Fin 3, (content B.m B.D B.S i : ℤ)) : ℝ) ≤ (B.D : ℝ) := by
    exact_mod_cast h
  push_cast at hr
  exact hr

/-- The product of the three middle entries gives the trace estimate. -/
theorem Board.trace_from_abscissae (B : Board) {h : Fin 3 → ℝ}
    (hh : ∀ i, Real.log (B.midReal i / B.contentReal i)/2 ≤ h i) :
    2*B.logCenter + B.firstAxisDepth < ∑ i, h i := by
  have hd : (0 : ℝ) < B.D := by exact_mod_cast B.stepD_pos
  have he : (0 : ℝ) < B.e := by exact_mod_cast B.center_pos
  have hs : (0 : ℝ) < B.S := by exact_mod_cast B.stepS_pos
  have hp : (B.D : ℝ) + B.S < (B.e : ℝ)^2 := by exact_mod_cast B.steps_lt
  have m₀ : B.midReal 0 = (B.e : ℝ)^2-B.S := by
    norm_num [Board.midReal, Board.m, middle, offset, sub_eq_add_neg]
  have m₁ : B.midReal 1 = (B.e : ℝ)^2 := by norm_num [Board.midReal, Board.m, middle, offset]
  have m₂ : B.midReal 2 = (B.e : ℝ)^2+B.S := by norm_num [Board.midReal, Board.m, middle, offset]
  have hprod : (B.D : ℝ)*(B.e : ℝ)^4 < ∏ i, B.midReal i := by
    rw [Fin.prod_univ_three,m₀,m₁,m₂]
    calc
      _ = (B.D : ℝ)*(B.e : ℝ)^2*((B.e : ℝ)^2) := by ring
      _ < ((B.e : ℝ)^2-B.S)*(B.e : ℝ)^2*((B.e : ℝ)^2) :=
        mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_right (by linarith) (by positivity)) (by positivity)
      _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith)
        (mul_nonneg (by rw [← m₀]; exact (B.midReal_pos _).le) (sq_nonneg _))
  have hl := Real.log_lt_log (mul_pos hd (pow_pos he _)) hprod
  rw [Real.log_mul hd.ne' (pow_ne_zero _ he.ne'), Real.log_pow,
    Real.log_prod (fun i _ => (B.midReal_pos i).ne')] at hl
  have hrat (i : Fin 3) : Real.log (B.midReal i / B.contentReal i) =
      Real.log (B.midReal i) - Real.log (B.contentReal i) :=
    Real.log_div (B.midReal_pos i).ne' (B.contentReal_pos i).ne'
  have h₀ := hh 0
  have h₁ := hh 1
  have h₂ := hh 2
  simp only [hrat] at h₀ h₁ h₂
  change 2*Real.log (B.e : ℝ) + Real.log ((B.D : ℝ) / ∏ i, B.contentReal i)/2 < _
  rw [Real.log_div hd.ne' (Finset.prod_pos (fun i _ => B.contentReal_pos i)).ne',
    Real.log_prod (fun i _ => (B.contentReal_pos i).ne')]
  simp only [Fin.sum_univ_three] at hl ⊢
  push_cast at hl
  linarith only [hl,h₀,h₁,h₂]

private theorem crossing_product_divisibility (B : Board) (hp : Primitive B.m B.D B.S)
    (i : Fin 3) :
    ((content B.m B.D B.S i : ℤ)^3 * ∏ j : Fin 3, (content B.m B.S B.D j : ℤ)) ∣
      ∏ j : Fin 3, cell B.m B.D B.S i j := by
  have hd := Finset.prod_dvd_prod_of_dvd (s := Finset.univ)
    (fun j => (content B.m B.D B.S i : ℤ)*(content B.m B.S B.D j : ℤ))
    (fun j => cell B.m B.D B.S i j) (fun j _ => by exact_mod_cast (crossing_content hp i j).2)
  rwa [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ, Fintype.card_fin] at hd

/-- Crossing divisibility bounds the mark's logarithmic height from below. -/
theorem Board.crossing_from_abscissa (B : Board) (hp : Primitive B.m B.D B.S) (i : Fin 3) :
    (Real.log (B.S : ℝ) - 2*B.transpose.firstAxisDepth)/6 <
      Real.log (B.midReal i / B.contentReal i)/2 := by
  have hd : (0 : ℝ) < B.D := by exact_mod_cast B.stepD_pos
  have hs : (0 : ℝ) < B.S := by exact_mod_cast B.stepS_pos
  let M := B.midReal i
  let g := B.contentReal i
  let G := ∏ j, B.transpose.contentReal j
  have hM : 0 < M := B.midReal_pos i
  have hg : 0 < g := B.contentReal_pos i
  have hG : 0 < G := Finset.prod_pos (fun j _ => B.transpose.contentReal_pos j)
  have hcell (j : Fin 3) : (0 : ℤ) < cell B.m B.D B.S i j := by
    change (0 : ℤ) < cell (B.e^2) B.D B.S i j
    rw [← B.square_eq]
    exact sq_pos_of_ne_zero (B.root_pos i j).ne'
  have hpint := Int.le_of_dvd (Finset.prod_pos (fun j _ => hcell j))
    (crossing_product_divisibility B hp i)
  have hle : g^3*G ≤ ∏ j : Fin 3, (cell B.m B.D B.S i j : ℝ) := by
    dsimp [g,G,Board.contentReal,Board.transpose,Board.m]
    exact_mod_cast hpint
  have hpoly : (∏ j : Fin 3, (cell B.m B.D B.S i j : ℝ)) = M*(M^2-(B.D : ℝ)^2) := by
    rw [Fin.prod_univ_three]
    simp [M, Board.midReal, cell, offset]
    ring
  rw [hpoly] at hle
  have hstrict : g^3*G < M^3 := hle.trans_lt (by nlinarith only [mul_pos hM (sq_pos_of_ne_zero hd.ne')])
  have hl := Real.log_lt_log (mul_pos (pow_pos hg _) hG) hstrict
  rw [Real.log_mul (pow_ne_zero _ hg.ne') hG.ne', Real.log_pow, Real.log_pow] at hl
  change (Real.log (B.S : ℝ) - 2*(Real.log ((B.S : ℝ)/G)/2))/6 < Real.log (M/g)/2
  rw [Real.log_div hs.ne' hG.ne', Real.log_div hM.ne' hg.ne']
  push_cast at hl
  linarith only [hl]

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.Board.firstAxisDepth_nonneg
#print axioms EffectiveHeights.Squares22.Board.trace_from_abscissae
#print axioms EffectiveHeights.Squares22.Board.crossing_from_abscissa
