module

public import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Data.Int.GCD
import Mathlib.Data.Set.Finite.Lemmas
import Mathlib.Order.Interval.Finset.Defs
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

@[expose] public noncomputable section

namespace EffectiveHeights.Squares22

/-- The Gram coefficients of a positive definite real form in an integral
basis of a rank-two lattice. Lengths in the estimates are squared lengths. -/
structure BinaryLatticeForm where
  a : ℝ
  b : ℝ
  c : ℝ
  a_pos : 0 < a
  det_pos : 0 < a*c - b^2

namespace BinaryLatticeForm

def det (Q : BinaryLatticeForm) : ℝ := Q.a*Q.c-Q.b^2

def pair (Q : BinaryLatticeForm) (x y : ℤ × ℤ) : ℝ :=
  Q.a*x.1*y.1 + Q.b*((x.1 : ℝ)*y.2 + (x.2 : ℝ)*y.1) + Q.c*x.2*y.2

def sqLength (Q : BinaryLatticeForm) (x : ℤ × ℤ) : ℝ := Q.pair x x

def minor (x y : ℤ × ℤ) : ℤ := x.1*y.2 - x.2*y.1

private theorem c_pos (Q : BinaryLatticeForm) : 0 < Q.c := by
  have h : 0 < Q.a * Q.c := by nlinarith [Q.det_pos, sq_nonneg Q.b]
  exact pos_of_mul_pos_right h Q.a_pos.le

private theorem complete_a (Q : BinaryLatticeForm) (x : ℤ × ℤ) :
    Q.a * Q.sqLength x = (Q.a*x.1+Q.b*x.2)^2 + Q.det*(x.2 : ℝ)^2 := by
  unfold sqLength pair det; ring

private theorem complete_c (Q : BinaryLatticeForm) (x : ℤ × ℤ) :
    Q.c * Q.sqLength x = (Q.c*x.2+Q.b*x.1)^2 + Q.det*(x.1 : ℝ)^2 := by
  unfold sqLength pair det; ring

