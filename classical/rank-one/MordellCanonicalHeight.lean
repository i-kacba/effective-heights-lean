import RationalDuplicationHeight
import HeightFloor
import MordellSmallOrders
import QuadraticHeight
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.SpecificLimits.Normed

/-! From the usual canonical-height limit to the normalized comparison and
finite rational height floor used by the rank-one classification. -/

namespace EffectiveHeights.RankOne

open Filter WeierstrassCurve.Affine
open scoped Topology

/-- The half-abscissa Néron–Tate limit on the raw short Weierstrass model. -/
def CanonicalHeightLimit {k : ℚ} (P : MordellPoint k) (g : ℝ) : Prop :=
  Tendsto (fun n : ℕ => Real.log (rationalHeight (pointAbscissa (((2 : ℕ)^n) • P))) /
    (2*(4 : ℝ)^n)) atTop (𝓝 g)

def mordellW {k : ℚ} (P : MordellPoint k) : ℚ := pointAbscissa P ^ 3 / (4*k)

def mordellWDuplication (w : ℚ) : ℚ := w*(w-2)^3 / (4*w+1)^3

theorem mordellW_rescale (x k s : ℚ) (hs : s ≠ 0) :
    (s^2*x)^3/(4*(s^6*k)) = x^3/(4*k) := by
  by_cases hk : k = 0
  · simp [hk]
  · field_simp [hs,hk]

private theorem mordell_nsmul_nontorsion {k : ℚ} {P : MordellPoint k}
    (hP : ¬ IsTorsion P) {m : ℕ} (hm : 0 < m) : ¬ IsTorsion (m • P) := by
  rintro ⟨n,hn,h⟩
  exact hP ⟨n*m,Nat.mul_pos hn hm,by rwa [← smul_smul]⟩

private theorem mordellW_nonpole {k : ℚ} (hk : k ≠ 0) {P : MordellPoint k}
    (hP : ¬ IsTorsion P) : 4*mordellW P+1 ≠ 0 := by
  cases P with
  | zero => norm_num [mordellW,pointAbscissa]
  | some x y h =>
    have hy : y ≠ 0 := fun hy => hP ⟨2,by decide,(mordell_two_nsmul_iff h).mpr hy⟩
    have he := mordell_affine_equation h
    have H : 4*mordellW (Point.some x y h)+1 = y^2/k := by
      change 4*(x^3/(4*k))+1 = y^2/k
      rw [he]
      field_simp [hk]
    rw [H]
    exact div_ne_zero (pow_ne_zero _ hy) hk

theorem mordellW_duplicate {k : ℚ} (hk : k ≠ 0) {P : MordellPoint k}
    (hP : ¬ IsTorsion P) : mordellW ((2 : ℕ) • P) = mordellWDuplication (mordellW P) := by
  cases P with
  | zero => exact (hP ⟨1,by decide,by simp [← Point.zero_def]⟩).elim
  | some x y h =>
    have hy : y ≠ 0 := fun hy => hP ⟨2,by decide,(mordell_two_nsmul_iff h).mpr hy⟩
    have hden : x^3+k ≠ 0 := by rw [← mordell_affine_equation h]; exact pow_ne_zero _ hy
    rw [mordellW,mordell_double_x h hy]
    change (x*(x^3-8*k)/(4*(x^3+k)))^3/(4*k) = mordellWDuplication (x^3/(4*k))
    unfold mordellWDuplication
    rw [show 4*(x^3/(4*k))+1 = (x^3+k)/k by field_simp [hk]]
    field_simp [hk,hden]
    ring

