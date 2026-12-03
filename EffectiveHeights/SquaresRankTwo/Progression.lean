module

public import EffectiveHeights.SquaresRankTwo.Reduction
public import EffectiveHeights.SquaresRankTwo.ProgressionValuation
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A group progression of finite doubles on a congruent-number curve
cannot have pairwise distinct abscissae in arithmetic progression. The group
and valuation proof is adapted from the same owner's earlier attack on squares of squares. -/

@[expose] public section

namespace EffectiveHeights.Squares22

open WeierstrassCurve.Affine WeierstrassCurve.Affine.Point

local notation "E" => congruentCurve

/-- The abscissa of a finite group point. All assertions using it at a group
point supply finiteness. -/
noncomputable def X {b : ℚ} (P : (E b).Point) : ℚ := P.xRep 0

def IsDouble {b : ℚ} (P : (E b).Point) : Prop := ∃ R, P = R+R

/-- Any of the three positions may be the arithmetic midpoint. -/
def InAP (a p c : ℚ) : Prop := a+c=2*p ∨ p+c=2*a ∨ a+p=2*c

@[simp] private theorem x_some {b x y : ℚ} (h : (E b).Nonsingular x y) :
    X (Point.some x y h) = x := rfl

@[simp] theorem x_neg {b : ℚ} (P : (E b).Point) : X (-P) = X P := by
  cases P <;> rfl

private theorem affine_coordinates {b : ℚ} {P : (E b).Point} (h : P ≠ 0) :
    ∃ (x y : ℚ) (f : (E b).Nonsingular x y), P = Point.some x y f := by
  cases P with
  | zero => exact (h rfl).elim
  | some x y f => exact ⟨x, y, f, rfl⟩

private theorem equation {b x y : ℚ} (h : (E b).Nonsingular x y) :
    y^2 = x^3 - b^2*x := by
  have f := ((E b).equation_iff x y).mp h.1
  simp [congruentCurve] at f
  linear_combination f

private theorem negY_eq {b x y : ℚ} : (E b).negY x y = -y := by
  simp [negY, congruentCurve]

private theorem doubling_numerator {b x y : ℚ} (h : (E b).Nonsingular x y)
    (finite : Point.some x y h + Point.some x y h ≠ 0) :
    (x^2+b^2)^2 = 4*y^2*X (Point.some x y h + Point.some x y h) := by
  have hy : y ≠ 0 := by
    intro hy
    apply finite
    apply add_self_of_Y_eq
    rw [negY_eq, hy, _root_.neg_zero]
  have hnotNeg : y ≠ (E b).negY x y := by
    rw [negY_eq]
    intro he
    apply hy
    linarith
  have hx : X (Point.some x y h + Point.some x y h) =
      ((3*x^2-b^2)/(2*y))^2 - 2*x := by
    rw [add_self_of_Y_ne hnotNeg, x_some, addX, slope_of_Y_ne rfl hnotNeg]
    simp [congruentCurve]
    ring_nf
  rw [hx]
  have cancel : 4*y^2*((3*x^2-b^2)/(2*y))^2 = (3*x^2-b^2)^2 := by
    rw [div_pow]
    field_simp [hy]
    ring
  linear_combination -cancel + 8*x*(equation h)

/-- The three split square tests for a finite double. -/
theorem finite_double_squares {b : ℚ} (hb : b ≠ 0) {P : (E b).Point}
    (doubled : IsDouble P) (finite : P ≠ 0) :
    X P ≠ 0 ∧ IsSquare (X P) ∧ IsSquare (X P-b) ∧ IsSquare (X P+b) := by
  obtain ⟨R, rfl⟩ := doubled
  have r0 : R ≠ 0 := by
    intro h
    exact finite (by simp [h])
  obtain ⟨x, y, h, rfl⟩ := affine_coordinates r0
  have hy : y ≠ 0 := by
    intro h0
    apply finite
    apply add_self_of_Y_eq
    show y = (E b).negY x y
    simp only [negY_eq, h0, _root_.neg_zero]
  have eq := equation h
  have dbl := doubling_numerator h finite
  let u := X (Point.some x y h + Point.some x y h)
  have denom : (2*y)^2 ≠ 0 := pow_ne_zero 2 (mul_ne_zero (by norm_num) hy)
  have s0 : u = ((x^2+b^2)/(2*y))^2 := by
    rw [div_pow, eq_div_iff denom]
    dsimp [u]
    linear_combination -dbl
  have sm : u-b = ((x^2-2*b*x-b^2)/(2*y))^2 := by
    rw [div_pow, eq_div_iff denom]
    dsimp [u]
    linear_combination -dbl - 4*b*eq
  have sp : u+b = ((x^2+2*b*x-b^2)/(2*y))^2 := by
    rw [div_pow, eq_div_iff denom]
    dsimp [u]
    linear_combination -dbl + 4*b*eq
  refine ⟨?_, isSquare_iff_exists_sq _ |>.mpr ⟨_, s0⟩,
    isSquare_iff_exists_sq _ |>.mpr ⟨_, sm⟩, isSquare_iff_exists_sq _ |>.mpr ⟨_, sp⟩⟩
  change u ≠ 0
  rw [s0]
  exact pow_ne_zero 2 (div_ne_zero (by positivity) (mul_ne_zero (by norm_num) hy))