theorem sqLength_pos (Q : BinaryLatticeForm) {x : ℤ × ℤ} (hx : x ≠ 0) :
    0 < Q.sqLength x := by
  have hdet : 0 < Q.det := Q.det_pos
  have hr : 0 < Q.a * Q.sqLength x := by
    rw [Q.complete_a]
    by_cases h : x.2 = 0
    · have h' : x.1 ≠ 0 := by intro hf; exact hx (Prod.ext hf h)
      have hR : (x.1 : ℝ) ≠ 0 := by exact_mod_cast h'
      simpa [h] using sq_pos_of_ne_zero (mul_ne_zero Q.a_pos.ne' hR)
    · exact add_pos_of_nonneg_of_pos (sq_nonneg _) (mul_pos hdet (sq_pos_of_ne_zero
        (by exact_mod_cast h)))
  exact pos_of_mul_pos_right hr Q.a_pos.le

private theorem exists_shortest (Q : BinaryLatticeForm) :
    ∃ x : ℤ × ℤ, x ≠ 0 ∧ ∀ y ≠ 0, Q.sqLength x ≤ Q.sqLength y := by
  let e : ℤ × ℤ := (1,0)
  let m := Q.sqLength e
  let s := {x : ℤ × ℤ | x ≠ 0 ∧ Q.sqLength x ≤ m}
  let A : ℤ := ⌈Real.sqrt (Q.c*m/Q.det)⌉
  let B : ℤ := ⌈Real.sqrt (Q.a*m/Q.det)⌉
  have hd : 0 < Q.det := Q.det_pos
  have hfin : s.Finite := by
    refine ((Set.finite_Icc (a := -A) (b := A)).prod
        (Set.finite_Icc (a := -B) (b := B))).subset ?_
    intro x hx
    have h₁ : (x.1 : ℝ)^2 ≤ Q.c*m/Q.det := by
      apply (le_div_iff₀ hd).mpr
      have hc := mul_le_mul_of_nonneg_left hx.2 Q.c_pos.le
      nlinarith only [hc, Q.complete_c x, sq_nonneg (Q.c*x.2+Q.b*x.1)]
    have h₂ : (x.2 : ℝ)^2 ≤ Q.a*m/Q.det := by
      apply (le_div_iff₀ hd).mpr
      have ha := mul_le_mul_of_nonneg_left hx.2 Q.a_pos.le
      nlinarith only [ha, Q.complete_a x, sq_nonneg (Q.a*x.1+Q.b*x.2)]
    have hx₁ : |x.1| ≤ A := by exact_mod_cast (Real.abs_le_sqrt h₁).trans (Int.le_ceil _)
    have hx₂ : |x.2| ≤ B := by exact_mod_cast (Real.abs_le_sqrt h₂).trans (Int.le_ceil _)
    exact ⟨abs_le.mp hx₁, abs_le.mp hx₂⟩
  have he : e ∈ s := ⟨by decide, le_rfl⟩
  obtain ⟨x,hx,hmin⟩ := s.exists_min_image Q.sqLength hfin ⟨e,he⟩
  refine ⟨x,hx.1,fun y hy => ?_⟩
  by_cases h : Q.sqLength y ≤ m
  · exact hmin y ⟨hy,h⟩
  · exact hx.2.trans (le_of_not_ge h)

private theorem shortest_coprime (Q : BinaryLatticeForm) {x : ℤ × ℤ} (hx : x ≠ 0)
    (hmin : ∀ y ≠ 0, Q.sqLength x ≤ Q.sqLength y) : Int.gcd x.1 x.2 = 1 := by
  let g := Int.gcd x.1 x.2
  have hg : 0 < g := by
    apply Int.gcd_pos_iff.mpr
    by_contra! h
    exact hx (Prod.ext h.1 h.2)
  obtain ⟨u,v,_,hu,hv⟩ := Int.exists_gcd_one hg
  change x.1 = u*(g : ℤ) at hu
  change x.2 = v*(g : ℤ) at hv
  have hp : (u,v) ≠ (0 : ℤ × ℤ) := by
    intro h
    have hu' : u = 0 := congrArg Prod.fst h
    have hv' : v = 0 := congrArg Prod.snd h
    exact hx (Prod.ext (by simpa [hu'] using hu) (by simpa [hv'] using hv))
  have hlen : Q.sqLength x = (g : ℝ)^2 * Q.sqLength (u,v) := by
    unfold sqLength pair
    rw [hu,hv]
    push_cast
    ring
  have hg1 : (g : ℝ)^2 ≤ 1 := by
    have h := hmin (u,v) hp
    rw [hlen] at h
    apply le_of_mul_le_mul_right _ (Q.sqLength_pos hp)
    simpa only [one_mul] using h
  have h : (g : ℝ) ≤ 1 := le_of_sq_le_sq (by simpa only [one_pow] using hg1) (by norm_num)
  have h' : g ≤ 1 := by exact_mod_cast h
  omega

private theorem area_sq (Q : BinaryLatticeForm) (x y : ℤ × ℤ) :
    Q.sqLength x * Q.sqLength y - Q.pair x y ^ 2 = Q.det * (minor x y : ℝ)^2 := by
  unfold sqLength pair det minor
  push_cast
  ring

/-- A shortest nonzero integral vector extends to a basis. Integer rounding
reduces its pairing with the second vector to at most half its squared length. -/
theorem rankTwo_det_lower (Q : BinaryLatticeForm) {μ : ℝ} (hμ : 0 ≤ μ)
    (hlo : ∀ x ≠ 0, μ ≤ Q.sqLength x) : 3*μ^2/4 ≤ Q.det := by
  obtain ⟨x,hx,hmin⟩ := Q.exists_shortest
  have hg := Q.shortest_coprime hx hmin
  let y : ℤ × ℤ := (-Int.gcdB x.1 x.2, Int.gcdA x.1 x.2)
  have hdet : minor x y = 1 := by
    have h := Int.gcd_eq_gcd_ab x.1 x.2
    rw [hg] at h
    unfold minor y
    push_cast at h ⊢
    linear_combination -h
  let k := ⌊Q.pair x y / Q.sqLength x + 1/2⌋
  let z : ℤ × ℤ := (y.1-k*x.1,y.2-k*x.2)
  have hzdet : minor x z = 1 := by
    have he : minor x z = minor x y := by unfold minor z; ring
    rw [he,hdet]
  have hz : z ≠ 0 := by intro h; simp [h, minor] at hzdet
  have hzpair : Q.pair x z = Q.pair x y - (k : ℝ)*Q.sqLength x := by
    unfold z sqLength pair
    push_cast
    ring
  have hp := Q.sqLength_pos hx
  have hk₁ : (k : ℝ) ≤ Q.pair x y/Q.sqLength x + 1/2 := Int.floor_le _
  have hk₂ : Q.pair x y/Q.sqLength x + 1/2 < (k : ℝ)+1 := Int.lt_floor_add_one _
  have hu : Q.pair x z ≤ Q.sqLength x / 2 := by
    have hh := (div_lt_iff₀ hp).mp (show Q.pair x y / Q.sqLength x < (k : ℝ) + 1/2 by linarith)
    rw [hzpair]
    nlinarith only [hh]
  have hl : -(Q.sqLength x / 2) ≤ Q.pair x z := by
    have hh := (le_div_iff₀ hp).mp (show (k : ℝ) - 1/2 ≤ Q.pair x y / Q.sqLength x by linarith)
    rw [hzpair]
    nlinarith only [hh]
  have hpair := abs_le.mpr ⟨hl,hu⟩
  have hpair₂ : Q.pair x z ^ 2 ≤ (Q.sqLength x / 2)^2 := by
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) hpair 2
  have hprod := mul_le_mul_of_nonneg_left (hmin z hz) hp.le
  have hlo₂ := pow_le_pow_left₀ hμ (hlo x hx) 2
  have harea := Q.area_sq x z
  rw [hzdet] at harea
  norm_num at harea
  nlinarith only [hpair₂,hprod,hlo₂,harea]

