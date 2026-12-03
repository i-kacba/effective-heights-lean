module

public import BoardChord
public import BoardDoubles
public import AxisDenominators
public import RationalHeightPlaces
public import BoardHeightBounds
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Field.ZMod

@[expose] public section

namespace EffectiveHeights.Squares22

open WeierstrassCurve.Affine.Point

/-- The nonnegative pole order, twice the depth in §§2–4. -/
def poleOrder (p : ℕ) (x : ℚ) : ℤ := max 0 (-padicValRat p x)

noncomputable def Board.chordPlusX (B : Board) (i j : Fin 3) : ℚ :=
  (B.mark i+B.mark j).xRep 0 / (B.D : ℚ)

noncomputable def Board.chordMinusX (B : Board) (i j : Fin 3) : ℚ :=
  (B.mark i-B.mark j).xRep 0 / (B.D : ℚ)

/-- Lemma 3.2(1): the mark sums and differences are finite nonzero doubles. -/
theorem Board.mark_chord_doubles (B : Board) {i j : Fin 3} (hij : i ≠ j) :
    (B.mark i+B.mark j ≠ 0 ∧ IsDouble (B.mark i+B.mark j)) ∧
      (B.mark i-B.mark j ≠ 0 ∧ IsDouble (B.mark i-B.mark j)) := by
  obtain ⟨⟨hp,_⟩,⟨hm,_⟩⟩ := B.mark_chord_abscissae hij
  obtain ⟨U,hU⟩ := B.mark_is_double i
  obtain ⟨V,hV⟩ := B.mark_is_double j
  refine ⟨⟨hp, U+V, ?_⟩, ⟨hm, U-V, ?_⟩⟩ <;> rw [hU,hV] <;> abel

local notation "v" => padicValRat

variable {p : ℕ}

private theorem val_pair [Fact p.Prime] {x y : ℚ} (hx : x ≠ 0) (hy : y ≠ 0) (hd : y-x ≠ 0) :
    (v p x = v p y ∧ v p x ≤ v p (y-x)) ∨
      (v p x ≠ v p y ∧ v p (y-x) = min (v p x) (v p y)) := by
  by_cases h : v p x = v p y
  · left
    refine ⟨h, ?_⟩
    have H := padicValRat.min_le_padicValRat_add (p := p) (show y + -x ≠ 0 by rwa [← sub_eq_add_neg])
    simpa only [padicValRat.neg, h, min_self, ← sub_eq_add_neg] using H
  · right
    refine ⟨h, ?_⟩
    have H := padicValRat.add_eq_min (p := p) (show y + -x ≠ 0 by rwa [← sub_eq_add_neg])
      hy (neg_ne_zero.mpr hx) (by rwa [padicValRat.neg, ne_comm])
    simpa only [padicValRat.neg, ← sub_eq_add_neg, min_comm] using H

/-- Equations (4.1) and Proposition 4.5 let the product and difference determine
both valuations whenever the difference is below half the product valuation. -/
theorem abs_poleOrder_sub_of_lt [Fact p.Prime] {x y : ℚ} (hx : x ≠ 0) (hy : y ≠ 0)
    (hd : y-x ≠ 0) (h : 2*v p (y-x) < v p (x*y)) :
    |poleOrder p x - poleOrder p y| =
      max 0 (-v p (y-x)) - max 0 (v p (y-x) - v p (x*y)) := by
  have hsum := padicValRat.mul (p := p) hx hy
  have hpair := val_pair (p := p) hx hy hd
  unfold poleOrder
  rcases hpair with ⟨he,hge⟩ | ⟨hne,hmin⟩
  · omega
  · rcases le_total (v p x) (v p y) with hxy | hyx
    · rw [min_eq_left hxy] at hmin
      rw [abs_of_nonneg (by omega)]
      omega
    · rw [min_eq_right hyx] at hmin
      rw [abs_of_nonpos (by omega)]
      omega

/-- Proposition 4.2(b,c): when the difference is at least half the product
valuation the pole orders agree. -/
theorem poleOrder_eq_of_le [Fact p.Prime] {x y : ℚ} (hx : x ≠ 0) (hy : y ≠ 0)
    (hd : y-x ≠ 0) (h : v p (x*y) ≤ 2*v p (y-x)) : poleOrder p x = poleOrder p y := by
  have hsum := padicValRat.mul (p := p) hx hy
  have hpair := val_pair (p := p) hx hy hd
  unfold poleOrder
  omega

private theorem v_nonneg (p : ℕ) (n : ℤ) : 0 ≤ v p (n : ℚ) := by
  rw [padicValRat.of_int]
  exact Int.natCast_nonneg _

private theorem v_zero_of_not_dvd {p : ℕ} {n : ℤ} (h : ¬ (p : ℤ) ∣ n) : v p (n : ℚ) = 0 := by
  rw [padicValRat.of_int, padicValInt.eq_zero_of_not_dvd h, Nat.cast_zero]

private theorem v_ge_of_pow_dvd [Fact p.Prime] {n : ℤ} (hn : n ≠ 0) {k : ℕ}
    (h : (p : ℤ)^k ∣ n) : (k : ℤ) ≤ v p (n : ℚ) := by
  rw [padicValRat.of_int]
  exact_mod_cast ((padicValInt_dvd_iff k n).1 h).resolve_left hn

private theorem pow_dvd_of_v_ge [Fact p.Prime] {n : ℤ} (k : ℕ)
    (h : (k : ℤ) ≤ v p (n : ℚ)) : (p : ℤ)^k ∣ n := by
  rw [padicValRat.of_int] at h
  exact (padicValInt_dvd_iff k n).2 (Or.inr (by exact_mod_cast h))

