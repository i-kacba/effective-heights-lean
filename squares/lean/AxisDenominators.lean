module

public import BoardMarkHeight
public import BoardHeightBounds
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FieldSimp

@[expose] public section

namespace EffectiveHeights.Squares22

/-- The expected gcd of the three reduced normalised denominators. -/
def Board.commonDenominator (B : Board) : ℤ :=
  B.D / ∏ i : Fin 3, (content B.m B.D B.S i : ℤ)

theorem Board.mark_denominator_mul_content (B : Board) (i : Fin 3) :
    (normalizedAbscissa (B.mark i)).2 * (content B.m B.D B.S i : ℤ) = B.D := by
  have hg : (0 : ℝ) < (content B.m B.D B.S i : ℝ) := B.contentReal_pos i
  have h := (eq_div_iff hg.ne').mp (B.mark_reduced_coordinates i).2
  exact_mod_cast h

private theorem prod_three_dvd {g : Fin 3 → ℤ} {n : ℤ}
    (hc : ∀ i j, i ≠ j → IsCoprime (g i) (g j)) (hg : ∀ i, g i ∣ n) :
    (∏ i : Fin 3, g i) ∣ n := by
  rw [Fin.prod_univ_three]
  exact ((hc 0 2 (by decide)).mul_left (hc 1 2 (by decide))).mul_dvd
    ((hc 0 1 (by decide)).mul_dvd (hg 0) (hg 1)) (hg 2)

private theorem axis_contents_coprime (B : Board) (hp : Primitive B.m B.D B.S)
    {i j : Fin 3} (hij : i ≠ j) :
    IsCoprime (content B.m B.D B.S i : ℤ) (content B.m B.D B.S j : ℤ) := by
  obtain ⟨he,_,hs⟩ := B.modTwo hp
  have hS : Even B.S := even_iff_two_dvd.mpr ((by decide : (2 : ℤ) ∣ 8).trans hs)
  exact Int.isCoprime_iff_gcd_eq_one.mpr
    (contents_pairwise hp (show Odd B.m from he.pow) hS hij).gcd_eq_one

theorem Board.commonDenominator_mul_contents (B : Board) (hp : Primitive B.m B.D B.S) :
    B.commonDenominator * (∏ i : Fin 3, (content B.m B.D B.S i : ℤ)) = B.D :=
  Int.ediv_mul_cancel (prod_three_dvd (fun _ _ => axis_contents_coprime B hp)
    (fun _ => Int.gcd_dvd_right ..))

/-- The common reduced denominator through its divisibility property, ready
for transport to prime powers or the other axis via transpose. -/
theorem Board.dvd_commonDenominator_iff (B : Board) (hp : Primitive B.m B.D B.S) (n : ℤ) :
    n ∣ B.commonDenominator ↔ ∀ i, n ∣ (normalizedAbscissa (B.mark i)).2 := by
  let g (i : Fin 3) : ℤ := content B.m B.D B.S i
  let k := B.commonDenominator
  have hG : k * (∏ i : Fin 3, g i) = B.D := B.commonDenominator_mul_contents hp
  have hg (i : Fin 3) : g i ≠ 0 := by
    have H := B.mark_denominator_mul_content i
    change (normalizedAbscissa (B.mark i)).2 * g i = B.D at H
    exact right_ne_zero_of_mul (H ▸ B.stepD_pos.ne')
  have hgi (i : Fin 3) : g i ∣ ∏ j : Fin 3, g j := Finset.dvd_prod_of_mem _ (Finset.mem_univ _)
  have hd (i : Fin 3) : k ∣ (normalizedAbscissa (B.mark i)).2 := by
    apply (Int.mul_dvd_mul_iff_right (hg i)).mp
    rw [B.mark_denominator_mul_content, ← hG]
    exact mul_dvd_mul_left k (hgi i)
  refine ⟨fun h i => h.trans (hd i), fun h => ?_⟩
  have hnd : n ∣ B.D := (h 0).trans ⟨g 0, (B.mark_denominator_mul_content 0).symm⟩
  obtain ⟨t, ht⟩ := hnd
  have hn : n ≠ 0 := by
    intro H
    rw [H, zero_mul] at ht
    exact B.stepD_pos.ne' ht
  have hgt (i : Fin 3) : g i ∣ t := by
    apply (Int.mul_dvd_mul_iff_right hn).mp
    rw [mul_comm t n, ← ht, ← B.mark_denominator_mul_content i, mul_comm (g i)]
    exact mul_dvd_mul_right (h i) (g i)
  have hprod := prod_three_dvd (fun _ _ => axis_contents_coprime B hp) hgt
  have hprod0 : (∏ i : Fin 3, g i) ≠ 0 := Finset.prod_ne_zero_iff.mpr fun i _ => hg i
  apply (Int.mul_dvd_mul_iff_right hprod0).mp
  rw [hG,ht]
  exact mul_dvd_mul_left n hprod

theorem Board.marked_is_double (B : Board) (P : MarkedLattice B) : IsDouble P.val := by
  obtain ⟨P,hP⟩ := P
  induction hP using AddSubgroup.closure_induction with
  | mem P h =>
    obtain ⟨i,rfl⟩ := h
    exact B.mark_is_double i
  | zero => exact ⟨0, by simp⟩
  | add P Q _ _ hP hQ =>
    obtain ⟨U,hU⟩ := hP
    obtain ⟨V,hV⟩ := hQ
    change P = U+U at hU
    change Q = V+V at hV
    refine ⟨U+V, ?_⟩
    change P+Q = _
    rw [hU,hV]
    abel
  | neg P _ hP =>
    obtain ⟨U,hU⟩ := hP
    change P = U+U at hU
    refine ⟨-U, ?_⟩
    change -P = _
    rw [hU,neg_add]

/-- Once common denominator divisibility persists in the marked group,
the doubling comparison gives the lattice height floor. -/
theorem Board.height_floor_of_commonDenominator_dvd (B : Board) (hp : Primitive B.m B.D B.S)
    {h : (congruentCurve (B.D : ℚ)).Point → ℝ} (hh : IsDoublingHeight h)
    (P : MarkedLattice B) (hP : P ≠ 0)
    (hdiv : B.commonDenominator ∣ (normalizedAbscissa P.val).2) : B.firstAxisDepth ≤ h P.val := by
  have hn : P.val ≠ 0 := fun h0 => hP (Subtype.ext h0)
  have hden : 0 < (normalizedAbscissa P.val).2 := by
    rw [normalizedAbscissa, if_neg hn]
    change 0 < (((P.val.xRep 0 / (B.D : ℚ)).den : ℕ) : ℤ)
    exact_mod_cast (P.val.xRep 0 / (B.D : ℚ)).pos
  have hG : 0 < ∏ i : Fin 3, (content B.m B.D B.S i : ℝ) :=
    Finset.prod_pos fun i _ => B.contentReal_pos i
  have hkr : (B.commonDenominator : ℝ) = (B.D : ℝ) / ∏ i : Fin 3, (content B.m B.D B.S i : ℝ) := by
    apply (eq_div_iff hG.ne').mpr
    exact_mod_cast B.commonDenominator_mul_contents hp
  have hk : (0 : ℝ) < B.commonDenominator := by
    rw [hkr]
    exact div_pos (by exact_mod_cast B.stepD_pos) hG
  have hle : (B.commonDenominator : ℝ) ≤ ((normalizedAbscissa P.val).2 : ℝ) := by
    exact_mod_cast Int.le_of_dvd hden hdiv
  have hlog := div_le_div_of_nonneg_right (Real.log_le_log hk hle) (by norm_num : (0 : ℝ) ≤ 2)
  obtain ⟨Q,hQ⟩ := B.marked_is_double P
  have hd : (B.D : ℚ) ≠ 0 := by exact_mod_cast B.stepD_pos.ne'
  have hfloor := hh.double_denominator_bound hd Q (by rwa [← hQ])
  rw [← hQ] at hfloor
  rw [Board.firstAxisDepth, ← hkr]
  exact hlog.trans hfloor

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.Board.dvd_commonDenominator_iff
#print axioms EffectiveHeights.Squares22.Board.marked_is_double
#print axioms EffectiveHeights.Squares22.Board.height_floor_of_commonDenominator_dvd
