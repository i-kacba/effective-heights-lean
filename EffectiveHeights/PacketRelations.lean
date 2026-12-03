import EffectiveHeights.Packet
import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Point
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-! Exact relations on the three affine marks of a packet. -/

namespace EffectiveHeights

open WeierstrassCurve.Affine

variable {K : Type*} [Field K] [CharZero K]

def mordellModel (B : K) : WeierstrassCurve.Affine K := ⟨0, 0, 0, 0, B⟩

private theorem mordell_nonsingular {B x y : K} (hB : B ≠ 0) (h : y ^ 2 = x ^ 3 + B) :
    (mordellModel B).Nonsingular x y := by
  apply (equation_iff_nonsingular_of_Δ_ne_zero ?_).mp
  · simpa [equation_iff, mordellModel] using h
  · have hΔ : (mordellModel B).Δ = -432 * B ^ 2 := by
      unfold WeierstrassCurve.Δ WeierstrassCurve.b₂ WeierstrassCurve.b₄
        WeierstrassCurve.b₆ WeierstrassCurve.b₈ mordellModel
      ring
    rw [hΔ]
    exact mul_ne_zero (by norm_num) (pow_ne_zero _ hB)

abbrev packetModel (a b c : K) := mordellModel (16 * packetDiscriminant a b c)

def packetMarkA (a b c : K) (h : 16 * packetDiscriminant a b c ≠ 0) : (packetModel a b c).Point :=
  .some _ _ (mordell_nonsingular h (mark_on_curve a b c))

def packetMarkB (a b c : K) (h : 16 * packetDiscriminant a b c ≠ 0) : (packetModel a b c).Point :=
  .some _ _ (mordell_nonsingular h (cyclic_marks_on_curve a b c).1)

def packetMarkC (a b c : K) (h : 16 * packetDiscriminant a b c ≠ 0) : (packetModel a b c).Point :=
  .some _ _ (mordell_nonsingular h (cyclic_marks_on_curve a b c).2)

private def coeff (a b : K) := a ^ 2 + a * b + b ^ 2

private theorem chord_x_ne {a b c : K} (hab : a ≠ b) (hc : c ≠ 0) :
    markX b c ≠ markX c a := by
  intro heq
  apply hab
  have h : (4 * c) * (a - b) = 0 := by
    unfold markX at heq
    linear_combination -heq
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (mul_ne_zero (by norm_num) hc))

private theorem tangent_nonvertical {B x y : K} (hy : y ≠ 0) :
    y ≠ (mordellModel B).negY x y := by
  simp only [negY, mordellModel, zero_mul, sub_zero]
  intro h
  exact (mul_ne_zero (by norm_num : (2 : K) ≠ 0) hy) (by linear_combination h)

variable [DecidableEq K]

private theorem chord_slope {a b c : K} (hab : a ≠ b) (hc : c ≠ 0) :
    (packetModel a b c).slope (markX b c) (markX c a) (markY a b c) (markY b c a) =
      -2 * coeff a b / c := by
  rw [slope_of_X_ne (chord_x_ne hab hc)]
  have hba : b - a ≠ 0 := sub_ne_zero.mpr hab.symm
  have hx : markX b c - markX c a = 4 * (b - a) * c := by unfold markX; ring
  rw [hx]
  unfold markY coeff
  field_simp [hc, hba]
  ring

private theorem tangent_slope {B x y : K} (hy : y ≠ 0) :
    (mordellModel B).slope x x y y = 3 * x ^ 2 / (2 * y) := by
  rw [slope_of_Y_ne rfl (tangent_nonvertical hy)]
  simp only [mordellModel, negY, mul_zero, zero_mul, add_zero, sub_zero]
  congr 1
  ring

/-- On the line `c = a + b` the chord through the first two marks and the tangent
at the third give the same sum in the Weierstrass group. -/
theorem packet_line_relation (a b : K) (ha : a ≠ 0) (hb : b ≠ 0)
    (hab : a ≠ b) (hc : a + b ≠ 0) (hD : 16 * packetDiscriminant a b (a + b) ≠ 0) :
    packetMarkA a b (a + b) hD + packetMarkB a b (a + b) hD =
      2 • packetMarkC a b (a + b) hD := by
  have hyc : markY (a + b) a b = 12 * a * b * (a + b) := by unfold markY; ring
  have hyc0 : markY (a + b) a b ≠ 0 := by
    rw [hyc]
    exact mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) ha) hb) hc
  rw [two_nsmul, packetMarkA, packetMarkB, packetMarkC, Point.add_of_X_ne (chord_x_ne hab hc),
    Point.add_self_of_Y_ne (tangent_nonvertical hyc0), Point.some.injEq]
  have ht : (packetModel a b (a + b)).slope (markX a b) (markX a b)
      (markY (a + b) a b) (markY (a + b) a b) = 2 * a * b / (a + b) := by
    rw [tangent_slope hyc0, hyc]
    unfold markX
    field_simp [ha, hb, hc]
    ring
  rw [chord_slope hab hc, ht]
  constructor <;> simp only [addY, negAddY, addX, negY, mordellModel,
    zero_mul, add_zero, sub_zero, coeff, markX, markY] <;> field_simp [hc] <;> ring