private theorem v_int_eq_iff_not_dvd [Fact p.Prime] {n : ℤ} (hn : n ≠ 0) :
    v p (n : ℚ) = 0 ↔ ¬ (p : ℤ) ∣ n := by
  refine ⟨fun h hd => ?_, v_zero_of_not_dvd⟩
  have h₁ := v_ge_of_pow_dvd (p := p) hn (k := 1) (by simpa only [pow_one] using hd)
  omega

private theorem v_int_pos_of_dvd [Fact p.Prime] {n : ℤ} (hn : n ≠ 0) (h : (p : ℤ) ∣ n) :
    0 < v p (n : ℚ) := by
  have hh := v_ge_of_pow_dvd (p := p) hn (k := 1) (by simpa only [pow_one] using h)
  omega

/-- Integer congruence modulo `p^k` preserves valuations below `k`. -/
private theorem v_eq_of_sub_dvd [Fact p.Prime] {a b : ℤ} (ha : a ≠ 0) (hb : b ≠ 0)
    {k : ℕ} (h : (p : ℤ)^k ∣ a-b) (hlt : v p (b : ℚ) < k) : v p (a : ℚ) = v p (b : ℚ) := by
  by_cases he : a-b = 0
  · rw [sub_eq_zero.mp he]
  have hd := v_ge_of_pow_dvd he h
  have heq : (b : ℚ) + ((a-b : ℤ) : ℚ) = a := by push_cast; ring
  have hn : (b : ℚ) + ((a-b : ℤ) : ℚ) ≠ 0 := by rw [heq]; exact_mod_cast ha
  have hbq : (b : ℚ) ≠ 0 := by exact_mod_cast hb
  have hdq : ((a-b : ℤ) : ℚ) ≠ 0 := by exact_mod_cast he
  simpa only [heq] using padicValRat.add_eq_of_lt (p := p) hn hbq hdq (by omega)

private theorem v_ge_of_sub_dvd [Fact p.Prime] {a b : ℤ} (ha : a ≠ 0) {k : ℕ}
    (h : (p : ℤ)^k ∣ a-b) (hb : (k : ℤ) ≤ v p (b : ℚ)) : (k : ℤ) ≤ v p (a : ℚ) := by
  apply v_ge_of_pow_dvd ha
  simpa using dvd_add (pow_dvd_of_v_ge k hb) h

private theorem val_int_mul [Fact p.Prime] {a b : ℤ} (ha : a ≠ 0) (hb : b ≠ 0) :
    v p ((a*b : ℤ) : ℚ) = v p (a : ℚ) + v p (b : ℚ) := by
  push_cast
  exact padicValRat.mul (by exact_mod_cast ha) (by exact_mod_cast hb)

private theorem val_int_pow [Fact p.Prime] (a : ℤ) (k : ℕ) :
    v p ((a^k : ℤ) : ℚ) = (k : ℤ)*v p (a : ℚ) := by
  push_cast
  exact padicValRat.pow _

/-- The two valuation identities underlying Propositions 4.2 and 4.3. -/
theorem Board.chord_valuation_data (B : Board) {p : ℕ} [Fact p.Prime] {i j : Fin 3} (hij : i ≠ j) :
    let a := middle B.m B.S i
    let b := middle B.m B.S j
    let x := B.chordPlusX i j
    let y := B.chordMinusX i j
    x ≠ 0 ∧ y ≠ 0 ∧ y-x ≠ 0 ∧
      v p (x*y) = 2*(v p ((a*b+B.D^2 : ℤ) : ℚ)-v p (B.D : ℚ)-v p ((a-b : ℤ) : ℚ)) ∧
      v p (y-x) = v p 4 + v p (B.markOrdinate i : ℚ) + v p (B.markOrdinate j : ℚ) -
        v p (B.D : ℚ) - 2*v p ((a-b : ℤ) : ℚ) := by
  have ha : 0 < middle B.m B.S i := by exact_mod_cast (show (0 : ℝ) < (middle B.m B.S i : ℝ) from B.midReal_pos i)
  have hb : 0 < middle B.m B.S j := by exact_mod_cast (show (0 : ℝ) < (middle B.m B.S j : ℝ) from B.midReal_pos j)
  have hab := sub_ne_zero.mpr (B.middle_ne hij)
  have hD := B.stepD_pos.ne'
  have hprod : middle B.m B.S i * middle B.m B.S j + B.D^2 ≠ 0 := by positivity
  have hordi (k : Fin 3) : B.markOrdinate k ≠ 0 :=
    (mul_pos (mul_pos (B.root_pos k 0) (B.root_pos k 1)) (B.root_pos k 2)).ne'
  have hfour : (4 : ℤ) ≠ 0 := by decide
  have hn := mul_ne_zero (mul_ne_zero hfour (hordi i)) (hordi j)
  have hd := mul_ne_zero hD (pow_ne_zero 2 hab)
  obtain ⟨hxy,hdiff⟩ := B.mark_chord_product_difference hij
  have hxy0 : B.chordPlusX i j * B.chordMinusX i j ≠ 0 := by
    unfold Board.chordPlusX Board.chordMinusX
    rw [hxy]
    exact pow_ne_zero _ (div_ne_zero (by exact_mod_cast hprod) (by exact_mod_cast mul_ne_zero hD hab))
  have hdiff0 : B.chordMinusX i j-B.chordPlusX i j ≠ 0 := by
    unfold Board.chordMinusX Board.chordPlusX
    rw [hdiff,Rat.divInt_eq_div]
    exact div_ne_zero (by exact_mod_cast hn) (by exact_mod_cast hd)
  refine ⟨left_ne_zero_of_mul hxy0, right_ne_zero_of_mul hxy0, hdiff0, ?_, ?_⟩
  · unfold Board.chordPlusX Board.chordMinusX
    rw [hxy, padicValRat.pow, padicValRat.div (by exact_mod_cast hprod)
      (by exact_mod_cast mul_ne_zero hD hab), val_int_mul hD hab]
    norm_num
    omega
  · unfold Board.chordPlusX Board.chordMinusX
    rw [hdiff, Rat.divInt_eq_div, padicValRat.div (by exact_mod_cast hn) (by exact_mod_cast hd),
      val_int_mul (mul_ne_zero hfour (hordi i)) (hordi j),
      val_int_mul hfour (hordi i), val_int_mul hD (pow_ne_zero 2 hab), val_int_pow]
    norm_num
    omega