private theorem rankTwo_minor_bound (Q : BinaryLatticeForm) {H μ : ℝ} (hμ : 0 < μ)
    (hlo : ∀ x ≠ 0, μ ≤ Q.sqLength x) {x y : ℤ × ℤ}
    (hx : Q.sqLength x ≤ H) (hy : Q.sqLength y ≤ H) :
    ((minor x y).natAbs : ℝ) ≤ 2*H/(Real.sqrt 3*μ) := by
  have hnn (z : ℤ × ℤ) : 0 ≤ Q.sqLength z := by
    by_cases h : z = 0
    · simp [h,sqLength,pair]
    · exact (Q.sqLength_pos h).le
  have hH : 0 ≤ H := (hnn x).trans hx
  have hprod := mul_le_mul hx hy (hnn y) hH
  have harea := Q.area_sq x y
  have hd := Q.rankTwo_det_lower hμ.le hlo
  have hmul := mul_le_mul_of_nonneg_right hd (sq_nonneg (minor x y : ℝ))
  have hsqrt := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)
  have hspos : 0 < Real.sqrt (3:ℝ) * μ := mul_pos (Real.sqrt_pos.mpr (by norm_num)) hμ
  apply (le_div_iff₀ hspos).mpr
  apply le_of_sq_le_sq _ (by positivity)
  have habs : ((minor x y).natAbs : ℝ) = |(minor x y : ℝ)| := by
    rw [← Int.cast_abs, ← Int.natCast_natAbs, Int.cast_natCast]
  rw [mul_pow, mul_pow, hsqrt, habs, sq_abs]
  nlinarith only [hprod,harea,hmul,sq_nonneg (Q.pair x y)]

/-- Signed two-by-two minors of the three integral columns. -/
def minorRow (v : Fin 3 → ℤ × ℤ) : Fin 3 → ℤ :=
  ![minor (v 1) (v 2), minor (v 2) (v 0), minor (v 0) (v 1)]

def rowGcd (r : Fin 3 → ℤ) : ℕ := Nat.gcd (Nat.gcd (r 0).natAbs (r 1).natAbs) (r 2).natAbs

