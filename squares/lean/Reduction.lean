import Board
import Sieve
import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Point
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.GroupTheory.OrderOfElement

namespace Squares22

def congruentCurve {F : Type*} [Ring F] (d : F) : WeierstrassCurve.Affine F :=
  ⟨0, 0, 0, -d^2, 0⟩

theorem congruent_smooth {F : Type*} [Field F] [NeZero (2 : F)] [NeZero (3 : F)]
    {d x y : F} (h : y ^ 2 = x ^ 3 - d ^ 2 * x) (hunit : d ≠ 0 ∨ x ≠ 0) :
    (congruentCurve d).Nonsingular x y := by
  rw [WeierstrassCurve.Affine.nonsingular_iff', WeierstrassCurve.Affine.equation_iff]
  constructor
  · simpa [congruentCurve, sub_eq_add_neg] using h
  simp only [congruentCurve, zero_mul, add_zero]
  by_contra! hsing
  obtain ⟨hx, hy⟩ := hsing
  have hy0 : y = 0 := (mul_eq_zero.mp hy).resolve_left (NeZero.ne _)
  have hroot : x * (x - d) * (x + d) = 0 := by
    rw [hy0] at h
    linear_combination -h
  have hder : 3 * x ^ 2 = d ^ 2 := by linear_combination -hx
  rcases mul_eq_zero.mp hroot with h0 | h0
  · rcases mul_eq_zero.mp h0 with e | e
    · have hdz : d = 0 := by simpa [e] using hder.symm
      exact hunit.elim (fun h => h hdz) (fun h => h e)
    · have e' := sub_eq_zero.mp e
      have hzero : (2 : F) * d ^ 2 = 0 := by rw [e'] at hder; linear_combination hder
      have hdz : d = 0 := by simpa using (mul_eq_zero.mp hzero).resolve_left (NeZero.ne _)
      exact hunit.elim (fun h => h hdz) (fun h => h (e'.trans hdz))
  · have e' : x = -d := eq_neg_of_add_eq_zero_left h0
    have hzero : (2 : F) * d ^ 2 = 0 := by rw [e'] at hder; linear_combination hder
    have hdz : d = 0 := by simpa using (mul_eq_zero.mp hzero).resolve_left (NeZero.ne _)
    exact hunit.elim (fun h => h hdz) (fun h => h (by simp [e', hdz]))

theorem singular_unique {m D S : ℤ} (h : Primitive m D S) {p : ℕ}
    (hp : p.Prime) (hp5 : 5 ≤ p) {i : Fin 3} (hd : (p : ℤ) ∣ D)
    (hi : (p : ℤ) ∣ middle m S i) :
    ¬ (p : ℤ) ∣ S ∧ ∀ j : Fin 3, j ≠ i → ¬ (p : ℤ) ∣ middle m S j := by
  have hnS : ¬ (p : ℤ) ∣ S := by
    intro hs
    have hm : (p : ℤ) ∣ m := by
      simpa [middle] using dvd_sub hi (dvd_mul_of_dvd_right hs (offset i))
    have hn := primitive_dvd h p hm hd hs
    omega
  refine ⟨hnS, fun j hji hj => hnS ?_⟩
  apply dvd_step_of_two_middles hji _ hj hi
  apply Int.isCoprime_iff_gcd_eq_one.mpr
  change Nat.Coprime p 2
  exact hp.coprime_iff_not_dvd.mpr (Nat.not_dvd_of_pos_of_lt (by decide) (by omega : 2 < p))

theorem Board.mark_equation (B : Board) (i : Fin 3) :
    (B.root i 0 * B.root i 1 * B.root i 2)^2 =
      (middle B.m B.S i)^3 - B.D^2 * middle B.m B.S i := by
  rw [mul_pow, mul_pow, B.square_eq, B.square_eq, B.square_eq]
  simp only [cell, offset, Board.m]; norm_num; ring

/-- The content is the square of the common root gcd of the three cells. -/
theorem content_is_square (B : Board) (i : Fin 3) :
    content B.m B.D B.S i = (Nat.gcd (B.root i 0).natAbs
      (Nat.gcd (B.root i 1).natAbs (B.root i 2).natAbs)) ^ 2 := by
  let m := middle B.m B.S i
  let D := B.D
  have h₀ : B.root i 0 ^ 2 = m - D := by simpa [Board.m,cell,offset,m,D,sub_eq_add_neg] using B.square_eq i 0
  have h₁ : B.root i 1 ^ 2 = m := by simpa [Board.m,cell,offset,m] using B.square_eq i 1
  have h₂ : B.root i 2 ^ 2 = m + D := by simpa [Board.m,cell,offset,m,D] using B.square_eq i 2
  let n := Int.gcd m D
  let k := Int.gcd (B.root i 0 ^ 2) (Int.gcd (B.root i 1 ^ 2) (B.root i 2 ^ 2) : ℤ)
  have hnk : n = k := by
    have hnM : (n : ℤ) ∣ m := Int.gcd_dvd_left ..
    have hnD : (n : ℤ) ∣ D := Int.gcd_dvd_right ..
    have hk0 : (k : ℤ) ∣ m - D := by rw [← h₀]; exact Int.gcd_dvd_left ..
    have hk1 : (k : ℤ) ∣ m := by
      rw [← h₁]
      exact dvd_trans (Int.gcd_dvd_right ..) (Int.gcd_dvd_left ..)
    apply Nat.dvd_antisymm
    · apply Int.dvd_gcd
      · rw [h₀]; exact dvd_sub hnM hnD
      · apply Int.ofNat_dvd.mpr
        apply Int.dvd_gcd
        · rwa [h₁]
        · rw [h₂]; exact dvd_add hnM hnD
    · exact Int.dvd_gcd hk1 (by simpa using dvd_sub hk1 hk0)
  change n = _
  rw [hnk]
  simp [k, Int.gcd_eq_natAbs_gcd_natAbs, Nat.pow_gcd_pow]

/-- Data for integral scaling of the exceptional line at a prime. `x` and `d`
are the scaled middle and step, `y` is the scaled product of the three roots.
The other two unscaled middles are units. -/
structure SingularScale (B : Board) (p : ℕ) (i : Fin 3) where
  u : ℕ
  u_pos : 0 < u
  depth : 2 * u = min (B.D.natAbs.factorization p) ((middle B.m B.S i).natAbs.factorization p)
  x : ℤ
  y : ℤ
  d : ℤ
  x_eq : middle B.m B.S i = (p : ℤ)^(2*u) * x
  y_eq : B.root i 0 * B.root i 1 * B.root i 2 = (p : ℤ)^(3*u) * y
  d_eq : B.D = (p : ℤ)^(2*u) * d
  equation : y^2 = x^3 - d^2*x
  unit : ¬ (p : ℤ) ∣ d ∨ ¬ (p : ℤ) ∣ x
  other_units : ∀ j : Fin 3, j ≠ i → ¬ (p : ℤ) ∣ middle B.m B.S j

theorem singular_scale (B : Board) (hB : Primitive B.m B.D B.S) {p : ℕ} (hp : p.Prime)
    (hp5 : 5 ≤ p) {i : Fin 3} (hd : (p : ℤ) ∣ B.D) (hi : (p : ℤ) ∣ middle B.m B.S i) :
    Nonempty (SingularScale B p i) := by
  let g := content B.m B.D B.S i
  let c := Nat.gcd (B.root i 0).natAbs (Nat.gcd (B.root i 1).natAbs (B.root i 2).natAbs)
  let u := c.factorization p
  have hg : g = c ^ 2 := content_is_square B i
  have hD₀ : B.D.natAbs ≠ 0 := Int.natAbs_ne_zero.mpr B.stepD_pos.ne'
  have hM₀ : (middle B.m B.S i).natAbs ≠ 0 := by
    rw [show middle B.m B.S i = B.root i 1 ^ 2 by simp [B.square_eq,cell,offset,Board.m]]
    simpa using (B.root_pos i 1).ne'
  have hg₀ : g ≠ 0 := by
    exact (Int.gcd_pos_of_ne_zero_right _ B.stepD_pos.ne').ne'
  have hfact : g.factorization p = 2 * u := by simp [hg, u, Nat.factorization_pow]
  have hmin : 2 * u = min (B.D.natAbs.factorization p) ((middle B.m B.S i).natAbs.factorization p) := by
    rw [← hfact, show g = Nat.gcd (middle B.m B.S i).natAbs B.D.natAbs from rfl,
      Nat.factorization_gcd hM₀ hD₀]
    simp [min_comm]
  have hu : 0 < u := by
    have hpg : p ∣ g := Int.dvd_gcd hi hd
    have h1 := (hp.pow_dvd_iff_le_factorization hg₀).mp (by simpa using hpg : p^1 ∣ g)
    omega
  have hscale : p^(2*u) ∣ g := (hp.pow_dvd_iff_le_factorization hg₀).mpr (by omega)
  have hscaleD : (p : ℤ)^(2*u) ∣ B.D := by
    rw [← Int.natCast_pow]
    exact Int.ofNat_dvd_left.mpr (hscale.trans (Int.gcd_dvd_natAbs_right ..))
  have hscaleM : (p : ℤ)^(2*u) ∣ middle B.m B.S i := by
    rw [← Int.natCast_pow]
    exact Int.ofNat_dvd_left.mpr (hscale.trans (Int.gcd_dvd_natAbs_left ..))
  have hscaleroot {a : ℤ} (h : c ∣ a.natAbs) : (p : ℤ)^u ∣ a := by
    have hc : c ≠ 0 := by intro h0; simp [h0] at hg; exact hg₀ hg
    have hf := (hp.pow_dvd_iff_le_factorization hc).mpr (show u ≤ c.factorization p from le_rfl)
    rw [← Int.natCast_pow, Int.ofNat_dvd_left]
    exact hf.trans h
  obtain ⟨a, ha⟩ := hscaleroot (Nat.gcd_dvd_left ..)
  obtain ⟨b, hb⟩ := hscaleroot ((Nat.gcd_dvd_right ..).trans (Nat.gcd_dvd_left ..))
  obtain ⟨z, hz⟩ := hscaleroot ((Nat.gcd_dvd_right ..).trans (Nat.gcd_dvd_right ..))
  obtain ⟨d, hde⟩ := hscaleD
  obtain ⟨x, hxe⟩ := hscaleM
  let t : ℤ := (p : ℤ)^u
  have ht : t ≠ 0 := pow_ne_zero _ (by exact_mod_cast hp.ne_zero)
  have heven : (p : ℤ)^(2*u) = t^2 := by rw [Nat.mul_comm, pow_mul]
  have hthree : (p : ℤ)^(3*u) = t^3 := by rw [Nat.mul_comm, pow_mul]
  have hyEq : B.root i 0 * B.root i 1 * B.root i 2 = (p : ℤ)^(3*u) * (a*b*z) := by
    rw [ha, hb, hz, hthree]; unfold t; ring
  have hcurve := B.mark_equation i
  have hscaled : (a*b*z)^2 = x^3 - d^2*x := by
    rw [hyEq, hxe, hde, hthree, heven] at hcurve
    apply mul_left_cancel₀ (pow_ne_zero 6 ht)
    linear_combination hcurve
  refine ⟨⟨u,hu,hmin,x,a*b*z,d,hxe,hyEq,hde,hscaled,?_,(singular_unique hB hp hp5 hd hi).2⟩⟩
  by_contra! hbad
  obtain ⟨hbd, hbx⟩ := hbad
  have next {n x : ℤ} (e : n = (p : ℤ)^(2*u)*x) (hx : (p : ℤ) ∣ x) : p^(2*u+1) ∣ n.natAbs := by
    rw [← Int.ofNat_dvd_left, Int.natCast_pow, e, pow_succ]
    exact mul_dvd_mul_left _ hx
  have hD' := (hp.pow_dvd_iff_le_factorization hD₀).mp (next hde hbd)
  have hM' := (hp.pow_dvd_iff_le_factorization hM₀).mp (next hxe hbx)
  omega

theorem SingularScale.smooth_image {F : Type*} [Field F] [NeZero (2 : F)] [NeZero (3 : F)]
    {B : Board} {p : ℕ} {i : Fin 3} (A : SingularScale B p i) (f : ℤ →+* F)
    (hu : f A.d ≠ 0 ∨ f A.x ≠ 0) : (congruentCurve (f A.d)).Nonsingular (f A.x) (f A.y) := by
  apply congruent_smooth _ hu
  simpa only [map_pow, map_sub, map_mul] using congrArg f A.equation

def relationSum {G : Type*} [AddCommGroup G] (P : Fin 3 → G) (r : Fin 3 → ℤ) : G :=
  r 0 • P 0 + r 1 • P 1 + r 2 • P 2

/-- Reduce an exact relation in the subgroup of points of smooth reduction.
The map supplied to this lemma is the standard reduction homomorphism. -/
theorem singular_order_dvd {G H : Type*} [AddCommGroup G] [AddCommGroup H]
    (reduce : G →+ H) (P : Fin 3 → G) (r : Fin 3 → ℤ) (i : Fin 3)
    (hrel : relationSum P r = 0) (hzero : ∀ j : Fin 3, j ≠ i → reduce (P j) = 0) :
    (addOrderOf (reduce (P i)) : ℤ) ∣ r i := by
  apply addOrderOf_dvd_iff_zsmul_eq_zero.mpr
  have hm := congrArg reduce hrel
  simp only [relationSum, map_add, map_zsmul, map_zero] at hm
  fin_cases i
  · simpa [hzero 1 (by decide), hzero 2 (by decide)] using hm
  · simpa [hzero 0 (by decide), hzero 2 (by decide)] using hm
  · simpa [hzero 0 (by decide), hzero 1 (by decide)] using hm

#print axioms congruent_smooth
#print axioms singular_unique
#print axioms content_is_square
#print axioms singular_scale
#print axioms SingularScale.smooth_image
#print axioms singular_order_dvd

end Squares22