private theorem val_int_add_lower [Fact p.Prime] {a b : ℤ} (hab : a+b ≠ 0) :
    min (v p (a : ℚ)) (v p (b : ℚ)) ≤ v p ((a+b : ℤ) : ℚ) := by
  push_cast
  exact padicValRat.min_le_padicValRat_add (by exact_mod_cast hab)

private theorem val_int_add_eq_left [Fact p.Prime] {a b : ℤ}
    (ha : a ≠ 0) (hb : b ≠ 0) (hab : a+b ≠ 0) (hlt : v p (a : ℚ) < v p (b : ℚ)) :
    v p ((a+b : ℤ) : ℚ) = v p (a : ℚ) := by
  push_cast
  exact padicValRat.add_eq_of_lt (by exact_mod_cast hab) (by exact_mod_cast ha) (by exact_mod_cast hb) hlt

private theorem v_two_odd [Fact p.Prime] (hp : p ≠ 2) : v p 2 = 0 := by
  have h : ¬ (p : ℤ) ∣ (2 : ℤ) := by
    intro H
    have H' : p ∣ 2 := by exact_mod_cast H
    exact hp ((Nat.prime_dvd_prime_iff_eq (Fact.out : p.Prime) Nat.prime_two).mp H')
  exact v_zero_of_not_dvd h

private theorem v_four [Fact p.Prime] : v p 4 = 2*v p 2 := by
  rw [show (4 : ℚ) = 2^2 by norm_num, padicValRat.pow]
  norm_num

private theorem v_two_two : v 2 2 = 1 := by
  let _ : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  exact_mod_cast (show v 2 ((2 : ℕ) : ℚ) = 1 by rw [padicValRat.self (by decide)])

private theorem middle_pos (B : Board) (i : Fin 3) : 0 < middle B.m B.S i := by
  exact_mod_cast (show (0 : ℝ) < (middle B.m B.S i : ℝ) from B.midReal_pos i)

private theorem ordinate_pos (B : Board) (i : Fin 3) : 0 < B.markOrdinate i :=
  mul_pos (mul_pos (B.root_pos i 0) (B.root_pos i 1)) (B.root_pos i 2)

private theorem middle_sub_center_dvd (B : Board) (i : Fin 3) {n : ℤ} (h : n ∣ B.S) :
    n ∣ middle B.m B.S i-B.m := by
  simpa [middle] using dvd_mul_of_dvd_right h (offset i)

private theorem middle_not_dvd_of_common [Fact p.Prime] (B : Board) (hB : Primitive B.m B.D B.S)
    (hD : (p : ℤ) ∣ B.D) (hS : (p : ℤ) ∣ B.S) (i : Fin 3) : ¬ (p : ℤ) ∣ middle B.m B.S i := by
  intro h
  have hm := dvd_sub h (middle_sub_center_dvd B i hS)
  rw [sub_sub_cancel] at hm
  exact (Fact.out : p.Prime).ne_one (primitive_dvd hB p hm hD hS)

private theorem v_offset_sub [Fact p.Prime] {i j : Fin 3} (hij : i ≠ j) :
    v p ((offset i-offset j : ℤ) : ℚ) = 0 ∨ v p ((offset i-offset j : ℤ) : ℚ) = v p 2 := by
  have h : offset i-offset j = 1 ∨ offset i-offset j = -1 ∨
      offset i-offset j = 2 ∨ offset i-offset j = -2 := by
    fin_cases i <;> fin_cases j <;> first | exact (hij rfl).elim | decide
  rcases h with h | h | h | h <;> simp [h]

private theorem val_middle_gap (B : Board) [Fact p.Prime] {i j : Fin 3} (hij : i ≠ j) :
    v p ((middle B.m B.S i-middle B.m B.S j : ℤ) : ℚ) =
      v p ((offset i-offset j : ℤ) : ℚ) + v p (B.S : ℚ) := by
  have ho : offset i-offset j ≠ 0 := by
    intro H
    exact (sub_ne_zero.mpr (B.middle_ne hij)) (by rw [B.middle_sub_middle,H,zero_mul])
  rw [B.middle_sub_middle,val_int_mul ho B.stepS_pos.ne']

private theorem ordinate_valuation (B : Board) (i : Fin 3) [Fact p.Prime] :
    let a := v p (middle B.m B.S i : ℚ)
    let d := v p (B.D : ℚ)
    (a < d → 2*v p (B.markOrdinate i : ℚ) = 3*a) ∧
      (d ≤ a → 3*d ≤ 2*v p (B.markOrdinate i : ℚ)) := by
  let m := middle B.m B.S i
  have hm := (middle_pos B i).ne'
  have he : B.markOrdinate i ^ 2 = m*(m^2-B.D^2) := by
    rw [show m*(m^2-B.D^2) = m^3-B.D^2*m by ring]
    exact B.mark_equation i
  have hp : m^2-B.D^2 ≠ 0 := by
    intro H
    rw [H,mul_zero] at he
    exact (pow_ne_zero _ (ordinate_pos B i).ne') he
  have hs := congrArg (fun z : ℤ => v p (z : ℚ)) he
  rw [val_int_pow,val_int_mul hm hp] at hs
  have hec : v p ((m^2-B.D^2 : ℤ) : ℚ) = v p ((m : ℚ)^2 + -((B.D : ℚ)^2)) := by
    push_cast
    rw [sub_eq_add_neg]
  rw [hec] at hs
  change 2*v p (B.markOrdinate i : ℚ) =
    v p (m : ℚ) + v p ((m : ℚ)^2 + -((B.D : ℚ)^2)) at hs
  have hdq : (B.D : ℚ) ≠ 0 := by exact_mod_cast B.stepD_pos.ne'
  have hmq : (m : ℚ) ≠ 0 := by exact_mod_cast hm
  have hx : (m : ℚ)^2 + -((B.D : ℚ)^2) ≠ 0 := by
    rw [← sub_eq_add_neg]
    exact_mod_cast hp
  constructor
  · intro hlt
    have hu := padicValRat.add_eq_of_lt (p := p) hx (pow_ne_zero 2 hmq)
      (neg_ne_zero.mpr (pow_ne_zero 2 hdq)) (by simpa using hlt)
    rw [hu, padicValRat.pow] at hs
    simp only [Nat.cast_ofNat] at hs
    change 2*v p (B.markOrdinate i : ℚ) = 3*v p (m : ℚ)
    omega
  · intro hge
    have hu := padicValRat.min_le_padicValRat_add (p := p) hx
    simp only [padicValRat.neg,padicValRat.pow,Nat.cast_ofNat] at hu
    change v p (B.D : ℚ) ≤ v p (m : ℚ) at hge
    rw [min_eq_right (by omega)] at hu
    omega

private theorem val_mid_prod_add_step_sq (B : Board) (i j : Fin 3) [Fact p.Prime] :
    let a := middle B.m B.S i
    let b := middle B.m B.S j
    let t := v p ((a*b : ℤ) : ℚ)
    let d := v p (B.D : ℚ)
    (t < 2*d → v p ((a*b+B.D^2 : ℤ) : ℚ) = t) ∧
      min t (2*d) ≤ v p ((a*b+B.D^2 : ℤ) : ℚ) := by
  let a := middle B.m B.S i
  let b := middle B.m B.S j
  have ha : 0 < a := middle_pos B i
  have hb : 0 < b := middle_pos B j
  have hsum : a*b+B.D^2 ≠ 0 := by positivity
  have hD := B.stepD_pos.ne'
  refine ⟨fun h => ?_, ?_⟩
  · apply val_int_add_eq_left (mul_ne_zero ha.ne' hb.ne') (pow_ne_zero _ hD) hsum
    rw [val_int_pow]
    exact h
  · simpa only [val_int_pow, Nat.cast_ofNat] using val_int_add_lower (p := p) hsum

/-- Propositions 4.2(a) and 4.3: at a common-step prime, the difference
of the pole orders is twice the step valuation with its dyadic correction. -/
theorem Board.chord_poleOrder_common_steps (B : Board) [Fact p.Prime]
    (hB : Primitive B.m B.D B.S) (hD : (p : ℤ) ∣ B.D) (hS : (p : ℤ) ∣ B.S)
    {i j : Fin 3} (hij : i ≠ j) :
    |poleOrder p (B.chordPlusX i j) - poleOrder p (B.chordMinusX i j)| =
      2*v p ((middle B.m B.S i-middle B.m B.S j : ℤ) : ℚ) - 2*v p 4 := by
  have hpos := v_int_pos_of_dvd (p := p) B.stepD_pos.ne' hD
  have hspos := v_int_pos_of_dvd (p := p) B.stepS_pos.ne' hS
  have hgap := val_middle_gap B (p := p) hij
  have hgap0 := v_nonneg p (offset i-offset j)
  have ht : v p 4 < v p ((middle B.m B.S i-middle B.m B.S j : ℤ) : ℚ) := by
    by_cases h : p = 2
    · subst p
      have hs := v_ge_of_pow_dvd (p := 2) B.stepS_pos.ne' (k := 3) (by
        norm_num; exact (B.modTwo hB).2.2)
      rw [v_four,v_two_two]
      omega
    · rw [v_four,v_two_odd h]
      omega
  have hmid (k : Fin 3) := v_zero_of_not_dvd (middle_not_dvd_of_common B hB hD hS k)
  have hordi (k : Fin 3) : v p (B.markOrdinate k : ℚ) = 0 := by
    have H := (ordinate_valuation B k (p := p)).1 (by rw [hmid]; exact hpos)
    rw [hmid] at H
    omega
  have hp0 : v p ((middle B.m B.S i*middle B.m B.S j : ℤ) : ℚ) = 0 := by
    rw [val_int_mul (middle_pos B i).ne' (middle_pos B j).ne',hmid,hmid,add_zero]
  have hunit := (val_mid_prod_add_step_sq B i j (p := p)).1 (by rw [hp0]; omega)
  obtain ⟨hx,hy,hd,hprod,hdiff⟩ := B.chord_valuation_data (p := p) hij
  rw [hunit,hp0] at hprod
  rw [hordi,hordi] at hdiff
  have hab := abs_poleOrder_sub_of_lt (p := p) hx hy hd (by omega)
  have hfour : 0 ≤ v p 4 := v_nonneg p 4
  rw [hab]
  omega

/-- Proposition 4.2(b): at an odd prime dividing only the first step,
the two chords have equal pole order. -/
theorem Board.chord_poleOrder_first_step_only (B : Board) [Fact p.Prime]
    (hp2 : p ≠ 2) (hD : (p : ℤ) ∣ B.D) (hS : ¬ (p : ℤ) ∣ B.S)
    {i j : Fin 3} (hij : i ≠ j) :
    poleOrder p (B.chordPlusX i j) = poleOrder p (B.chordMinusX i j) := by
  let a := middle B.m B.S i
  let b := middle B.m B.S j
  let d := v p (B.D : ℚ)
  let t := v p (a : ℚ)+v p (b : ℚ)
  have hdp : 0 < d := v_int_pos_of_dvd B.stepD_pos.ne' hD
  have hc : IsCoprime (p : ℤ) 2 := by
    apply Int.isCoprime_iff_gcd_eq_one.mpr
    change Nat.Coprime p 2
    apply (Fact.out : p.Prime).coprime_iff_not_dvd.mpr
    intro h
    exact hp2 ((Nat.prime_dvd_prime_iff_eq (Fact.out : p.Prime) Nat.prime_two).mp h)
  have hzero : v p (a : ℚ) = 0 ∨ v p (b : ℚ) = 0 := by
    by_cases ha : (p : ℤ) ∣ a
    · right
      exact v_zero_of_not_dvd (fun hb => hS (dvd_step_of_two_middles hij hc ha hb))
    · exact Or.inl (v_zero_of_not_dvd ha)
  have hgap := val_middle_gap B (p := p) hij
  have hgap0 : v p ((a-b : ℤ) : ℚ) = 0 := by
    rcases v_offset_sub (p := p) hij with H | H <;>
      rw [H,v_zero_of_not_dvd hS] at hgap
    · exact hgap
    · simpa [v_two_odd hp2] using hgap
  obtain ⟨hx,hy,hd,hprod,hdiff⟩ := B.chord_valuation_data (p := p) hij
  have hfour : v p 4 = 0 := by rw [v_four,v_two_odd hp2,mul_zero]
  rw [hgap0] at hprod hdiff
  rw [hfour] at hdiff
  have hab := val_int_mul (p := p) (middle_pos B i).ne' (middle_pos B j).ne'
  have hs := val_mid_prod_add_step_sq B i j (p := p)
  dsimp only at hs
  rw [hab] at hs
  obtain ⟨hi₁,hi₂⟩ := ordinate_valuation B i (p := p)
  obtain ⟨hj₁,hj₂⟩ := ordinate_valuation B j (p := p)
  dsimp [a,b,t,d] at *
  by_cases ht : v p (middle B.m B.S i : ℚ) + v p (middle B.m B.S j : ℚ) < v p (B.D : ℚ)
  · apply poleOrder_eq_of_le hx hy hd
    have H := hs.1 (by omega)
    have ha := v_nonneg p (middle B.m B.S i)
    have hb := v_nonneg p (middle B.m B.S j)
    have hi := hi₁ (by omega)
    have hj := hj₁ (by omega)
    rw [H] at hprod
    omega
  · have hAB : v p (B.D : ℚ) ≤ v p ((middle B.m B.S i*middle B.m B.S j+B.D^2 : ℤ) : ℚ) := by
      omega
    have hords : 3*v p (B.D : ℚ) ≤ 2*(v p (B.markOrdinate i : ℚ)+v p (B.markOrdinate j : ℚ)) := by
      rcases hzero with h | h
      · have hi := hi₁ (by omega)
        have hj := hj₂ (by omega)
        omega
      · have hi := hi₂ (by omega)
        have hj := hj₁ (by omega)
        omega
    have hsum := padicValRat.mul (p := p) hx hy
    have hc := val_pair (p := p) hx hy hd
    unfold poleOrder
    omega

/-- The factorisation of the short Weierstrass cubic used in Proposition 4.2(c). -/
def shortCubic (D a : ℤ) : ℤ := a*(a-D)*(a+D)

private theorem shortCubic_pos {D a : ℤ} (hD : 0 < D) (ha : D < a) : 0 < shortCubic D a :=
  mul_pos (mul_pos (hD.trans ha) (sub_pos.mpr ha)) (add_pos (hD.trans ha) hD)

private theorem center_cubic_pos (B : Board) : 0 < shortCubic B.D B.m :=
  shortCubic_pos B.stepD_pos (by have := B.steps_lt; have := B.stepS_pos; simp only [Board.m]; omega)

private theorem shortCubic_sub_dvd {n D a b : ℤ} (h : n ∣ a-b) : n ∣ shortCubic D a-shortCubic D b := by
  rw [show shortCubic D a-shortCubic D b = (a-b)*(a^2+a*b+b^2-D^2) by unfold shortCubic; ring]
  exact dvd_mul_of_dvd_left h _

private theorem ordinate_valuation_center (B : Board) (i : Fin 3) [Fact p.Prime]
    {k : ℕ} (hk : (p : ℤ)^k ∣ B.S) :
    let l := v p (shortCubic B.D B.m : ℚ)
    (l < k → 2*v p (B.markOrdinate i : ℚ) = l) ∧
      ((k : ℤ) ≤ l → (k : ℤ) ≤ 2*v p (B.markOrdinate i : ℚ)) := by
  let a := middle B.m B.S i
  have he : B.markOrdinate i^2 = shortCubic B.D a := by
    change (B.root i 0 * B.root i 1 * B.root i 2)^2 = _
    rw [B.mark_equation i]
    unfold shortCubic a
    ring
  have hna : shortCubic B.D a ≠ 0 := by rw [← he]; exact pow_ne_zero _ (ordinate_pos B i).ne'
  have hval := congrArg (fun z : ℤ => v p (z : ℚ)) he
  rw [val_int_pow] at hval
  simp only [Nat.cast_ofNat] at hval
  have hcong := shortCubic_sub_dvd (middle_sub_center_dvd B i hk) (D := B.D)
  constructor
  · intro h
    rw [hval]
    exact v_eq_of_sub_dvd hna (center_cubic_pos B).ne' hcong h
  · intro h
    rw [hval]
    exact v_ge_of_sub_dvd hna hcong h

private theorem mid_prod_add_step_sq_unit (B : Board) (i j : Fin 3) [Fact p.Prime]
    (hp2 : p ≠ 2) (hD : ¬ (p : ℤ) ∣ B.D) (hS : (p : ℤ) ∣ B.S)
    (hc : (p : ℤ) ∣ shortCubic B.D B.m) :
    v p ((middle B.m B.S i*middle B.m B.S j+B.D^2 : ℤ) : ℚ) = 0 := by
  apply v_zero_of_not_dvd
  intro h
  have hDc : (B.D : ZMod p) ≠ 0 := fun h0 => hD ((CharP.intCast_eq_zero_iff (ZMod p) p _).mp h0)
  have htwo : (2 : ZMod p) ≠ 0 := by
    intro H
    have H' := (ZMod.natCast_eq_zero_iff 2 p).mp (by simpa using H)
    exact hp2 ((Nat.prime_dvd_prime_iff_eq (Fact.out : p.Prime) Nat.prime_two).mp H')
  have hSc := (CharP.intCast_eq_zero_iff (ZMod p) p _).mpr hS
  have hm := (CharP.intCast_eq_zero_iff (ZMod p) p _).mpr hc
  have hb := (CharP.intCast_eq_zero_iff (ZMod p) p _).mpr h
  simp only [shortCubic,Int.cast_mul,Int.cast_add,Int.cast_sub] at hm
  have hb' : (B.m : ZMod p)^2 + (B.D : ZMod p)^2 = 0 := by
    simpa [middle,hSc,pow_two] using hb
  clear hb
  rcases mul_eq_zero.mp hm with hm | hm
  · rcases mul_eq_zero.mp hm with hm | hm
    · rw [hm,zero_pow (by decide),zero_add] at hb'
      exact (pow_ne_zero _ hDc) hb'
    · have hmd := sub_eq_zero.mp hm
      rw [hmd,← two_mul] at hb'
      exact (mul_ne_zero htwo (pow_ne_zero _ hDc)) hb'
  · have hmd := eq_neg_of_add_eq_zero_left hm
    rw [hmd,neg_sq,← two_mul] at hb'
    exact (mul_ne_zero htwo (pow_ne_zero _ hDc)) hb'

/-- Proposition 4.2(c): at an odd prime dividing only the opposite step,
the pole-order difference is twice the uncancelled order of that step. -/
theorem Board.chord_poleOrder_opposite_step_only (B : Board) [Fact p.Prime]
    (hp2 : p ≠ 2) (hD : ¬ (p : ℤ) ∣ B.D) (hS : (p : ℤ) ∣ B.S)
    {i j : Fin 3} (hij : i ≠ j) :
    |poleOrder p (B.chordPlusX i j)-poleOrder p (B.chordMinusX i j)| =
      2*max 0 (v p (B.S : ℚ) - v p (shortCubic B.D B.m : ℚ)) := by
  let s := v p (B.S : ℚ)
  let l := v p (shortCubic B.D B.m : ℚ)
  have hsp : 0 < s := v_int_pos_of_dvd B.stepS_pos.ne' hS
  have hl0 : 0 ≤ l := v_nonneg _ _
  have hgap := val_middle_gap B (p := p) hij
  have hgap0 : v p ((middle B.m B.S i-middle B.m B.S j : ℤ) : ℚ) = s := by
    rcases v_offset_sub (p := p) hij with H | H <;> rw [H] at hgap
    · simpa only [zero_add] using hgap
    · simpa only [v_two_odd hp2,zero_add] using hgap
  have hk : (padicValInt p B.S : ℤ) = s := (padicValRat.of_int (z := B.S)).symm
  obtain ⟨hi₁,hi₂⟩ := ordinate_valuation_center B i (padicValInt_dvd (p := p) B.S)
  obtain ⟨hj₁,hj₂⟩ := ordinate_valuation_center B j (padicValInt_dvd (p := p) B.S)
  rw [hk] at hi₁ hi₂ hj₁ hj₂
  obtain ⟨hx,hy,hd,hprod,hdiff⟩ := B.chord_valuation_data (p := p) hij
  have hfour : v p 4 = 0 := by rw [v_four,v_two_odd hp2,mul_zero]
  rw [hgap0, v_zero_of_not_dvd hD] at hprod hdiff
  rw [hfour] at hdiff
  change _ = 2*max 0 (s-l)
  by_cases hlt : l < s
  · have hi := hi₁ hlt
    have hj := hj₁ hlt
    by_cases hz : l = 0
    · have hnonneg := v_nonneg p (middle B.m B.S i*middle B.m B.S j+B.D^2)
      have H := abs_poleOrder_sub_of_lt (p := p) hx hy hd (by omega)
      rw [H]
      omega
    · have hcd : (p : ℤ) ∣ shortCubic B.D B.m := by
        by_contra hn
        exact hz (v_zero_of_not_dvd hn)
      have hu := mid_prod_add_step_sq_unit B i j hp2 hD hS hcd
      rw [hu] at hprod
      have H := abs_poleOrder_sub_of_lt (p := p) hx hy hd (by omega)
      rw [H]
      omega
  · have hi := hi₂ (le_of_not_gt hlt)
    have hj := hj₂ (le_of_not_gt hlt)
    have hcd : (p : ℤ) ∣ shortCubic B.D B.m := by
      by_contra hn
      have h := v_zero_of_not_dvd hn
      omega
    have hu := mid_prod_add_step_sq_unit B i j hp2 hD hS hcd
    rw [hu] at hprod
    have H := poleOrder_eq_of_le (p := p) hx hy hd (by omega)
    rw [H, sub_self, abs_zero]
    omega

private theorem val_int_gcd [Fact p.Prime] {a b : ℤ} (ha : a ≠ 0) (hb : b ≠ 0) :
    v p (Int.gcd a b : ℚ) = min (v p (a : ℚ)) (v p (b : ℚ)) := by
  rw [padicValRat.of_nat, padicValRat.of_int (z := a), padicValRat.of_int (z := b)]
  change (padicValNat p (a.natAbs.gcd b.natAbs) : ℤ) =
    min (padicValNat p a.natAbs : ℤ) (padicValNat p b.natAbs : ℤ)
  simp only [← Nat.factorization_def _ (Fact.out : p.Prime),
    Nat.factorization_gcd (Int.natAbs_ne_zero.mpr ha) (Int.natAbs_ne_zero.mpr hb), Finsupp.inf_apply]
  exact_mod_cast rfl

private theorem val_int_prod [Fact p.Prime] {ι : Type*} (s : Finset ι) (f : ι → ℤ)
    (hf : ∀ i ∈ s, f i ≠ 0) : v p ((∏ i ∈ s, f i : ℤ) : ℚ) = ∑ i ∈ s, v p (f i : ℚ) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    have h₁ := hf i (Finset.mem_insert_self i s)
    have h₂ : ∀ j ∈ s, f j ≠ 0 := fun j hj => hf j (Finset.mem_insert_of_mem hj)
    rw [Finset.prod_insert hi, Finset.sum_insert hi, val_int_mul h₁ (Finset.prod_ne_zero_iff.mpr h₂), ih h₂]

/-- Lemma 3.5(1): the common denominator has the positive part of the
step valuation minus the valuation of the product of the middle entries. -/
theorem Board.commonDenominator_valuation (B : Board) [Fact p.Prime] (hB : Primitive B.m B.D B.S) :
    v p (B.commonDenominator : ℚ) =
      max 0 (v p (B.D : ℚ) - v p ((∏ i : Fin 3, middle B.m B.S i : ℤ) : ℚ)) := by
  let g (i : Fin 3) : ℤ := content B.m B.D B.S i
  let G := ∏ i : Fin 3, g i
  let m (i : Fin 3) : ℤ := middle B.m B.S i
  have hg (i : Fin 3) : g i ≠ 0 := by
    change (↑(Int.gcd (m i) B.D) : ℤ) ≠ 0
    exact_mod_cast (Int.gcd_pos_iff.mpr (Or.inr B.stepD_pos.ne')).ne'
  have he : B.commonDenominator * G = B.D := B.commonDenominator_mul_contents hB
  have hk : B.commonDenominator ≠ 0 := left_ne_zero_of_mul (he ▸ B.stepD_pos.ne')
  have hG : G ≠ 0 := Finset.prod_ne_zero_iff.mpr fun i _ => hg i
  have hv := congrArg (fun z : ℤ => v p (z : ℚ)) he
  change v p ((B.commonDenominator * G : ℤ) : ℚ) = _ at hv
  rw [val_int_mul hk hG] at hv
  have hvG : v p (G : ℚ) = ∑ i : Fin 3, v p (g i : ℚ) :=
    val_int_prod _ g (fun i _ => hg i)
  have hvM : v p ((∏ i : Fin 3, m i : ℤ) : ℚ) = ∑ i : Fin 3, v p (m i : ℚ) :=
    val_int_prod _ m (fun i _ => (middle_pos B i).ne')
  have hmin (i : Fin 3) : v p (g i : ℚ) = min (v p (m i : ℚ)) (v p (B.D : ℚ)) := by
    exact val_int_gcd (middle_pos B i).ne' B.stepD_pos.ne'
  have ⟨hodd,_,heS⟩ := B.modTwo hB
  have hS : Even B.S := even_iff_two_dvd.mpr ((by decide : (2 : ℤ) ∣ 8).trans heS)
  have hc (i j : Fin 3) (hne : i ≠ j) : min (v p (g i : ℚ)) (v p (g j : ℚ)) = 0 := by
    have H := val_int_gcd (p := p) (hg i) (hg j)
    have hgg : Int.gcd (g i) (g j) = 1 :=
      (contents_pairwise hB (show Odd B.m from hodd.pow) hS hne).gcd_eq_one
    rw [hgg, Nat.cast_one, padicValRat.one] at H
    exact H.symm
  have hsum : (∑ i : Fin 3, v p (g i : ℚ)) = min (∑ i : Fin 3, v p (m i : ℚ)) (v p (B.D : ℚ)) := by
    simp only [Fin.sum_univ_three]
    have h0 := hmin 0
    have h1 := hmin 1
    have h2 := hmin 2
    have h01 := hc 0 1 (by decide)
    have h02 := hc 0 2 (by decide)
    have h12 := hc 1 2 (by decide)
    have hd := v_nonneg p B.D
    have hm0 := v_nonneg p (m 0)
    have hm1 := v_nonneg p (m 1)
    have hm2 := v_nonneg p (m 2)
    omega
  change _ = max 0 (v p (B.D : ℚ) - v p ((∏ i : Fin 3, m i : ℤ) : ℚ))
  rw [hvG,hsum] at hv
  rw [hvM]
  omega

private theorem opposite_middle_product (B : Board) :
    (∏ i : Fin 3, middle B.transpose.m B.transpose.S i) = shortCubic B.D B.m := by
  rw [Fin.prod_univ_three]
  norm_num [shortCubic,Board.transpose,Board.m,middle,offset] <;> ring <;> simp

private theorem opposite_commonDenominator_valuation (B : Board) [Fact p.Prime]
    (hB : Primitive B.m B.D B.S) :
    v p (B.transpose.commonDenominator : ℚ) =
      max 0 (v p (B.S : ℚ) - v p (shortCubic B.D B.m : ℚ)) := by
  rw [B.transpose.commonDenominator_valuation (B.primitive_transpose hB), opposite_middle_product]
  rfl

private theorem v_two_iff [Fact p.Prime] : v p 2 = if p = 2 then 1 else 0 := by
  split_ifs with h
  · subst p; exact v_two_two
  · exact v_two_odd h

/-- Propositions 4.2 and 4.3: primewise finite coupling, with the exact
correction for equal or adjacent dyadic index gaps. -/
theorem Board.chord_poleOrder_difference (B : Board) {p : ℕ} [Fact p.Prime]
    (hB : Primitive B.m B.D B.S) {i j : Fin 3} (hij : i ≠ j) :
    |poleOrder p (B.chordPlusX i j)-poleOrder p (B.chordMinusX i j)| =
      2 * v p (B.transpose.commonDenominator : ℚ) -
        if p = 2 then 4 - 2*v p ((offset i-offset j : ℤ) : ℚ) else 0 := by
  have hK := opposite_commonDenominator_valuation B (p := p) hB
  by_cases hs : (p : ℤ) ∣ B.S
  · by_cases hd : (p : ℤ) ∣ B.D
    · have hmid (k : Fin 3) := v_zero_of_not_dvd
        (middle_not_dvd_of_common B.transpose (B.primitive_transpose hB) hs hd k)
      have hs0 := v_nonneg p B.S
      have hm : v p (shortCubic B.D B.m : ℚ) = 0 := by
        have H := val_int_prod (p := p) Finset.univ (fun i : Fin 3 => middle B.transpose.m B.transpose.S i)
          (fun i _ => (middle_pos B.transpose i).ne')
        rw [opposite_middle_product] at H
        simpa only [hmid,Finset.sum_const_zero] using H
      rw [hm,sub_zero,max_eq_right hs0] at hK
      rw [B.chord_poleOrder_common_steps hB hd hs hij,hK,val_middle_gap B hij,v_four,v_two_iff]
      split_ifs with hp2
      · omega
      · rw [show v p ((offset i-offset j : ℤ) : ℚ) = 0 by
            rcases v_offset_sub (p := p) hij with h | h
            · exact h
            · simpa only [v_two_odd hp2] using h]
        omega
    · have hp2 : p ≠ 2 := by
        intro H; subst p
        exact hd ((by decide : (2 : ℤ) ∣ 8).trans (B.modTwo hB).2.1)
      rw [B.chord_poleOrder_opposite_step_only hp2 hd hs hij,hK,if_neg hp2,sub_zero]
  · have hp2 : p ≠ 2 := by
      intro H; subst p
      exact hs ((by decide : (2 : ℤ) ∣ 8).trans (B.modTwo hB).2.2)
    rw [v_zero_of_not_dvd hs] at hK
    have hnonneg := v_nonneg p (shortCubic B.D B.m)
    rw [show max 0 (0-v p (shortCubic B.D B.m : ℚ)) = 0 by omega] at hK
    rw [hK,if_neg hp2]
    by_cases hd : (p : ℤ) ∣ B.D
    · rw [B.chord_poleOrder_first_step_only hp2 hd hs hij, sub_self,abs_zero]
      norm_num
    · have hgap := val_middle_gap B (p := p) hij
      have hgap0 : v p ((middle B.m B.S i-middle B.m B.S j : ℤ) : ℚ) = 0 := by
        rcases v_offset_sub (p := p) hij with H | H
        · simpa only [H,v_zero_of_not_dvd hs,add_zero] using hgap
        · simpa only [H,v_two_odd hp2,v_zero_of_not_dvd hs,add_zero] using hgap
      obtain ⟨hx,hy,hdif,hp,hm⟩ := B.chord_valuation_data (p := p) hij
      rw [hgap0, v_zero_of_not_dvd hd] at hp hm
      have hsum := padicValRat.mul (p := p) hx hy
      have hc := val_pair (p := p) hx hy hdif
      have hpos := v_nonneg p (middle B.m B.S i*middle B.m B.S j+B.D^2)
      have hu := v_nonneg p (B.markOrdinate i)
      have hw := v_nonneg p (B.markOrdinate j)
      rw [v_four,v_two_odd hp2] at hm
      have hnx : 0 ≤ v p (B.chordPlusX i j) := by omega
      have hny : 0 ≤ v p (B.chordMinusX i j) := by omega
      simp only [poleOrder,max_eq_left (neg_nonpos.mpr hnx),max_eq_left (neg_nonpos.mpr hny),
        sub_self,abs_zero,mul_zero,sub_zero]

/-- Corollary 4.4, primewise: an odd prime has no saving and 2 saves at least
one unit of the depth, or two units of the pole order. -/
theorem Board.chord_poleOrder_difference_le (B : Board) {p : ℕ} [Fact p.Prime]
    (hB : Primitive B.m B.D B.S) {i j : Fin 3} (hij : i ≠ j) :
    |poleOrder p (B.chordPlusX i j)-poleOrder p (B.chordMinusX i j)| ≤
      2 * v p (B.transpose.commonDenominator : ℚ) - (if p = 2 then 2 else 0) := by
  rw [B.chord_poleOrder_difference hB hij]
  split_ifs with hp
  · subst p
    rcases v_offset_sub (p := 2) hij with h | h
    · rw [h]; omega
    · rw [h,v_two_two]; omega
  · exact le_rfl

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.Board.chord_valuation_data
#print axioms EffectiveHeights.Squares22.abs_poleOrder_sub_of_lt
#print axioms EffectiveHeights.Squares22.poleOrder_eq_of_le

#print axioms EffectiveHeights.Squares22.Board.chord_poleOrder_common_steps
#print axioms EffectiveHeights.Squares22.Board.chord_poleOrder_first_step_only

#print axioms EffectiveHeights.Squares22.Board.chord_poleOrder_opposite_step_only

#print axioms EffectiveHeights.Squares22.Board.commonDenominator_valuation
#print axioms EffectiveHeights.Squares22.Board.chord_poleOrder_difference