private theorem mordellW_avoids {k : ℚ} (hk : k ≠ 0) {P : MordellPoint k}
    (hP : ¬ IsTorsion P) : mordellW P ≠ 0 ∧ mordellW P ≠ -1 ∧ mordellW P ≠ 2 ∧
      mordellW P ≠ -1/4 := by
  have hz (Q : MordellPoint k) (hQ : ¬ IsTorsion Q) : mordellW Q ≠ 0 := by
    cases Q with
    | zero => exact (hQ ⟨1,by decide,by simp [← Point.zero_def]⟩).elim
    | some x y h =>
      have hy : y ≠ 0 := fun hy => hQ ⟨2,by decide,(mordell_two_nsmul_iff h).mpr hy⟩
      intro H
      change x^3/(4*k)=0 at H
      have hx := (div_eq_zero_iff.mp H).resolve_right (mul_ne_zero (by norm_num) hk)
      exact hQ ⟨3,by decide,(mordell_three_nsmul_iff h).mpr ⟨hy,Or.inl (by simpa using hx)⟩⟩
  refine ⟨hz P hP,?_,?_,?_⟩
  · cases P with
    | zero => norm_num [mordellW,pointAbscissa]
    | some x y h =>
      have hy : y ≠ 0 := fun hy => hP ⟨2,by decide,(mordell_two_nsmul_iff h).mpr hy⟩
      intro H
      change x^3/(4*k) = -1 at H
      have hx := (div_eq_iff (mul_ne_zero (by norm_num) hk)).mp H
      exact hP ⟨3,by decide,(mordell_three_nsmul_iff h).mpr ⟨hy,Or.inr (by linarith only [hx])⟩⟩
  · intro H
    have H' := hz ((2 : ℕ) • P) (mordell_nsmul_nontorsion hP (by decide))
    rw [mordellW_duplicate hk hP,H] at H'
    exact H' (by norm_num [mordellWDuplication])
  · intro H
    exact mordellW_nonpole hk hP (by rw [H]; norm_num)