private theorem chord {b u v p q : ℚ} {hp : (E b).Nonsingular u p}
    {hq : (E b).Nonsingular v q} (different : u ≠ v) :
    X (Point.some u p hp + Point.some v q hq)*(u-v)^2 =
      (p-q)^2-(u+v)*(u-v)^2 := by
  rw [add_of_X_ne different, x_some, addX, slope_of_X_ne different]
  simp [congruentCurve]
  field_simp [sub_ne_zero.mpr different]
  ring

private theorem algebraic_progression_excluded {b u v p q xm xp : ℚ}
    (hb : b ≠ 0) (hu : u ≠ 0) (hv : v ≠ 0)
    (su : IsSquare u) (sv : IsSquare v) (sm : IsSquare (u-b)) (sp : IsSquare (u+b))
    (ep : p^2=u^3-b^2*u) (eq : q^2=v^3-b^2*v)
    (sum : (xp+xm)*(u-v)^2=2*(u+v)*(u*v-b^2))
    (diff : (xp-xm)*(u-v)^2= -4*p*q) (ap : InAP xm u xp) : False := by
  let k := b/u
  let z := v/u
  have bk : b = k*u := (div_mul_cancel₀ _ hu).symm
  have vz : v = z*u := (div_mul_cancel₀ _ hu).symm
  have zk : z ≠ 0 := div_ne_zero hv hu
  have sz : IsSquare z := sv.div su
  have kp : IsSquare (1+k) := by
    rw [show 1+k = (u+b)/u by dsimp [k]; field_simp [hu]]
    exact sp.div su
  have km : IsSquare (1-k) := by
    rw [show 1-k = (u-b)/u by dsimp [k]; field_simp [hu]]
    exact sm.div su
  have vk := val_three_of_square_neighbors (div_ne_zero hb hu) kp km
  let T := z*(3-k^2)-(1+k^2)
  have ce : (2*u^3) ≠ 0 := mul_ne_zero (by norm_num) (pow_ne_zero 3 hu)
  have shift : (xp+xm-2*u)*(u-v)^2 = (2*u^3)*T := by
    calc
      _ = 2*(u+v)*(u*v-b^2)-2*u*(u-v)^2 := by linear_combination sum
      _ = _ := by rw [bk, vz]; unfold T; ring
  rcases ap with center | endCases
  · have zero : xp+xm-2*u = 0 := by linear_combination center
    rw [zero, zero_mul] at shift
    exact midpoint_residual_excluded vk zk sz
      (sub_eq_zero.mp ((mul_eq_zero.mp shift.symm).resolve_left ce))
  · have sq_shift : (xp+xm-2*u)^2 = 9*(xp-xm)^2 := by
      rcases endCases with h | h
      · rw [show xp+xm-2*u = 3*(xp-xm) by linear_combination -2*h]
        ring
      · rw [show xp+xm-2*u = -3*(xp-xm) by linear_combination -2*h]
        ring
    have H : (2*u^3)^2*T^2 = (2*u^3)^2*(36*z*(1-k^2)*(z^2-k^2)) := by
      calc
        _ = ((xp+xm-2*u)*(u-v)^2)^2 := by rw [shift]; ring
        _ = 9*((xp-xm)*(u-v)^2)^2 := by rw [mul_pow, mul_pow, sq_shift]; ring
        _ = _ := by rw [diff, mul_pow, mul_pow, ep, eq, bk, vz]; ring
    exact endpoint_residual_excluded vk zk sz (mul_left_cancel₀ (pow_ne_zero 2 ce) H)

private theorem double_pair_no_ap {b : ℚ} (hb : b ≠ 0) {P Q : (E b).Point}
    (pd : IsDouble P) (qd : IsDouble Q) (p0 : P ≠ 0) (q0 : Q ≠ 0)
    (minus0 : P-Q ≠ 0) (plus0 : P+Q ≠ 0)
    (ap : InAP (X (P-Q)) (X P) (X (P+Q))) : False := by
  obtain ⟨u, p, hu, rfl⟩ := affine_coordinates p0
  obtain ⟨v, q, hv, rfl⟩ := affine_coordinates q0
  have uv : u ≠ v := by
    intro e
    rcases (Point.X_eq_iff (h₁ := hu) (h₂ := hv)).mp e with e | e
    · exact minus0 (sub_eq_zero.mpr e)
    · exact plus0 (by rw [e, neg_add_cancel])
  obtain ⟨u0, su, sm, sp⟩ := finite_double_squares hb pd p0
  obtain ⟨v0, sv, _, _⟩ := finite_double_squares hb qd q0
  simp only [x_some] at u0 su sm sp v0 sv ap
  have plus := chord (hp := hu) (hq := hv) uv
  have minus : X (Point.some u p hu - Point.some v q hv)*(u-v)^2 =
      (p+q)^2-(u+v)*(u-v)^2 := by
    rw [sub_eq_add_neg, neg_some]
    simpa only [negY_eq, sub_neg_eq_add] using
      chord (hp := hu) (hq := ((nonsingular_neg ..).mpr hv)) uv
  refine algebraic_progression_excluded hb u0 v0 su sv sm sp (equation hu) (equation hv) ?_ ?_ ap
  · linear_combination plus + minus + 2*(equation hu) + 2*(equation hv)
  · linear_combination plus - minus

