module

public import DyadicAddition
public import EffectiveHeights.SquaresRankTwo.Assembly
public import Mathlib.NumberTheory.Padics.PadicNumbers
import Mathlib.RingTheory.LocalRing.ResidueField.Basic
public import Mathlib.RingTheory.Valuation.ValuationSubring
import Mathlib.Tactic.Ring

@[expose] public section

namespace EffectiveHeights.Squares22

open WeierstrassCurve.Affine

local instance : Fact (Nat.Prime 2) := ⟨by decide⟩

/-- The subring of rationals integral at two. -/
abbrev DyadicIntegers := (Rat.padicValuation 2).valuationSubring

local notation "R₂" => DyadicIntegers
local notation "red" => IsLocalRing.residue R₂
local notation "ι" => algebraMap R₂ ℚ

private theorem include_injective : Function.Injective ι := Subtype.val_injective

private theorem residue_int_zero (n : ℤ) : red (n : R₂) = 0 ↔ (2 : ℤ) ∣ n := by
  rw [IsLocalRing.residue_eq_zero_iff, Valuation.mem_maximalIdeal_iff]
  change (Rat.padicValuation 2) (ι (n : R₂)) < 1 ↔ _
  rw [map_intCast, Rat.padicValuation_cast, Int.padicValuation_lt_one_iff]
  norm_num

private theorem two_dvd_of_residue_zero {a : R₂} (h : red a = 0) : (2 : R₂) ∣ a := by
  let v := Rat.padicValuation 2
  have ha : v (ι a) < 1 := by
    rwa [IsLocalRing.residue_eq_zero_iff, Valuation.mem_maximalIdeal_iff] at h
  have h2 : v 2 = WithZero.exp (-1) := by simpa using Rat.padicValuation_self 2
  have h2ne : v 2 ≠ 0 := by rw [h2]; exact WithZero.exp_ne_zero
  have hle : v (ι a) ≤ v 2 := by
    apply (WithZero.lt_mul_exp_iff_le h2ne).mp
    rw [h2, ← WithZero.exp_add]
    simpa using ha
  have hmem : ι a / 2 ∈ R₂ := by
    change v (ι a / 2) ≤ 1
    rw [map_div₀]
    exact (div_le_one₀ (pos_of_ne_zero h2ne)).mpr hle
  refine ⟨⟨ι a/2, hmem⟩, include_injective ?_⟩
  rw [map_mul, map_ofNat]
  change ι a = 2 * (ι a/2)
  ring

private theorem residue_odd {n : ℤ} (h : Odd n) : red (n : R₂) = 1 := by
  have hdiv : (2 : ℤ) ∣ n - 1 := by
    obtain ⟨k, hk⟩ := h
    exact ⟨k, by omega⟩
  have hzero := (residue_int_zero (n - 1)).2 hdiv
  rw [Int.cast_sub, Int.cast_one, map_sub, map_one] at hzero
  exact sub_eq_zero.mp hzero

/-- Integral coordinates `(t, w) = (x/y, 1/y)` on the `Y = 1` chart.
The identity has chart coordinates `(0, 0)`. -/
def DyadicChart {d : ℚ} (P : (congruentCurve d).Point) (t w : R₂) : Prop :=
  match P with
  | .zero => t = 0 ∧ w = 0
  | .some x y _ => y ≠ 0 ∧ ι t = x/y ∧ ι w = 1/y

private theorem chart_unique {d : ℚ} {P : (congruentCurve d).Point} {t w u v : R₂}
    (h : DyadicChart P t w) (g : DyadicChart P u v) : t = u := by
  cases P with
  | zero => exact h.1.trans g.1.symm
  | some x y hP => exact include_injective (h.2.1.trans g.2.1.symm)

theorem dyadic_chart_neg {d : ℚ} {P : (congruentCurve d).Point} {t w : R₂}
    (h : DyadicChart P t w) : DyadicChart (-P) (-t) (-w) := by
  cases P with
  | zero =>
    obtain ⟨rfl, rfl⟩ := h
    exact ⟨neg_zero, neg_zero⟩
  | some x y hP =>
    obtain ⟨hy, ht, hw⟩ := h
    rw [Point.neg_some]
    simp only [negY, congruentCurve, zero_mul, sub_zero, DyadicChart]
    exact ⟨neg_ne_zero.mpr hy, by rw [map_neg, ht, div_neg],
      by rw [map_neg, hw, div_neg]⟩

