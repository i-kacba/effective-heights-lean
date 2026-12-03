import Mathlib.Tactic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank

/-! Arithmetic certificates for the rank-two reduction and the positive orbit test.
    The link to the Mordell group is the written argument in PART2.md. -/
namespace GramConePartTwo

def rows : List (List ℤ) := [
  [1,698746,343019,596002,47607,949375,379317,496899,829237],
  [1,776758,682392,351648,995791,801914,181667,714320,952572]]

def words : List (List ℤ) := [
  [4,-5,1,-7,1,8,-7,2,-2], [9,6,7,2,-20,0,4,-1,5],
  [-2,8,4,10,-5,0,-10,4,11], [-11,-7,2,7,-16,3,6,-4,2],
  [7,-5,0,13,7,0,-1,20,-5], [10,-3,-12,5,-3,-7,-3,-12,11],
  [10,3,10,10,0,7,-11,-17,3], [3,-18,23,-2,3,-14,1,7,-1]]

def dot (u v : List ℤ) : ℤ := (List.zipWith (· * ·) u v).sum

theorem shortWords : words.length = 8 ∧
    words.all (fun w => w.length == 9 && (w.map Int.natAbs).sum ≤ 72 &&
      rows.all (fun a => dot a w % 1000003 == 0)) = true := by decide

theorem independentReductions :
    ((776758 : ℤ) - 698746) % 1000003 ≠ 0 := by decide

def parityMask (w : List ℤ) : Nat :=
  (w.zipIdx.map fun (x,i) => (x.natAbs % 2)*2^i).sum

-- Exhibit an inverse over F₂: the eight parity masks, paired with these
-- eight column masks by parity of the intersection, give the identity.
def dualMasks : List Nat := [142, 239, 90, 39, 172, 13, 10, 101]
def binaryPair (m n : Nat) : Nat :=
  ((List.range 9).filter (fun i => m.testBit i && n.testBit i)).length % 2

theorem independentWordCertificate :
    words.zipIdx.all (fun (w,i) => dualMasks.zipIdx.all (fun (n,j) =>
      binaryPair (parityMask w) n == (if i == j then 1 else 0))) = true := by decide

/-- A common pair of independent reduction rows detects both coordinates. -/
theorem commonReduction {F : Type*} [Field F] {a b c d x y : F}
    (hi : a*d-b*c ≠ 0) (h₁ : a*x+b*y = 0) (h₂ : c*x+d*y = 0) : x = 0 ∧ y = 0 := by
  have hx : (a*d-b*c)*x = 0 := by linear_combination d*h₁-b*h₂
  have hy : (a*d-b*c)*y = 0 := by linear_combination a*h₂-c*h₁
  exact ⟨(mul_eq_zero.mp hx).resolve_left hi, (mul_eq_zero.mp hy).resolve_left hi⟩

theorem eightWordsEscape (v : (Fin 9 → ℚ) →ₗ[ℚ] (Fin 2 → ℚ))
    (rank : Module.finrank ℚ (LinearMap.range v) = 2) (w : Fin 8 → Fin 9 → ℚ)
    (indep : LinearIndependent ℚ w) : ∃ i, v (w i) ≠ 0 := by
  by_contra! hz
  let u : Fin 8 → LinearMap.ker v := fun i => ⟨w i, hz i⟩
  have hu : LinearIndependent ℚ u := LinearIndependent.of_comp (LinearMap.ker v).subtype indep
  have hc := hu.fintype_card_le_finrank
  have hd := v.finrank_range_add_finrank_ker
  simp [rank] at hc hd
  omega

/-- Selected split-place floor beyond the common rational Gram specification.
    Each selected branch has absolute degree weight 1/2. Arithmetic inputs
    are explicitly restricted to a point distinct from the identity. -/
theorem selectedCMFloor {W : Type*} (O w : W) {H depth correction m : ℝ}
    (hne : w ≠ O) (heightFormula : w ≠ O → H = depth + correction)
    (deep : w ≠ O → 3*m/2 ≤ depth) (xi : -(677/1000 : ℝ) ≤ correction) :
    3*m/2 - 677/1000 ≤ H := by
  rw [heightFormula hne]
  linarith [deep hne]

theorem ratio_from_short_word {ell μ h length normQ : ℝ}
    (hμ : 0 < μ) (hl : 0 < length)
    (floorQ : ell^2 * μ ≤ normQ) (upperQ : normQ ≤ length^2 * h) :
    (ell/length)^2 ≤ h/μ := by
  rw [div_pow, div_le_div_iff₀ (sq_pos_of_pos hl) hμ]
  linarith [floorQ.trans upperQ]

theorem archiveThresholds :
    (132118641 : ℝ) < (1000003/87)^2 ∧
    (9776779 : ℝ) < (37/500)*(1000003/87)^2 := by norm_num

theorem rankThreeThreshold : (1000003 : ℕ)^4 > 2*121^6*5421^3 := by decide

theorem orbit_abscissa_product {x y c : ℝ} (hx : 0 < x)
    (he : y^2 = x^3+c^2) :
    (-2*c*x/(y+c)) * (2*c*x/(y-c)) = -4*c^2/x := by
  have hc : (y+c)*(y-c) = x^3 := by nlinarith
  have hn : (y+c)*(y-c) ≠ 0 := by rw [hc]; positivity
  obtain ⟨hp, hm⟩ := mul_ne_zero_iff.mp hn
  field_simp [hp, hm, ne_of_gt hx]
  linear_combination 4*c^2*hc

end GramConePartTwo