/-- The obstruction in the actual affine group, with any ordering of the
three distinct abscissae. The group midpoint and one endpoint being doubles
already force the remaining endpoint to be a double under the proposed relation. -/
theorem no_group_progression {b : ℚ} (hb : b ≠ 0) {A P C : (E b).Point}
    (pd : IsDouble P) (cd : IsDouble C) (a0 : A ≠ 0) (p0 : P ≠ 0) (c0 : C ≠ 0)
    (different : X C ≠ X P) (ap : InAP (X A) (X P) (X C)) : A+C ≠ P+P := by
  intro rel
  let Q := C-P
  have pq : P+Q = C := by dsimp [Q]; abel
  have pm : P-Q = A := by
    calc
      P-Q = (P+P)-C := by dsimp [Q]; abel
      _ = A := by rw [← rel, add_sub_cancel_right]
  have q0 : Q ≠ 0 := fun h => different (congrArg X (sub_eq_zero.mp h))
  have qd : IsDouble Q := by
    obtain ⟨U, hU⟩ := cd
    obtain ⟨V, hV⟩ := pd
    refine ⟨U-V, ?_⟩
    dsimp [Q]
    rw [hU, hV]
    abel
  exact double_pair_no_ap hb pd qd p0 q0 (pm ▸ a0) (pq ▸ c0) (by rwa [pm, pq])

/-- The three positive squares on a physical line of the board. -/
def PositiveSplit (b x : ℚ) : Prop :=
  (0 < x ∧ IsSquare x) ∧ (0 < x-b ∧ IsSquare (x-b)) ∧ (0 < x+b ∧ IsSquare (x+b))

private theorem pos_root {t : ℚ} (h : 0 < t ∧ IsSquare t) : ∃ r : ℚ, 0 < r ∧ t=r^2 := by
  obtain ⟨r, hr⟩ := h.2.exists_sq
  refine ⟨|r|, abs_pos.mpr ?_, by rwa [sq_abs]⟩
  intro zero
  exact h.1.ne' (by simp [hr,zero])

/-- Every ordinate above a line of three positive squares is a rational double. -/
theorem double_of_positive_split {b x y : ℚ} (hb : b ≠ 0) (split : PositiveSplit b x)
    (hy : (E b).Nonsingular x y) : IsDouble (Point.some x y hy) := by
  obtain ⟨p, pp, hp⟩ := pos_root split.1
  obtain ⟨q, qp, hq⟩ := pos_root split.2.1
  obtain ⟨r, rp, hr⟩ := pos_root split.2.2
  let u := (p+q)*(p+r)
  let v := u*(q+r)
  have vm : 0 < v := by dsimp [v,u]; positivity
  have um : u-b=(q+p)*(q+r) := by dsimp [u]; linear_combination hq-hp
  have up : u+b=(r+p)*(r+q) := by dsimp [u]; linear_combination hr-hp
  have he : v^2=u^3-b^2*u := by
    calc
      _ = u*(u-b)*(u+b) := by rw [um, up]; dsimp [v,u]; ring
      _ = _ := by ring
  have ds : u^2+b^2=2*p*v := by
    calc
      _ = u^2-(p^2-q^2)*(p^2-r^2) := by
        rw [show p^2-q^2=b by linear_combination hq-hp,
          show p^2-r^2= -b by linear_combination hr-hp]
        ring
      _ = _ := by dsimp [u,v]; ring
  let R := Point.some u v (congruent_smooth he (Or.inl hb))
  have rn : R+R ≠ 0 := by
    unfold R
    rw [add_self_of_Y_ne (show v ≠ (E b).negY u v by rw [negY_eq]; linarith)]
    exact some_ne_zero _
  have num : (u^2+b^2)^2=4*v^2*X (R+R) := doubling_numerator _ rn
  have xr : x = X (R+R) := by
    apply mul_left_cancel₀ (mul_ne_zero (by norm_num : (4 : ℚ) ≠ 0) (pow_ne_zero 2 vm.ne'))
    rw [← num, ds, hp]
    ring
  obtain ⟨z, w, h, hh⟩ := affine_coordinates rn
  rw [hh, x_some] at xr
  have sign : Point.some x y hy = R+R ∨
      Point.some x y hy = -(R+R) := by
    rw [hh]
    exact Point.X_eq_iff.mp xr
  rcases sign with plus | minus
  · exact ⟨R, plus⟩
  · exact ⟨-R, by rw [minus, neg_add]⟩

end EffectiveHeights.Squares22