private theorem fraction_duplication (a b : ℤ) (hb : b ≠ 0) (hv : 4*a+b ≠ 0) :
    mordellWDuplication ((a : ℚ)/b) =
      ((a*(a-2*b)^3 : ℤ) : ℚ)/((b*(4*a+b)^3 : ℤ) : ℚ) := by
  have hd : (b : ℚ) ≠ 0 := by exact_mod_cast hb
  have hd' : 4*(a : ℚ)+(b : ℚ) ≠ 0 := by exact_mod_cast hv
  unfold mordellWDuplication
  rw [show (a : ℚ)/b-2 = (a-2*b)/b by field_simp,
      show 4*((a : ℚ)/b)+1 = (4*a+b)/b by field_simp]
  push_cast
  field_simp [hd,hd']

private theorem fraction_nonpole (a b : ℤ) (hb : b ≠ 0) (h : 4*((a : ℚ)/b)+1 ≠ 0) :
    4*a+b ≠ 0 := by
  intro H
  have hb' : (b : ℚ) ≠ 0 := by exact_mod_cast hb
  have H' : (4*(a : ℚ)+b) = 0 := by exact_mod_cast H
  apply h
  rw [show 4*((a : ℚ)/b)+1 = (4*a+b)/b by field_simp,H',zero_div]

private theorem mordellW_height_step {k : ℚ} (hk : k ≠ 0) {P : MordellPoint k}
    (hP : ¬ IsTorsion P) : rationalHeight (mordellW P)^4 ≤
      18^3*rationalHeight (mordellW ((2 : ℕ) • P)) := by
  let w := mordellW P
  let a := w.num
  let b : ℤ := w.den
  have hb : 0 < b := Int.natCast_pos.mpr w.den_pos
  have hrep : ((a : ℚ)/b) = w := Rat.num_div_den w
  have hv := fraction_nonpole a b hb.ne' (by rw [hrep]; exact mordellW_nonpole hk hP)
  have hg : a.gcd b = 1 := w.reduced
  have H := rationalHeight_mordell_duplication a b hb hg hv
  rw [← fraction_duplication a b hb.ne' hv,hrep,← mordellW_duplicate hk hP] at H
  exact H

private theorem mordellW_floor_step (p : Floor.FractionCoords) (hb : p.2 ≠ 0)
    (hp : 4*((p.1 : ℚ)/p.2)+1 ≠ 0) :
    let q := Floor.duplicate p
    q.1.gcd q.2=1 ∧ q.2 ≠ 0 ∧ (q.1 : ℚ)/q.2 = mordellWDuplication ((p.1 : ℚ)/p.2) := by
  obtain ⟨a,b⟩ := p
  let A := a*(a-2*b)^3
  let B := b*(4*a+b)^3
  let g : ℤ := A.gcd B
  have hv := fraction_nonpole a b hb hp
  have hB : B ≠ 0 := mul_ne_zero hb (pow_ne_zero _ hv)
  have hg := Int.gcd_pos_of_ne_zero_right A hB
  change (A/g).gcd (B/g)=1 ∧ B/g ≠ 0 ∧ ((A/g : ℤ) : ℚ)/(B/g : ℤ) = _
  refine ⟨Int.gcd_ediv_gcd_ediv_gcd hg,Int.ediv_gcd_ne_zero_if_ne_zero_right A hB,?_⟩
  have hg' : g ≠ 0 := Int.ofNat_ne_zero.mpr hg.ne'
  rw [fraction_duplication a b hb hv,← Rat.divInt_eq_div,← Rat.divInt_eq_div]
  rw [← Rat.divInt_mul_right hg',Int.ediv_mul_cancel (Int.gcd_dvd_left A B),
    Int.ediv_mul_cancel (Int.gcd_dvd_right A B)]

private theorem doubling_multiple_succ {k : ℚ} (P : MordellPoint k) (n : ℕ) :
    ((2 : ℕ)^(n+1)) • P = (2 : ℕ) • (((2 : ℕ)^n) • P) := by
  rw [pow_succ',smul_smul]

private theorem mordellW_floor_iterate {k : ℚ} (hk : k ≠ 0) {P : MordellPoint k}
    (hP : ¬ IsTorsion P) (n : ℕ) :
    let w := mordellW P
    let q := (Floor.duplicate^[n]) (w.num,(w.den : ℤ))
    q.1.gcd q.2 = 1 ∧ q.2 ≠ 0 ∧ (q.1 : ℚ)/q.2 = mordellW (((2 : ℕ)^n) • P) := by
  induction n with
  | zero =>
    simp only [Function.iterate_zero,id_eq,pow_zero,one_nsmul]
    exact ⟨(mordellW P).reduced,by exact_mod_cast (mordellW P).den_ne_zero,Rat.num_div_den _⟩
  | succ n ih =>
    dsimp only at ih ⊢
    rw [Function.iterate_succ_apply',doubling_multiple_succ]
    rcases ih with ⟨_,hb,hq⟩
    have hn := mordell_nsmul_nontorsion hP (m := (2 : ℕ)^n) (by positivity)
    have h := mordellW_floor_step _ hb (by rw [hq]; exact mordellW_nonpole hk hn)
    rw [hq,← mordellW_duplicate hk hn] at h
    exact h

/-- The normalized rational height comparison follows from the usual limit. -/
theorem mordellW_height_comparison {k : ℚ} (hk : k ≠ 0) {P : MordellPoint k}
    (hP : ¬ IsTorsion P) {g : ℝ} (hlim : CanonicalHeightLimit P g) :
    (rationalHeight (mordellW P) : ℝ) ≤ 18*Real.exp (6*g) := by
  let x (n : ℕ) := pointAbscissa (((2 : ℕ)^n) • P)
  let W (n : ℕ) := mordellW (((2 : ℕ)^n) • P)
  let H (q : ℚ) := Real.log (rationalHeight q)
  let c : ℚ := (4*k)⁻¹
  have hpos (q : ℚ) : 0 < (rationalHeight q : ℝ) := by exact_mod_cast rationalHeight_pos q
  have hlog (n : ℕ) : 4*H (W n) ≤ 3*Real.log 18+H (W (n+1)) := by
    have hn := mordell_nsmul_nontorsion hP (m := (2 : ℕ)^n) (by positivity)
    have hs := mordellW_height_step hk hn
    rw [← doubling_multiple_succ] at hs
    have H' : (rationalHeight (W n) : ℝ)^4 ≤ (18 : ℝ)^3*rationalHeight (W (n+1)) := by exact_mod_cast hs
    have H'' := Real.log_le_log (pow_pos (hpos (W n)) 4) H'
    rw [Real.log_pow,Real.log_mul (by norm_num) (hpos _).ne',Real.log_pow] at H''
    exact H''
  have htelescope (n : ℕ) : (4 : ℝ)^n * (H (mordellW P) - Real.log 18) ≤ H (W n)-Real.log 18 := by
    induction n with
    | zero => simp [W]
    | succ n ih =>
      rw [pow_succ]
      have H' := hlog n
      linarith only [show _ ≤ _ from mul_le_mul_of_nonneg_left ih (by norm_num : (0 : ℝ) ≤ 4),H',
        show (4 : ℝ)^n*4*(H (mordellW P)-Real.log 18) =
          4*((4 : ℝ)^n*(H (mordellW P)-Real.log 18)) by ring]
  have hupper (n : ℕ) : H (W n) ≤ 3*H (x n)+H c := by
    have hw : W n = (x n)^3*c := by dsimp [W,x,c,mordellW]; rw [div_eq_mul_inv]
    have h' : (rationalHeight (W n) : ℝ) ≤ (rationalHeight (x n) : ℝ)^3*rationalHeight c := by
      rw [hw]
      have Hn := rationalHeight_mul_le ((x n)^(3 : ℕ)) c
      rw [rationalHeight_pow] at Hn
      exact_mod_cast Hn
    have h'' := Real.log_le_log (hpos _) h'
    rwa [Real.log_mul (pow_ne_zero _ (hpos _).ne') (hpos _).ne',Real.log_pow] at h''
  have hzero : Tendsto (fun n : ℕ => H c/(4 : ℝ)^n) atTop (𝓝 0) := by
    have H' := (tendsto_pow_atTop_nhds_zero_of_abs_lt_one (r := (1/4 : ℝ)) (by norm_num)).const_mul (H c)
    simpa [div_eq_mul_inv,inv_pow] using H'
  have hlimit : Tendsto (fun n : ℕ => 6*(H (x n)/(2*(4 : ℝ)^n))+H c/(4 : ℝ)^n) atTop (𝓝 (6*g)) := by
    have HL : Tendsto (fun n : ℕ => H (x n)/(2*(4 : ℝ)^n)) atTop (𝓝 g) := hlim
    simpa using (HL.const_mul 6).add hzero
  have H' : H (mordellW P) - Real.log 18 ≤ 6*g := by
    apply ge_of_tendsto' hlimit
    intro n
    have hn : (0 : ℝ) < (4 : ℝ)^n := by positivity
    have hu := hupper n
    have ht := htelescope n
    have hl := Real.log_nonneg (show (1 : ℝ) ≤ 18 by norm_num)
    have HH : H (mordellW P)-Real.log 18 ≤ (3*H (x n)+H c)/(4 : ℝ)^n := by
      apply (le_div_iff₀ hn).mpr
      rw [mul_comm]
      linarith only [hu,ht,hl]
    calc
      _ ≤ (3*H (x n)+H c)/(4 : ℝ)^n := HH
      _ = 6*(H (x n)/(2*(4 : ℝ)^n))+H c/(4 : ℝ)^n := by ring
  have HE : Real.exp (H (mordellW P)) ≤ Real.exp (Real.log 18+6*g) :=
    Real.exp_le_exp.mpr (by linarith only [H'])
  change Real.exp (Real.log (rationalHeight (mordellW P) : ℝ)) ≤ _ at HE
  rwa [Real.exp_add,Real.exp_log (hpos (mordellW P)),Real.exp_log (show (0 : ℝ) < 18 by norm_num)] at HE

/-- The published limit normalization and the rational duplication certificate
supply the uniform floor on every smooth rational short Mordell model. -/
theorem mordell_height_floor {k : ℚ} (hk : k ≠ 0) (q : QuadraticMap ℤ (MordellPoint k) ℝ)
    (hlim : ∀ P, ¬ IsTorsion P → CanonicalHeightLimit P (q P))
    {P : MordellPoint k} (hP : ¬ IsTorsion P) : (37/500 : ℝ) < q P := by
  by_contra! hsmall
  let w := mordellW P
  have hzero := mordellW_height_comparison hk hP (hlim P hP)
  have hExp : Real.exp (111/250) ≤ (8/5 : ℝ) := by
    apply (Real.exp_bound' (x := 111/250) (by norm_num) (by norm_num) (n := 8) (by decide)).trans
    norm_num [Finset.sum_range_succ,Nat.factorial]
  have hsmall' : Real.exp (6*q P) ≤ 8/5 :=
    (Real.exp_le_exp.mpr (by linarith only [hsmall])).trans hExp
  have hwlt : (rationalHeight w : ℝ) < 29 := by
    change (rationalHeight w : ℝ) ≤ _ at hzero
    linarith only [hzero,hsmall']
  have hwsmall : rationalHeight w ≤ 28 := by exact Nat.lt_succ_iff.mp (by exact_mod_cast hwlt)
  have hnum := (le_max_left w.num.natAbs w.den).trans hwsmall
  have hden := (le_max_right w.num.natAbs w.den).trans hwsmall
  have havo := mordellW_avoids hk hP
  have hwreg : (w.num,(w.den : ℤ)) ∉ ([(0,1),(-1,1),(2,1),(-1,4)] : List Floor.FractionCoords) := by
    have aux {a b : ℤ} (h : (w.num,(w.den : ℤ)) = (a,b)) : w = (a : ℚ)/b := by
      simpa [Rat.num_div_den] using congrArg (fun p : Floor.FractionCoords => (p.1 : ℚ)/p.2) h
    simp only [List.mem_cons,List.not_mem_nil,or_false]
    rintro (h | h | h | h)
    · exact havo.1 (by simpa using aux h)
    · exact havo.2.1 (by simpa using aux h)
    · exact havo.2.2.1 (by simpa using aux h)
    · exact havo.2.2.2 (by simpa using aux h)
  have Hfloor := Floor.finite_height_floor (a := w.num) (b := w.den) (by omega) (by omega)
    (by exact_mod_cast w.den_pos) (by exact_mod_cast hden) w.reduced hwreg
  let Q : MordellPoint k := ((2 : ℕ)^5) • P
  have hQ : ¬ IsTorsion Q := mordell_nsmul_nontorsion hP (by decide)
  let ab := (Floor.duplicate^[5]) (w.num,(w.den : ℤ))
  have hpair : ab.1.gcd ab.2 = 1 ∧ ab.2 ≠ 0 ∧ (ab.1 : ℚ)/ab.2 = mordellW Q :=
    mordellW_floor_iterate hk hP 5
  have hq := rationalHeight_div_int ab.1 ab.2 hpair.2.1
  rw [hpair.1,one_mul,hpair.2.2] at hq
  change 2^666 ≤ max ab.1.natAbs ab.2.natAbs at Hfloor
  rw [← hq] at Hfloor
  have hbig := mordellW_height_comparison hk hQ (hlim Q hQ)
  have qQ : q Q = 4^5*q P := by
    have H := q.map_smul ((2 : ℕ)^5 : ℤ) P
    norm_num [Q,zsmul_eq_mul] at H ⊢
    exact H
  rw [qQ] at hbig
  have h' : (2 : ℝ)^666 ≤ 18*Real.exp (6*(4^5*q P)) :=
    (show (2 : ℝ)^666 ≤ (rationalHeight (mordellW Q) : ℝ) by exact_mod_cast Hfloor).trans hbig
  have hlog := Real.log_le_log (by positivity) h'
  rw [Real.log_pow,Real.log_mul (by norm_num) (Real.exp_ne_zero _),Real.log_exp] at hlog
  have hlog18 : Real.log 18 ≤ 5*Real.log 2 := calc
    Real.log 18 ≤ Real.log ((2 : ℝ)^5) := Real.log_le_log (by norm_num) (by norm_num)
    _ = _ := by rw [Real.log_pow]; norm_num
  norm_num at hlog hlog18 hsmall
  linarith only [hlog,hlog18,hsmall,Real.log_two_gt_d9]

#print axioms mordellW_rescale
#print axioms mordellW_duplicate
#print axioms mordellW_height_comparison
#print axioms mordell_height_floor

end EffectiveHeights.RankOne
