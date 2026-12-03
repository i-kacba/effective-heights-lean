import Mathlib.Data.Nat.Factorization.Defs
import Mathlib.Tactic

/-! Integral representatives of the classes of three elliptic twists.
The parameter t is a/b, in the chosen invariant coordinate. -/

namespace EffectiveHeights.TwistClass

section Field
variable {K : Type*} [Field K]

theorem sextic_representative {F x y a b : K} (hF : F ≠ 0)
    (curve : y ^ 2 = x ^ 3 + F) (coord : a * F = b * x ^ 3) :
    a ^ 2 * b * (a + b) ^ 3 = F * (b*x*y/F) ^ 6 := by
  have ha : a = b*x^3/F := (eq_div_iff hF).2 coord
  have hs : a+b = b*y^2/F := (eq_div_iff hF).2 (by rw [add_mul, coord, curve]; ring)
  rw [hs, ha]
  field_simp

theorem quartic_representative {F x y a b : K} (hF : F ≠ 0) (hx : x ≠ 0)
    (curve : y ^ 2 = x ^ 3 + F*x) (coord : a*F = b*x^2) :
    a*b*(a+b)^2 = F*(b*y/F)^4 := by
  have ha : a = b*x^2/F := (eq_div_iff hF).2 coord
  have hs : a+b = b*y^2/(F*x) := (eq_div_iff (mul_ne_zero hF hx)).2 (by
    rw [← mul_assoc, add_mul, coord, curve]
    ring)
  rw [hs, ha]
  field_simp

theorem quadratic_representative {F x y a b A B : K}
    (curve : F*y^2 = x^3+A*x+B) (coord : a = b*x) :
    b*(a^3+A*a*b^2+B*b^3) = F*(b^2*y)^2 := by
  rw [coord]
  linear_combination -(b^4)*curve

end Field

/-- All prime exponents of the absolute value are less than m. Factorizations
take the value zero away from primes, so testing all natural p is equivalent. -/
def Reduced (m : ℕ) (d : ℤ) : Prop :=
  d ≠ 0 ∧ ∀ p : ℕ, d.natAbs.factorization p < m

theorem abs_dvd_of_quotient_power {m : ℕ} {d N : ℤ} (hd : Reduced m d)
    (hN : N ≠ 0) {z : ℚ} (hz : z ≠ 0) (hclass : (N : ℚ) = d*z^m) :
    d.natAbs ∣ N.natAbs := by
  have hden : (z.den : ℚ) ≠ 0 := by exact_mod_cast z.den_ne_zero
  have hznum : z.num ≠ 0 := by
    intro h
    apply hz
    rw [← z.num_div_den, h]
    simp
  have hi : N*(z.den : ℤ)^m = d*z.num^m := by
    exact_mod_cast (show (N : ℚ)*(z.den : ℚ)^m = (d : ℚ)*(z.num : ℚ)^m by
      nth_rw 1 [← z.num_div_den] at hclass
      rw [div_pow] at hclass
      field_simp at hclass
      linear_combination hclass)
  have hn := congrArg Int.natAbs hi
  simp only [Int.natAbs_mul, Int.natAbs_pow, Int.natAbs_natCast] at hn
  have hd0 : d.natAbs ≠ 0 := by simpa using hd.1
  have hN0 : N.natAbs ≠ 0 := by simpa using hN
  have hnum0 : z.num.natAbs ≠ 0 := by simpa using hznum
  apply (Nat.factorization_le_iff_dvd hd0 hN0).mp
  intro p
  have h := congrArg (fun u : ℕ => u.factorization p) hn
  simp only [Nat.factorization_mul hN0 (pow_ne_zero _ z.den_ne_zero),
    Nat.factorization_mul hd0 (pow_ne_zero _ hnum0), Nat.factorization_pow,
    Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul] at h
  have hm := congrArg (fun u : ℕ => u % m) h
  simp only [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (hd.2 p)] at hm
  exact hm ▸ Nat.mod_le _ _

private theorem commonRep {m : ℕ} (hm : m ≠ 0) {d N : ℤ} {F s w : ℚ}
    (hd : Reduced m d) (hN : N ≠ 0) (hs : F = d*s^m)
    (hw : (N : ℚ) = F*w^m) : d.natAbs ∣ N.natAbs := by
  have eqn : (N : ℚ) = d*(s*w)^m := by rw [hw, hs, mul_pow]; ring
  apply abs_dvd_of_quotient_power hd hN (z := s*w) _ eqn
  intro h
  rw [h, zero_pow hm, mul_zero] at eqn
  exact hN (by exact_mod_cast eqn)

theorem sextic_dvd {a b d : ℤ} {F s x y : ℚ} (hd : Reduced 6 d)
    (hN : a^2*b*(a+b)^3 ≠ 0) (hs : F = d*s^6) (hF : F ≠ 0)
    (curve : y^2=x^3+F) (coord : (a : ℚ)*F=b*x^3) :
    d.natAbs ∣ (a^2*b*(a+b)^3).natAbs := by
  apply commonRep (by decide : 6 ≠ 0) hd hN hs (w := (b : ℚ)*x*y/F)
  push_cast
  exact sextic_representative hF curve coord

theorem quartic_dvd {a b d : ℤ} {F s x y : ℚ} (hd : Reduced 4 d)
    (hN : a*b*(a+b)^2 ≠ 0) (hs : F = d*s^4) (hF : F ≠ 0) (hx : x ≠ 0)
    (curve : y^2=x^3+F*x) (coord : (a : ℚ)*F=b*x^2) :
    d.natAbs ∣ (a*b*(a+b)^2).natAbs := by
  apply commonRep (by decide : 4 ≠ 0) hd hN hs (w := (b : ℚ)*y/F)
  push_cast
  exact quartic_representative hF hx curve coord

theorem quadratic_dvd {a b d A B : ℤ} {F s x y : ℚ} (hd : Reduced 2 d)
    (hN : b*(a^3+A*a*b^2+B*b^3) ≠ 0) (hs : F = d*s^2)
    (curve : F*y^2=x^3+A*x+B) (coord : (a : ℚ)=b*x) :
    d.natAbs ∣ (b*(a^3+A*a*b^2+B*b^3)).natAbs := by
  apply commonRep (by decide : 2 ≠ 0) hd hN hs (w := (b : ℚ)^2*y)
  push_cast
  exact quadratic_representative curve coord

#print axioms sextic_dvd
#print axioms quartic_dvd
#print axioms quadratic_dvd

#print axioms sextic_representative
#print axioms quartic_representative
#print axioms quadratic_representative
#print axioms abs_dvd_of_quotient_power

end EffectiveHeights.TwistClass