private theorem finite_dyadic_chart_add {d t w t' w' : R₂} (hd : red d = 0)
    {x y u v : ℚ} {hP : (congruentCurve (ι d)).Nonsingular x y}
    {hQ : (congruentCurve (ι d)).Nonsingular u v}
    (P : DyadicChart (.some x y hP) t w) (Q : DyadicChart (.some u v hQ) t' w')
    (hxy : ¬ (x = u ∧ y = (congruentCurve (ι d)).negY u v)) :
    ∃ T W : R₂, DyadicChart (.some x y hP + .some u v hQ) T W ∧
      red T = red t + red t' := by
  obtain ⟨hy, ht, hw⟩ := P
  obtain ⟨hv, ht', hw'⟩ := Q
  let C := shortAddCoordinates (-(d^2)) t 1 w t' 1 w'
  have redX : red C.1 = red t + red t' := by simp [C, shortAddCoordinates, hd]
  have redY : red C.2.1 = 1 := by simp [C, shortAddCoordinates, hd]
  obtain ⟨b, hb⟩ := (IsLocalRing.residue_ne_zero_iff_isUnit C.2.1).mp
    (redY ▸ one_ne_zero)
  let invY : R₂ := (↑b⁻¹ : R₂)
  have inv_eq : C.2.1 * invY = 1 := by rw [← hb]; exact b.mul_inv
  have red_inv : red invY = 1 := by simpa [redY] using congrArg red inv_eq
  have inv_q : ι C.2.1 * ι invY = 1 := by simpa using congrArg ι inv_eq
  let A := shortAddCoordinates (-(ι d)^2) x y 1 u v 1
  have homogeneous : (ι C.1, ι C.2.1, ι C.2.2) =
      ((1/y*(1/v))^2*A.1, (1/y*(1/v))^2*A.2.1, (1/y*(1/v))^2*A.2.2) := by
    have mapC : (ι C.1, ι C.2.1, ι C.2.2) =
        shortAddCoordinates (-(ι d)^2) (ι t) 1 (ι w) (ι t') 1 (ι w') := by
      simp only [C, shortAddCoordinates, map_mul, map_add, map_sub, map_neg, map_pow,
        map_one, map_ofNat]
    rw [mapC, ht, hw, ht', hw']
    have h := shortAddCoordinates_scale (-(ι d)^2) x y 1 u v 1 (1/y) (1/v)
    simpa only [one_div, div_eq_inv_mul, mul_one, inv_mul_cancel₀ hy, inv_mul_cancel₀ hv, A]
      using h
  have hcoords := shortAddCoordinates_affine hP hQ hxy
  change A.1 = _ ∧ A.2.1 = _ at hcoords
  let s := (congruentCurve (ι d)).slope x u y v
  let X := (congruentCurve (ι d)).addX x u s
  let Y := (congruentCurve (ι d)).addY x u y s
  have hX := congrArg Prod.fst homogeneous
  have hY := congrArg (fun p => p.2.1) homogeneous
  have hZ := congrArg (fun p => p.2.2) homogeneous
  dsimp only at hX hY hZ
  have sumX : ι C.1 = X * ι C.2.2 := by rw [hX, hZ, hcoords.1]; unfold X s; ring
  have sumY : ι C.2.1 = Y * ι C.2.2 := by rw [hY, hZ, hcoords.2]; unfold Y s; ring
  rw [sumY, mul_assoc] at inv_q
  have hNewY : Y ≠ 0 := by intro h; rw [h, zero_mul] at inv_q; exact zero_ne_one inv_q
  have hW : ι C.2.2 * ι invY = 1/Y := by
    apply (eq_div_iff hNewY).2
    rwa [mul_comm]
  refine ⟨C.1*invY, C.2.2*invY, ?_, by simp [redX, red_inv]⟩
  rw [Point.add_some hxy]
  change Y ≠ 0 ∧ ι (C.1*invY) = X/Y ∧ ι (C.2.2*invY) = 1/Y
  refine ⟨hNewY, ?_, by rwa [map_mul]⟩
  rw [map_mul, sumX, mul_assoc, hW]
  simp [div_eq_mul_inv]