def vectorRelation (v : Fin 3 → ℤ × ℤ) (r : Fin 3 → ℤ) : ℤ × ℤ :=
  r 0 • v 0 + r 1 • v 1 + r 2 • v 2

private theorem minorRow_relation (v : Fin 3 → ℤ × ℤ) :
    vectorRelation v (minorRow v) = 0 := by
  apply Prod.ext <;> simp [vectorRelation, minorRow, minor, zsmul_eq_mul] <;> ring

private theorem minorRow_proportional {v : Fin 3 → ℤ × ℤ} {r : Fin 3 → ℤ}
    (hr : vectorRelation v r = 0) (hprim : rowGcd r = 1) :
    ∃ k : ℤ, ∀ i, minorRow v i = k*r i := by
  have hx := congrArg Prod.fst hr
  have hy := congrArg Prod.snd hr
  simp [vectorRelation, zsmul_eq_mul] at hx hy
  have h01 : minorRow v 0 * r 1 = minorRow v 1 * r 0 := by
    simp [minorRow,minor]
    linear_combination (v 2).2*hx - (v 2).1*hy
  have h12 : minorRow v 1 * r 2 = minorRow v 2 * r 1 := by
    simp [minorRow,minor]
    linear_combination (v 0).2*hx - (v 0).1*hy
  have h20 : minorRow v 2 * r 0 = minorRow v 0 * r 2 := by
    simp [minorRow,minor]
    linear_combination (v 1).2*hx - (v 1).1*hy
  have hp (i j : Fin 3) : minorRow v i * r j = minorRow v j * r i := by
    fin_cases i <;> fin_cases j
    all_goals first
      | rfl
      | exact h01
      | exact h01.symm
      | exact h12
      | exact h12.symm
      | exact h20
      | exact h20.symm
  let g := Int.gcd (r 0) (r 1)
  have h := Int.gcd_eq_gcd_ab (g : ℤ) (r 2)
  have hg := Int.gcd_eq_gcd_ab (r 0) (r 1)
  have hg' : Int.gcd (g : ℤ) (r 2) = 1 := by simpa [rowGcd,g,Int.gcd] using hprim
  rw [hg'] at h
  let a := Int.gcdA (r 0) (r 1)*Int.gcdA (g : ℤ) (r 2)
  let b := Int.gcdB (r 0) (r 1)*Int.gcdA (g : ℤ) (r 2)
  let c := Int.gcdB (g : ℤ) (r 2)
  have hb : a*r 0+b*r 1+c*r 2 = 1 := by
    unfold a b c
    linear_combination -h - (Int.gcdA (g : ℤ) (r 2))*hg
  refine ⟨a*minorRow v 0+b*minorRow v 1+c*minorRow v 2,fun i => ?_⟩
  linear_combination -minorRow v i * hb - a*hp 0 i - b*hp 1 i - c*hp 2 i

/-- Every primitive relation among three columns spanning rank two satisfies
the area bound. The parameters `H` and `μ` bound squared lengths. -/
theorem rankTwo_primitive_relation_bound (Q : BinaryLatticeForm) {H μ : ℝ} (hμ : 0 < μ)
    (hlo : ∀ x ≠ 0, μ ≤ Q.sqLength x) {v : Fin 3 → ℤ × ℤ} {r : Fin 3 → ℤ}
    (hhi : ∀ i, Q.sqLength (v i) ≤ H) (hspan : ∃ i, minorRow v i ≠ 0)
    (hprim : rowGcd r = 1) (hr : vectorRelation v r = 0) :
    ∀ i, ((r i).natAbs : ℝ) ≤ 2*H/(Real.sqrt 3*μ) := by
  obtain ⟨k,hk⟩ := minorRow_proportional hr hprim
  have hk0 : k ≠ 0 := by
    obtain ⟨i,hi⟩ := hspan
    intro h
    exact hi (by simp [hk,h])
  have hm (i : Fin 3) : ((minorRow v i).natAbs : ℝ) ≤ 2*H/(Real.sqrt 3*μ) := by
    fin_cases i
    · exact Q.rankTwo_minor_bound hμ hlo (hhi 1) (hhi 2)
    · exact Q.rankTwo_minor_bound hμ hlo (hhi 2) (hhi 0)
    · exact Q.rankTwo_minor_bound hμ hlo (hhi 0) (hhi 1)
  intro i
  have hle : (r i).natAbs ≤ (minorRow v i).natAbs := by
    rw [hk,Int.natAbs_mul]
    exact Nat.le_mul_of_pos_left _ (Int.natAbs_pos.mpr hk0)
  exact (by exact_mod_cast hle : ((r i).natAbs : ℝ) ≤ ((minorRow v i).natAbs : ℝ)).trans (hm i)

/-- Divide the relation of signed minors by their common gcd. -/
theorem rankTwo_exists_primitive_relation (Q : BinaryLatticeForm) {H μ : ℝ} (hμ : 0 < μ)
    (hlo : ∀ x ≠ 0, μ ≤ Q.sqLength x) {v : Fin 3 → ℤ × ℤ}
    (hhi : ∀ i, Q.sqLength (v i) ≤ H) (hspan : ∃ i, minorRow v i ≠ 0) :
    ∃ r : Fin 3 → ℤ, vectorRelation v r = 0 ∧ rowGcd r = 1 ∧
      ∀ i, ((r i).natAbs : ℝ) ≤ 2*H/(Real.sqrt 3*μ) := by
  let m := minorRow v
  let g := rowGcd m
  have hg : 0 < g := by
    obtain ⟨i,hi⟩ := hspan
    have hi' : m i ≠ 0 := hi
    by_contra! h
    have hz : g = 0 := by omega
    have hm : (m 0 = 0 ∧ m 1 = 0) ∧ m 2 = 0 := by simpa [g,rowGcd] using hz
    fin_cases i
    · exact hi' hm.1.1
    · exact hi' hm.1.2
    · exact hi' hm.2
  have hd (i : Fin 3) : (g : ℤ) ∣ m i := by
    have hg₁ : (g : ℤ) ∣ (Int.gcd (m 0) (m 1) : ℤ) := by exact_mod_cast Nat.gcd_dvd_left ..
    fin_cases i
    · exact hg₁.trans (Int.gcd_dvd_left ..)
    · exact hg₁.trans (Int.gcd_dvd_right ..)
    · exact Int.gcd_dvd_right (Int.gcd (m 0) (m 1) : ℤ) (m 2)
  let r (i : Fin 3) := m i / (g : ℤ)
  have hscale (i : Fin 3) : m i = (g : ℤ) * r i := by
    exact (Int.mul_ediv_cancel' (hd i)).symm
  have hp : rowGcd r = 1 := by
    have h : rowGcd m = g * rowGcd r := by
      unfold rowGcd
      rw [hscale 0, hscale 1, hscale 2]
      simp only [Int.natAbs_mul, Int.natAbs_natCast, Nat.gcd_mul_left]
    have hz : g * rowGcd r = g * 1 := by simpa [g] using h.symm
    exact Nat.eq_of_mul_eq_mul_left hg hz
  have hrel : vectorRelation v r = 0 := by
    have he := minorRow_relation v
    change vectorRelation v m = 0 at he
    have hs : vectorRelation v m = (g : ℤ) • vectorRelation v r := by
      unfold vectorRelation
      rw [hscale 0, hscale 1, hscale 2, smul_add, smul_add]
      simp [mul_smul]
    rw [hs] at he
    exact (smul_eq_zero.mp he).resolve_left (by exact_mod_cast hg.ne')
  exact ⟨r,hrel,hp,Q.rankTwo_primitive_relation_bound hμ hlo hhi hspan hp hrel⟩

end BinaryLatticeForm
end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.BinaryLatticeForm.rankTwo_det_lower
#print axioms EffectiveHeights.Squares22.BinaryLatticeForm.rankTwo_primitive_relation_bound
#print axioms EffectiveHeights.Squares22.BinaryLatticeForm.rankTwo_exists_primitive_relation
