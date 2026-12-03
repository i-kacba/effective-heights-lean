module

import EisensteinCubeNorm
import Mathlib.Algebra.EuclideanDomain.Int
import Mathlib.Data.Nat.Prime.Int
import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.PrincipalIdealDomain
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Infinite descent for three integer cubes in arithmetic progression. -/

namespace EffectiveHeights.RankOne

private theorem cube_inj : Function.Injective (fun x : ℤ => x^3) :=
  (Odd.strictMono_pow (show Odd 3 by decide)).injective

private theorem cube_factor {a b c : ℤ} (hc : IsCoprime a b) (h : a*b=c^3) :
    ∃ r : ℤ, a=r^3 := by
  obtain ⟨r,u,hu⟩ := exists_associated_pow_of_mul_eq_pow' hc h
  rcases Int.units_eq_one_or u with rfl | rfl
  · exact ⟨r, by simpa using hu.symm⟩
  · refine ⟨-r, ?_⟩
    rw [(show Odd 3 by decide).neg_pow]
    simpa using hu.symm

private theorem cube_factors {a b c : ℤ} (hc : IsCoprime a b) (h : a*b=c^3) :
    ∃ r s : ℤ, a=r^3 ∧ b=s^3 ∧ c=r*s := by
  obtain ⟨r,hr⟩ := cube_factor hc h
  obtain ⟨s,hs⟩ := cube_factor hc.symm (by rwa [mul_comm])
  exact ⟨r,s,hr,hs,cube_inj (by change c^3=(r*s)^3; rw [mul_pow,← hr,← hs,h])⟩