/-- The conic `c(a+b) = a²+ab+b²` gives the chord relation on the smooth open. -/
theorem packet_conic_relation (a b c : K) (hab : a ≠ b) (hc : c ≠ 0)
    (hD : 16 * packetDiscriminant a b c ≠ 0) (hconic : a ^ 2 + a * b + b ^ 2 = c * (a + b)) :
    packetMarkA a b c hD + packetMarkB a b c hD = packetMarkC a b c hD := by
  rw [packetMarkA, packetMarkB, packetMarkC, Point.add_of_X_ne (chord_x_ne hab hc), Point.some.injEq]
  rw [chord_slope hab hc]
  have hs : -2 * coeff a b / c = -2 * (a + b) := by
    unfold coeff
    rw [hconic]
    field_simp [hc]
  rw [hs]
  constructor
  · simp only [addX, mordellModel, zero_mul, add_zero, sub_zero, markX]
    linear_combination 4 * hconic
  · simp only [addY, negAddY, addX, negY, mordellModel, zero_mul, add_zero, sub_zero, markX, markY]
    linear_combination (8 * (a + b) + 8 * b) * hconic

theorem packet_conic_parametrization {R : Type*} [CommRing R] (r s : R) :
    let a := r * (r + s)
    let b := s * (r + s)
    let c := r ^ 2 + r * s + s ^ 2
    a ^ 2 + a * b + b ^ 2 = c * (a + b) ∧
      packetDiscriminant a b c = -(r * s) ^ 3 * c ^ 2 * (4 * r ^ 2 + 7 * r * s + 4 * s ^ 2) := by
  dsimp only
  constructor
  · ring
  · unfold packetDiscriminant
    ring

private theorem mordell_order_three {B x y : K} (hB : B ≠ 0)
    (h : (mordellModel B).Nonsingular x y) (hx : x = 0) : addOrderOf (Point.some x y h) = 3 := by
  subst x
  have : Fact (Nat.Prime 3) := ⟨by decide⟩
  have hy : y ≠ 0 := by
    intro hz
    apply hB
    simpa [hz, equation_iff, mordellModel] using h.1.symm
  have hadd : Point.some 0 y h + Point.some 0 y h = -Point.some 0 y h := by
    rw [Point.add_self_of_Y_ne (tangent_nonvertical hy), Point.neg_some, Point.some.injEq, tangent_slope hy]
    simp [addY, mordellModel, negY]
  exact addOrderOf_eq_prime (by rw [show (3 : ℕ) = 2 + 1 by decide, add_nsmul, two_nsmul, one_nsmul,
    hadd, neg_add_cancel]) (Point.some_ne_zero h)

/-- On the quartic `T² = (a+b)c³`, the chord sum is an affine point with zero
abscissa and has exact order three. -/
theorem packet_quartic_order_three (a b c : K) (hab : a ≠ b) (hc : c ≠ 0)
    (hD : 16 * packetDiscriminant a b c ≠ 0)
    (hquartic : (a ^ 2 + a * b + b ^ 2) ^ 2 = (a + b) * c ^ 3) :
    addOrderOf (packetMarkA a b c hD + packetMarkB a b c hD) = 3 := by
  have hx : (packetModel a b c).addX (markX b c) (markX c a)
      ((packetModel a b c).slope (markX b c) (markX c a) (markY a b c) (markY b c a)) = 0 := by
    rw [chord_slope hab hc]
    simp only [addX, mordellModel, markX, zero_mul, add_zero, sub_zero, coeff]
    field_simp [hc]
    linear_combination 4 * hquartic
  rw [packetMarkA, packetMarkB, Point.add_of_X_ne (chord_x_ne hab hc)]
  exact mordell_order_three hD _ hx

end EffectiveHeights
