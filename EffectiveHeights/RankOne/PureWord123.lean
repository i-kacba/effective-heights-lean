import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! The four pure sign tests for indices (1,2,3) from the owner's earlier
cube attack. Coefficient lists are in ascending order. -/

namespace EffectiveHeights.RankOne.PureWord123

def evalRat (x : ℚ) : List ℤ → ℚ
  | [] => 0
  | c::cs => (c : ℚ) + x * evalRat x cs

def homogeneous {R : Type*} [Ring R] (u v : R) : List ℤ → R
  | [] => 0
  | c::cs => (c : R) * v^cs.length + u * homogeneous u v cs

theorem map_homogeneous {R S : Type*} [Ring R] [Ring S] (f : R →+* S) (u v : R)
    (cs : List ℤ) :
    f (homogeneous u v cs) = homogeneous (f u) (f v) cs := by
  induction cs with
  | nil => simp [homogeneous]
  | cons c cs ih => simp [homogeneous,ih]

theorem homogeneous_eval (u v : ℚ) (hv : v ≠ 0) (c : ℤ) (cs : List ℤ) :
    homogeneous u v (c::cs) = v^cs.length * evalRat (u/v) (c::cs) := by
  induction cs generalizing c with
  | nil => simp [homogeneous,evalRat]
  | cons b tail ih =>
    change (c : ℚ)*v^(b::tail).length + u*homogeneous u v (b::tail) =
      v^(b::tail).length*((c : ℚ)+(u/v)*evalRat (u/v) (b::tail))
    rw [ih b]
    simp only [List.length_cons, pow_succ]
    field_simp

/-- A projective root test over a residue field excludes rational roots.
Using homogeneous coordinates also checks roots whose denominator vanishes
at the tested prime. -/
theorem no_rational_root_of_test {p : ℕ} (hp : 1 < p) (c : ℤ) (cs : List ℤ)
    (test : ∀ u v : ZMod p, u ≠ 0 ∨ v ≠ 0 → homogeneous u v (c::cs) ≠ 0)
    (q : ℚ) : evalRat q (c::cs) ≠ 0 := by
  intro h
  have hd : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_nz
  have hz : homogeneous (q.num : ℤ) (q.den : ℤ) (c::cs) = 0 := by
    have H := map_homogeneous (Int.castRingHom ℚ) q.num (q.den : ℤ) (c::cs)
    simp only [Int.coe_castRingHom, Int.cast_natCast, homogeneous_eval _ _ hd,
      Rat.num_div_den, h, mul_zero] at H
    exact_mod_cast H
  have hnonzero : (q.num : ZMod p) ≠ 0 ∨ (q.den : ZMod p) ≠ 0 := by
    by_contra! hz'
    have hnum := (ZMod.intCast_zmod_eq_zero_iff_dvd q.num p).mp hz'.1
    have hden := (ZMod.natCast_eq_zero_iff q.den p).mp hz'.2
    have h := Nat.dvd_gcd (Int.natCast_dvd.mp hnum) hden
    have ha : p ∣ 1 := q.reduced.gcd_eq_one ▸ h
    exact (Nat.ne_of_gt hp) (Nat.dvd_one.mp ha)
  apply test _ _ hnonzero
  simpa only [hz,map_zero,Int.coe_castRingHom,Int.cast_natCast] using
    (map_homogeneous (Int.castRingHom (ZMod p)) q.num (q.den : ℤ) (c::cs)).symm

def nn : List ℤ := [-4096,-15360,-15360,10240,-4272,1092,17]
def np : List ℤ := [2048,-6144,7680,928,4512,-222,5]
def pn : List ℤ := [256,832,1248,-56,1]
def pp : List ℤ := [64,-96,84,1]

theorem nn_noRoot (q : ℚ) : evalRat q nn ≠ 0 :=
  no_rational_root_of_test (p := 5) (by decide) _ _ (by decide +kernel) q

theorem np_noRoot (q : ℚ) : evalRat q np ≠ 0 :=
  no_rational_root_of_test (p := 7) (by decide) _ _ (by decide +kernel) q

theorem pn_noRoot (q : ℚ) : evalRat q pn ≠ 0 :=
  no_rational_root_of_test (p := 7) (by decide) _ _ (by decide +kernel) q

theorem pp_noRoot (q : ℚ) : evalRat q pp ≠ 0 :=
  no_rational_root_of_test (p := 5) (by decide) _ _ (by decide +kernel) q

def B (t : ℚ) := t^2+20*t-8
def C (t : ℚ) := t^4+220*t^3-1776*t^2-320*t-512
def V₂ (t : ℚ) := B t/(8*(t+1)^2)
def V₃ (t : ℚ) := C t/(27*t*(t+4)^3)

def trace (t e h : ℚ) :=
  1+(t+1)*(e*V₂ t+h*V₃ t+e*h*V₂ t*V₃ t)

def cleared (t e h : ℚ) :=
  216*t*(t+1)*(t+4)^3 + e*27*t*(t+4)^3*B t +
    h*8*(t+1)^2*C t + e*h*B t*C t

theorem trace_clears (t e h : ℚ) (ht : t ≠ 0) (h1 : t+1 ≠ 0) (h4 : t+4 ≠ 0) :
    216*t*(t+1)*(t+4)^3*trace t e h = cleared t e h := by
  unfold trace V₂ V₃ cleared
  field_simp
  ring

theorem signed_cleared (t : ℚ) :
    cleared t (-1) (-1) = -2 * evalRat t nn ∧
    cleared t (-1) 1 = -4 * evalRat t np ∧
    cleared t 1 (-1) = 18*t*(t+4)*evalRat t pn ∧
    cleared t 1 1 = 36*t*(t+4)*(t-2)*evalRat t pp := by
  unfold cleared B C nn np pn pp
  simp only [evalRat]
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

/-- Exact rational elimination of the four normalized trace equations for
(1,2,3), once the point multiples have these ordinates. -/
theorem only_normalized_trace_123 {t e h : ℚ} (ht : t ≠ 0) (h1 : t+1 ≠ 0) (h4 : t+4 ≠ 0)
    (he : e = -1 ∨ e = 1) (hh : h = -1 ∨ h = 1) (hz : trace t e h = 0) :
    t = 2 ∧ e = 1 ∧ h = 1 := by
  have hzero := trace_clears t e h ht h1 h4
  rw [hz,mul_zero] at hzero
  obtain ⟨hnn,hnp,hpn,hpp⟩ := signed_cleared t
  rcases he with rfl|rfl <;> rcases hh with rfl|rfl
  · exact (mul_ne_zero (by norm_num) (nn_noRoot t) (hnn ▸ hzero.symm)).elim
  · exact (mul_ne_zero (by norm_num) (np_noRoot t) (hnp ▸ hzero.symm)).elim
  · rw [hpn] at hzero
    exact (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) ht) h4)
      (pn_noRoot t) hzero.symm).elim
  · rw [hpp] at hzero
    have ht2 : t-2 = 0 := by
      by_contra hn
      exact mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) ht) h4) hn)
        (pp_noRoot t) hzero.symm
    exact ⟨sub_eq_zero.mp ht2,rfl,rfl⟩

#print axioms no_rational_root_of_test
#print axioms signed_cleared
#print axioms only_normalized_trace_123

end EffectiveHeights.RankOne.PureWord123