private theorem cast_zmod_of_emod {n : ℕ} {a b : ℤ} (h : a % n = b % n) :
    (a : ZMod n) = (b : ZMod n) := (ZMod.intCast_eq_intCast_iff' _ _ _).mpr h

private theorem norm_of_progression {a b c : ℤ} (h : a^3+b^3=2*c^3) (hab : a ≠ b) :
    ∃ u v : ℤ, v ≠ 0 ∧ u*(u^2+3*v^2)=c^3 := by
  have h2 : (a : ZMod 2)^3+(b : ZMod 2)^3=2*(c : ZMod 2)^3 := by
    simpa only [Int.cast_add,Int.cast_mul,Int.cast_pow,Int.cast_ofNat] using
      congrArg (fun z : ℤ => (z : ZMod 2)) h
  have H : ∀ a b c : ZMod 2, a^3+b^3=2*c^3 → a=b := by decide
  have hmod := (ZMod.intCast_eq_intCast_iff' a b 2).mp (H _ _ _ h2)
  let u := (a+b)/2
  let v := (a-b)/2
  have ha : a=u+v := by dsimp [u,v]; omega
  have hb : b=u-v := by dsimp [u,v]; omega
  refine ⟨u,v,by omega,?_⟩
  apply mul_left_cancel₀ (show (2 : ℤ) ≠ 0 by decide)
  rw [ha,hb] at h
  linear_combination h

private theorem primitive_norm_odd {u v c : ℤ} (hc : IsCoprime u v)
    (h : u*(u^2+3*v^2)=c^3) : (u+v)%2=1 := by
  by_contra hn
  have he : u%2=v%2 := by omega
  by_cases hu : u%2=0
  · exact Int.prime_two.not_isUnit (hc.isUnit_of_dvd'
      (Int.dvd_iff_emod_eq_zero.mpr hu) (Int.dvd_iff_emod_eq_zero.mpr (he ▸ hu)))
  have huv (z : ℤ) (hz : z%2=1) : (z : ZMod 8)^2=1 := by
    have H : ∀ a : ZMod 8, ZMod.castHom (show 2 ∣ 8 by decide) (ZMod 2) a=1 → a^2=1 := by decide
    apply H
    simpa using (cast_zmod_of_emod (n := 2) (a := z) (b := 1) (by simpa using hz))
  have h8 : (u : ZMod 8)*((u : ZMod 8)^2+3*(v : ZMod 8)^2)=(c : ZMod 8)^3 := by
    simpa only [Int.cast_add,Int.cast_mul,Int.cast_pow,Int.cast_ofNat] using
      congrArg (fun z : ℤ => (z : ZMod 8)) h
  rw [huv u (by omega), huv v (by omega)] at h8
  have H : ∀ a c : ZMod 8, a^2=1 → a*(1+3*1)≠c^3 := by decide
  exact H _ _ (huv u (by omega)) h8

private theorem progression_of_cube_product {e g t : ℤ} (hc : IsCoprime e g)
    (ho : (e+g)%2=1) (h : e*((e-g)*(e+g))=t^3) :
    ∃ a b c : ℤ, a^3=e-g ∧ b^3=e ∧ c^3=e+g := by
  have hm : IsCoprime e (e-g) := by
    simpa only [sub_eq_add_neg, add_comm e, neg_mul, one_mul] using hc.neg_right.add_mul_right_right 1
  have hp : IsCoprime e (e+g) := by
    simpa only [add_comm e, one_mul] using hc.add_mul_right_right 1
  have hmp : IsCoprime (e-g) (e+g) := by
    have H : IsCoprime (2 : ℤ) (e+g) :=
      Int.prime_two.coprime_iff_not_dvd.mpr (by rw [Int.dvd_iff_emod_eq_zero,ho]; decide)
    apply isCoprime_of_irreducible_dvd (by intro hp; have := hp.2; omega)
    intro p hprime hpm hpp
    have hnp₂ (h₂ : p ∣ (2 : ℤ)) : False := hprime.not_isUnit (H.isUnit_of_dvd' h₂ hpp)
    have he : p ∣ e := by
      have H := dvd_add hpm hpp
      rw [show e-g+(e+g)=2*e by ring] at H
      exact (hprime.prime.dvd_mul.mp H).resolve_left hnp₂
    exact hprime.not_isUnit (hp.isUnit_of_dvd' he hpp)
  obtain ⟨a,ha⟩ := cube_factor (c := t) (hm.symm.mul_right hmp) (by simpa only [mul_assoc,mul_left_comm,mul_comm] using h)
  obtain ⟨b,hb⟩ := cube_factor (hm.mul_right hp) h
  obtain ⟨c,hc⟩ := cube_factor (c := t) (hp.symm.mul_right hmp.symm) (by simpa only [mul_assoc,mul_left_comm,mul_comm] using h)
  exact ⟨a,b,c,ha.symm,hb.symm,hc.symm⟩

private theorem norm_repr_odd {u v e f : ℤ} (hu : u=e*(e^2-9*f^2))
    (hv : v=3*f*(e^2-f^2)) (h : (u+v)%2=1) : (e+f)%2=1 := by
  have h2 : ((u+v : ℤ) : ZMod 2)=1 := by
    simpa using cast_zmod_of_emod (a := u+v) (b := 1) (n := 2) (by simpa using h)
  rw [hu,hv] at h2
  push_cast at h2
  have H : ∀ e f : ZMod 2, e*(e^2-9*f^2)+3*f*(e^2-f^2)=e+f := by decide
  rw [H] at h2
  apply (ZMod.intCast_eq_intCast_iff' (e+f) 1 2).mp
  simpa using h2

private theorem norm_result {u v w e f : ℤ} (h : u^2+3*v^2=w^3)
    (hu : u=e*(e^2-9*f^2)) (hv : v=3*f*(e^2-f^2)) : w=e^2+3*f^2 := by
  apply cube_inj
  change w^3 = (e^2+3*f^2)^3
  rw [← h,hu,hv]
  ring

private theorem smaller_norm_of_progression {e g w c : ℤ} (hg : g ≠ 0) (he : e ≠ 0)
    (he_lt : e.natAbs < w.natAbs) (hw : w ∣ c) (hc : c ≠ 0)
    (h : ∃ a b d : ℤ, a^3=e-g ∧ b^3=e ∧ d^3=e+g) :
    ∃ u v b : ℤ, b.natAbs < c.natAbs ∧ b ≠ 0 ∧ v ≠ 0 ∧ u*(u^2+3*v^2)=b^3 := by
  obtain ⟨a,b,d,ha,hb,hd⟩ := h
  have hab : a ≠ d := by intro H; rw [H,hd] at ha; omega
  have hb₀ : b ≠ 0 := by intro H; simp [H] at hb; exact he hb.symm
  have hb_le : b.natAbs ≤ e.natAbs := by
    rw [← hb,Int.natAbs_pow]
    exact Nat.le_self_pow (by decide) _
  have hl := (lt_of_le_of_lt hb_le he_lt).trans_le (Int.natAbs_le_of_dvd_ne_zero hw hc)
  obtain ⟨u,v,hv,hn⟩ := norm_of_progression (show a^3+d^3=2*b^3 by rw [ha,hb,hd]; ring) hab
  exact ⟨u,v,b,hl,hb₀,hv,hn⟩

private theorem smaller_primitive_norm {u v c : ℤ} (hc : c ≠ 0) (hv : v ≠ 0)
    (hco : IsCoprime u v) (h : u*(u^2+3*v^2)=c^3) :
    ∃ u' v' c' : ℤ, c'.natAbs < c.natAbs ∧ c' ≠ 0 ∧ v' ≠ 0 ∧ u'*(u'^2+3*v'^2)=c'^3 := by
  have hu : u ≠ 0 := by
    intro H
    rw [H,zero_mul] at h
    exact pow_ne_zero 3 hc h.symm
  have ho := primitive_norm_odd hco h
  by_cases h3 : (3 : ℤ) ∣ u
  · have hc3 : (3 : ℤ) ∣ c := Int.prime_three.dvd_of_dvd_pow (by
      rw [← h]
      exact h3.trans (dvd_mul_right _ _))
    have hv3 (hv3 : (3 : ℤ) ∣ v) : False := Int.prime_three.not_isUnit (hco.isUnit_of_dvd' h3 hv3)
    obtain ⟨r,hr⟩ := h3
    obtain ⟨d,hd⟩ := hc3
    have H : r*(v^2+3*r^2)=3*d^3 := by
      apply mul_left_cancel₀ (show (9 : ℤ) ≠ 0 by decide)
      rw [hr,hd] at h
      linear_combination h
    have hn (hn : (3 : ℤ) ∣ v^2+3*r^2) : False := by
      have H := dvd_sub hn (dvd_mul_right (3 : ℤ) (r^2))
      rw [add_sub_cancel_right] at H
      exact hv3 (Int.prime_three.dvd_of_dvd_pow H)
    have hrdvd : (3 : ℤ) ∣ r*(v^2+3*r^2) := H.symm ▸ dvd_mul_right _ _
    obtain ⟨s,hs⟩ := (Int.prime_three.dvd_mul.mp hrdvd).resolve_right hn
    have hu9 : u=9*s := by rw [hr,hs]; ring
    have H' : s*(v^2+27*s^2)=d^3 := by
      apply mul_left_cancel₀ (show (3 : ℤ) ≠ 0 by decide)
      rw [hs] at H
      linear_combination H
    have hsco := hco.of_isCoprime_of_dvd_left (show s ∣ u from ⟨9,by rw [hu9]; ring⟩)
    have hsN : IsCoprime s (v^2+27*s^2) := by
      simpa only [show 27*s^2=s*(27*s) by ring] using (hsco.pow_right (n := 2)).add_mul_left_right (27*s)
    obtain ⟨t,w,ht,hw,hd'⟩ := cube_factors hsN H'
    have hnorm : v^2+3*(3*t^3)^2=w^3 := by rw [ht] at hw; linear_combination hw
    have htv : IsCoprime v (3*t^3) := hco.symm.of_isCoprime_of_dvd_right ⟨3,by rw [hu9,ht]; ring⟩
    have hvodd : (v+3*t^3)%2=1 := by rw [hu9,ht] at ho; omega
    obtain ⟨e,f,he,hf⟩ := eisenstein_cube_norm hnorm htv hvodd hv3
    have tt : t ≠ 0 := by intro H; exact hu (by rw [hu9,ht,H]; norm_num)
    have fw : f ≠ 0 := fun H => (mul_ne_zero (show (3 : ℤ) ≠ 0 by decide) (pow_ne_zero 3 tt))
      (by rw [hf,H]; ring)
    have ew : e ≠ 0 := by intro H; simp [H] at he; exact hv he
    have hw' := norm_result hnorm he hf
    have hfe : IsCoprime f e := htv.symm.mono ⟨3*(e^2-f^2),by linear_combination hf⟩ ⟨e^2-9*f^2,he⟩
    have hodd := norm_repr_odd he hf hvodd
    have hp : f*((f-e)*(f+e))=(-t)^3 := by
      apply mul_left_cancel₀ (show (3 : ℤ) ≠ 0 by decide)
      linear_combination hf
    have hlt : f.natAbs < w.natAbs := by
      rw [hw',Int.natAbs_add_of_nonneg (sq_nonneg e) (by positivity),Int.natAbs_mul,Int.natAbs_pow,Int.natAbs_pow]
      have hn := Int.natAbs_pos.mpr fw
      have hle := Nat.le_self_pow (show (2 : ℕ) ≠ 0 by decide) f.natAbs
      norm_num
      omega
    exact smaller_norm_of_progression ew fw hlt ⟨3*t,by rw [hd,hd']; ring⟩ hc
      (progression_of_cube_product hfe (by omega) hp)
  · have huN : IsCoprime u (u^2+3*v^2) := by
      have hd := (Int.prime_three.coprime_iff_not_dvd.mpr h3).symm
      simpa only [pow_two u,add_comm (u*u)] using (hd.mul_right (hco.pow_right (n:=2))).add_mul_left_right u
    obtain ⟨t,w,ht,hw,hc'⟩ := cube_factors huN h
    obtain ⟨e,f,he,hf⟩ := eisenstein_cube_norm hw hco ho h3
    have ew : e ≠ 0 := by intro H; simp [H] at he; exact hu he
    have fw : f ≠ 0 := by intro H; simp [H] at hf; exact hv hf
    have hco' : IsCoprime e (3*f) := hco.mono ⟨e^2-9*f^2,he⟩ ⟨e^2-f^2,by linear_combination hf⟩
    have hodd := norm_repr_odd he hf ho
    have hp : e*((e-3*f)*(e+3*f))=t^3 := by linear_combination ht-he
    have hw' := norm_result hw he hf
    have hlt : e.natAbs < w.natAbs := by
      rw [hw',Int.natAbs_add_of_nonneg (sq_nonneg e) (by positivity),Int.natAbs_mul,Int.natAbs_pow,Int.natAbs_pow]
      have hn := Int.natAbs_pos.mpr fw
      have hpos : 0 < f.natAbs^2 := pow_pos hn _
      have hle := Nat.le_self_pow (show (2 : ℕ) ≠ 0 by decide) e.natAbs
      norm_num
      omega
    exact smaller_norm_of_progression (mul_ne_zero (by decide) fw) ew hlt ⟨t,by rw [hc',mul_comm]⟩ hc
      (progression_of_cube_product hco' (by omega) hp)

private theorem smaller_norm {u v c : ℤ} (hc : c ≠ 0) (hv : v ≠ 0) (h : u*(u^2+3*v^2)=c^3) :
    ∃ u' v' c' : ℤ, c'.natAbs < c.natAbs ∧ c' ≠ 0 ∧ v' ≠ 0 ∧ u'*(u'^2+3*v'^2)=c'^3 := by
  by_cases hco : IsCoprime u v
  · exact smaller_primitive_norm hc hv hco h
  let g := u.gcd v
  have hg : 0 < g := Int.gcd_pos_of_ne_zero_right _ hv
  have hg1 : 1 < g := by
    have hne : g ≠ 1 := fun H => hco (Int.isCoprime_iff_gcd_eq_one.mpr H)
    omega
  obtain ⟨u',v',_,hu',hv'⟩ := Int.exists_gcd_one hg
  change u = u' * (g : ℤ) at hu'
  change v = v' * (g : ℤ) at hv'
  have hdvd : ((g : ℤ)^3) ∣ c^3 := ⟨u'*(u'^2+3*v'^2),by rw [← h,hu',hv']; ring⟩
  have hdvd' : g^3 ∣ c.natAbs^3 := by
    simpa only [Int.natAbs_pow,Int.natAbs_natCast] using Int.natAbs_dvd_natAbs.mpr hdvd
  obtain ⟨c',hc'⟩ := Int.natCast_dvd.mpr ((Nat.pow_dvd_pow_iff (by decide : (3 : ℕ) ≠ 0)).mp hdvd')
  have hc'₀ : c' ≠ 0 := by intro H; simp [H] at hc'; exact hc hc'
  have hv'₀ : v' ≠ 0 := by intro H; simp [H] at hv'; exact hv hv'
  have hs : c'.natAbs < c.natAbs := by
    rw [hc',Int.natAbs_mul,Int.natAbs_natCast]
    exact lt_mul_of_one_lt_left (Int.natAbs_pos.mpr hc'₀) hg1
  refine ⟨u',v',c',hs,hc'₀,hv'₀,?_⟩
  apply mul_left_cancel₀ (show ((g : ℤ)^3) ≠ 0 by positivity)
  rw [hu',hv',hc'] at h
  linear_combination h

/-- The nonzero-middle-term form of Legendre's three-cube theorem. -/
public theorem cube_arithmetic_progression (a b c : ℤ) (hc : c ≠ 0)
    (h : a^3+b^3=2*c^3) : a=b := by
  have impossible (n : ℕ) : ∀ u v c : ℤ, c.natAbs=n → c ≠ 0 → v ≠ 0 →
      u*(u^2+3*v^2)=c^3 → False := by
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro u v c hn hc hv h
      obtain ⟨u',v',c',hlt,hc',hv',h'⟩ := smaller_norm hc hv h
      exact ih c'.natAbs (hn ▸ hlt) u' v' c' rfl hc' hv' h'
  by_contra hab
  obtain ⟨u,v,hv,hn⟩ := norm_of_progression h hab
  exact impossible c.natAbs u v c rfl hc hv hn

#print axioms cube_arithmetic_progression

end EffectiveHeights.RankOne