/-- The integral chart is closed under addition, and `x/y` adds in the
residue field when the curve coefficient `d` is even. -/
theorem dyadic_chart_add {d t w u v : R₂} (hd : red d = 0)
    {P Q : (congruentCurve (ι d)).Point} (hP : DyadicChart P t w) (hQ : DyadicChart Q u v) :
    ∃ T W : R₂, DyadicChart (P + Q) T W ∧ red T = red t + red u := by
  cases P with
  | zero =>
    obtain ⟨rfl, rfl⟩ := hP
    exact ⟨u, v, hQ, by simp⟩
  | some x y h₁ =>
    cases Q with
    | zero =>
      obtain ⟨rfl, rfl⟩ := hQ
      exact ⟨t, w, hP, by simp⟩
    | some x' y' h₂ =>
      by_cases h : x = x' ∧ y = (congruentCurve (ι d)).negY x' y'
      · have opp : Point.some x y h₁ = -Point.some x' y' h₂ := by
          rw [Point.neg_some, Point.some.injEq]
          exact h
        have ht := chart_unique (opp ▸ hP) (dyadic_chart_neg hQ)
        refine ⟨0, 0, ?_, by simp [ht]⟩
        rw [opp, neg_add_cancel]
        exact ⟨rfl, rfl⟩
      · exact finite_dyadic_chart_add hd hP hQ h

/-- On the scaled model `x = 4x'`, `y = 8y'`, the parameter at infinity
`-x'/y'` is `-2t`. The parameter adds modulo four in the dyadic integers. -/
theorem dyadic_chart_add_mod_four {d t w u v : R₂} (hd : red d = 0)
    {P Q : (congruentCurve (ι d)).Point} (hP : DyadicChart P t w) (hQ : DyadicChart Q u v) :
    ∃ T W : R₂, DyadicChart (P + Q) T W ∧
      (4 : R₂) ∣ (-2*T) - ((-2*t) + (-2*u)) := by
  obtain ⟨T, W, h, hres⟩ := dyadic_chart_add hd hP hQ
  have hzero : red (t+u-T) = 0 := by rw [map_sub, map_add, hres, sub_self]
  obtain ⟨k, hk⟩ := two_dvd_of_residue_zero hzero
  refine ⟨T, W, h, k, ?_⟩
  calc
    (-2*T) - ((-2*t) + (-2*u)) = 2*(t+u-T) := by ring
    _ = 4*k := by rw [hk]; ring

private def dyadicPoints (d : R₂) (hd : red d = 0) : AddSubgroup (congruentCurve (ι d)).Point where
  carrier := {P | ∃ t w : R₂, DyadicChart P t w}
  zero_mem' := ⟨0, 0, rfl, rfl⟩
  add_mem' := by
    rintro P Q ⟨t,w,hP⟩ ⟨u,v,hQ⟩
    obtain ⟨T,W,h,_⟩ := dyadic_chart_add hd hP hQ
    exact ⟨T,W,h⟩
  neg_mem' := by
    rintro P ⟨t,w,h⟩
    exact ⟨-t,-w,dyadic_chart_neg h⟩

private noncomputable def parameter (d : R₂) (hd : red d = 0) :
    dyadicPoints d hd →+ IsLocalRing.ResidueField R₂ where
  toFun P := red (Classical.choose P.property)
  map_zero' := by
    have h := (Classical.choose_spec (0 : dyadicPoints d hd).property).choose_spec
    rw [chart_unique h (show DyadicChart (0 : (congruentCurve (ι d)).Point) 0 0 from ⟨rfl,rfl⟩)]
    exact map_zero red
  map_add' P Q := by
    have hP := (Classical.choose_spec P.property).choose_spec
    have hQ := (Classical.choose_spec Q.property).choose_spec
    obtain ⟨T,W,h,hres⟩ := dyadic_chart_add hd hP hQ
    have hsum := (Classical.choose_spec (P+Q).property).choose_spec
    change red (Classical.choose (P+Q).property) = _
    rwa [chart_unique hsum h]

/-- If three points have integral chart coordinates whose parameters each
reduce to one, an exact relation has even coefficient sum. -/
theorem dyadic_relation_even (d : R₂) (hd : red d = 0)
    (P : Fin 3 → (congruentCurve (ι d)).Point) (r : RelationRow)
    (hchart : ∀ i, ∃ t w : R₂, DyadicChart (P i) t w ∧ red t = 1)
    (hr : relationSum P r = 0) : (r 0+r 1+r 2) % 2 = 0 := by
  let M (i : Fin 3) : dyadicPoints d hd :=
    ⟨P i, by obtain ⟨t,w,h,_⟩ := hchart i; exact ⟨t,w,h⟩⟩
  have hM : relationSum M r = 0 := by
    apply Subtype.ext
    simpa only [relationSum, AddSubgroup.coe_add, AddSubgroup.coe_zsmul, AddSubgroup.coe_zero, M]
      using hr
  have hval (i : Fin 3) : parameter d hd (M i) = 1 := by
    obtain ⟨t,w,h,ht⟩ := hchart i
    have hm := (Classical.choose_spec (M i).property).choose_spec
    change red (Classical.choose (M i).property) = 1
    rwa [chart_unique hm h]
  have key := congrArg (parameter d hd) hM
  simp only [relationSum, map_add, map_zsmul, hval, map_zero, zsmul_one] at key
  apply Int.emod_eq_zero_of_dvd
  apply (residue_int_zero _).mp
  rw [map_intCast, Int.cast_add, Int.cast_add]
  exact key

private theorem int_dyadic_chart {d : ℚ} {x y : ℤ}
    (h : (congruentCurve d).Nonsingular (x : ℚ) (y : ℚ)) (hx : Odd x) (hy : Odd y) :
    ∃ t w : R₂, DyadicChart (.some (x : ℚ) (y : ℚ) h) t w ∧ red t = 1 := by
  obtain ⟨b, hb⟩ := (IsLocalRing.residue_ne_zero_iff_isUnit (y : R₂)).mp
    (residue_odd hy ▸ one_ne_zero)
  let w : R₂ := (↑b⁻¹ : R₂)
  have hmul : (y : R₂)*w = 1 := by rw [← hb]; exact b.mul_inv
  have hq : (y : ℚ)*ι w = 1 := by simpa using congrArg ι hmul
  have hyq : (y : ℚ) ≠ 0 := by intro hy; rw [hy, zero_mul] at hq; exact zero_ne_one hq
  have hw : ι w = 1/(y : ℚ) := (eq_div_iff hyq).2 (by simpa only [mul_comm] using hq)
  have hwred : red w = 1 := by simpa [residue_odd hy] using congrArg red hmul
  refine ⟨(x : R₂)*w, w, ⟨hyq, ?_, hw⟩, by simp [residue_odd hx, hwred]⟩
  simp [map_mul, hw, div_eq_mul_inv]

/-- Every exact integer relation on the marked axis of a primitive board
has even coefficient sum. Apply this to the transpose for the other axis. -/
theorem Board.relation_even (B : Board) (hB : Primitive B.m B.D B.S) (r : RelationRow)
    (hr : relationSum B.mark r = 0) : (r 0+r 1+r 2) % 2 = 0 := by
  obtain ⟨he, hD, hS⟩ := B.modTwo hB
  have hD₂ := dvd_trans (by decide : (2 : ℤ) ∣ 8) hD
  have hS₂ := dvd_trans (by decide : (2 : ℤ) ∣ 8) hS
  have hd : red (B.D : R₂) = 0 := (residue_int_zero _).2 hD₂
  have odd_middle (i : Fin 3) : Odd (middle B.m B.S i) := by
    unfold middle Board.m
    exact he.pow.add_even ((even_iff_two_dvd.mpr hS₂).mul_left _)
  have odd_root (i j : Fin 3) : Odd (B.root i j) := by
    have hcell : Odd (cell B.m B.D B.S i j) :=
      (odd_middle i).add_even ((even_iff_two_dvd.mpr hD₂).mul_left _)
    change Odd (cell (B.e^2) B.D B.S i j) at hcell
    rw [← B.square_eq] at hcell
    exact (Int.odd_pow' (by decide : (2 : ℕ) ≠ 0)).mp hcell
  apply dyadic_relation_even (B.D : R₂) hd B.mark r _ hr
  intro i
  exact int_dyadic_chart _ (odd_middle i) (((odd_root i 0).mul (odd_root i 1)).mul (odd_root i 2))

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.dyadic_chart_neg
#print axioms EffectiveHeights.Squares22.dyadic_chart_add
#print axioms EffectiveHeights.Squares22.dyadic_chart_add_mod_four
#print axioms EffectiveHeights.Squares22.dyadic_relation_even
#print axioms EffectiveHeights.Squares22.Board.relation_even
