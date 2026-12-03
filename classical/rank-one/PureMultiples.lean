import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Point
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The normalized multiplication recurrence on a short Mordell model.
The recurrence uses the affine group law. Its rational specializations have
no poles when the starting point has infinite order. -/

namespace EffectiveHeights.RankOne.PureMultiples

open WeierstrassCurve.Affine

def curve (k : ℚ) : WeierstrassCurve.Affine ℚ := ⟨0, 0, 0, 0, k⟩

abbrev Point (k : ℚ) := (curve k).Point

def coordinates {k : ℚ} : Point k → Option (ℚ × ℚ)
  | .zero => none
  | .some x y _ => some (x, y)

def InfiniteOrder {k : ℚ} (P : Point k) : Prop :=
  ∀ n : ℕ, 0 < n → n • P ≠ 0

def step (t u s : ℚ) : ℚ × ℚ :=
  let u' := (t+1)/t*s^2-u-1
  (u', s*(1-u')-1)

/-- The normalized pair for [(n+1)]G is (ratios t n). -/
def ratios (t : ℚ) : ℕ → ℚ × ℚ
  | 0 => (1, 1)
  | n+1 =>
    let (u, v) := ratios t n
    let s := if n = 0 then 3*t/(2*(t+1)) else (v-1)/(u-1)
    step t u s

private theorem double_coordinates {k x y : ℚ} (hy : y ≠ 0) (h : (curve k).Nonsingular x y) :
    let l := 3*x^2/(2*y)
    let X := l^2-2*x
    coordinates (Point.some x y h + Point.some x y h) = some (X,l*(x-X)-y) := by
  dsimp
  have hn : y ≠ (curve k).negY x y := by
    intro he
    apply hy
    simp [curve, negY] at he
    linear_combination he / 2
  rw [Point.add_self_of_Y_ne hn]
  have hn' : y ≠ -y := by simpa [negY, curve] using hn
  simp [coordinates, slope, addX, addY, negAddY, negY, curve, hn']
  constructor <;> ring

private theorem secant_coordinates {k x y X Y : ℚ} (hne : x ≠ X)
    (h : (curve k).Nonsingular x y) (H : (curve k).Nonsingular X Y) :
    let l := (Y-y)/(X-x)
    let X' := l^2-x-X
    coordinates (Point.some x y h + Point.some X Y H) = some (X',l*(x-X')-y) := by
  dsimp
  rw [Point.add_of_X_ne hne]
  have hs : (y-Y)/(x-X) = (Y-y)/(X-x) := by
    field_simp [sub_ne_zero.mpr hne, sub_ne_zero.mpr hne.symm]
    ring
  simp [coordinates, slope, addX, addY, negAddY, negY, curve, hne, hs]
  ring

theorem coordinates_neg {k : ℚ} (P : Point k) :
    coordinates (-P) = (coordinates P).map (fun (x,y) => (x,-y)) := by
  cases P with
  | zero => rfl
  | some x y h =>
    rw [Point.neg_some]
    simp [coordinates, curve, negY]

theorem affine_nonzero {k x y : ℚ} (h : (curve k).Nonsingular x y)
    (hG : InfiniteOrder (Point.some x y h)) : x ≠ 0 ∧ y ≠ 0 := by
  constructor
  · intro hx
    subst x
    have hg : y ≠ 0 := by
      intro hy
      subst y
      simp [nonsingular_iff, curve] at h
    have hd := double_coordinates hg h
    simp at hd
    have he : Point.some 0 y h + Point.some 0 y h = - Point.some 0 y h := by
      cases hs : Point.some 0 y h + Point.some 0 y h with
      | zero => simp [hs, coordinates] at hd
      | some x' y' H =>
        rw [hs] at hd
        simp only [coordinates, Option.some.injEq, Prod.mk.injEq] at hd
        obtain ⟨rfl,rfl⟩ := hd
        rw [Point.neg_some]
        simp [curve, negY]
    apply hG 3 (by decide)
    rw [show (3 : ℕ) = 2+1 by decide, add_nsmul, one_nsmul, two_nsmul, he, neg_add_cancel]
  · intro hy
    subst y
    apply hG 2 (by decide)
    rw [two_nsmul, Point.add_self_of_Y_eq (by simp [curve,negY])]

private theorem multiple_abscissa_ne {k x y X Y : ℚ}
    {h : (curve k).Nonsingular x y} {H : (curve k).Nonsingular X Y}
    {n : ℕ} (hn : 2 ≤ n) (hG : InfiniteOrder (Point.some x y h))
    (hP : n • (Point.some x y h) = Point.some X Y H) :
    x ≠ X := by
  intro hx
  rcases Point.X_eq_iff.mp hx with he | he
  · apply hG (n-1) (by omega)
    have hz := congrArg (fun j : ℕ => j • Point.some x y h)
      (show n-1+1 = n by omega)
    rw [add_nsmul, one_nsmul, hP, ← he] at hz
    exact add_right_cancel (hz.trans (zero_add _).symm)
  · apply hG (n+1) (by omega)
    rw [add_nsmul, one_nsmul, hP, he, add_neg_cancel]

private theorem scaled_square {x y k : ℚ} (hx : x ≠ 0) (hk : k ≠ 0)
    (h : y^2=x^3+k) :
    (y/x)^2 = x*((x^3/k+1)/(x^3/k)) := by
  field_simp
  linear_combination h

private theorem scaled_tangent {x y k : ℚ} (hx : x ≠ 0) (hy : y ≠ 0) (hk : k ≠ 0)
    (h : y^2=x^3+k) :
    x^3/k+1 ≠ 0 ∧ 3*x^2/(2*y) = (y/x)*(3*(x^3/k)/(2*(x^3/k+1))) := by
  have hh : x^3/k+1 = y^2/k := by rw [h, add_div, div_self hk]
  rw [hh]
  constructor
  · exact div_ne_zero (pow_ne_zero _ hy) hk
  · field_simp

private theorem scaled_secant {x y u v : ℚ} :
    (y*v-y)/(x*u-x) = (y/x)*((v-1)/(u-1)) := by
  rw [show y*v-y = y*(v-1) by ring, show x*u-x = x*(u-1) by ring]
  exact mul_div_mul_comm ..

private theorem multiple_coordinates_of_regular {k x y : ℚ} (hk : k ≠ 0) (h : (curve k).Nonsingular x y)
    (hx : x ≠ 0) (hy : y ≠ 0)
    (hreg : InfiniteOrder (Point.some x y h) ∨ ∀ i, 0 < i → (ratios (x^3/k) i).1 ≠ 1)
    (n : ℕ) :
    let t := x^3/k
    let R := ratios t n
    coordinates ((n+1) • Point.some x y h) = some (x*R.1,y*R.2) := by
  have hcurve : y^2 = x^3+k := by
    simpa [curve, equation_iff] using h.1
  have hsquare := scaled_square hx hk hcurve
  have htangent := (scaled_tangent hx hy hk hcurve).2
  let G := Point.some x y h
  let t := x^3/k
  have scale (u s : ℚ) :
      let l := y/x*s
      let X := l^2-x-x*u
      (X,l*(x-X)-y) = (x*(step t u s).1,y*(step t u s).2) := by
    dsimp [step]
    have hX : (y/x*s)^2-x-x*u = x*((t+1)/t*s^2-u-1) := by
      rw [mul_pow, hsquare]
      change x*((t+1)/t)*s^2-x-x*u = _
      ring
    rw [hX]
    congr 1
    field_simp
  change coordinates ((n+1) • G) = some (x*(ratios t n).1,y*(ratios t n).2)
  induction n with
  | zero => simp [G, ratios, coordinates]
  | succ n ih =>
    rw [show n+1+1 = 1+(n+1) by omega, add_nsmul, one_nsmul]
    cases n with
    | zero =>
      simp only [Nat.zero_add, one_nsmul]
      rw [double_coordinates hy h, htangent]
      simpa [ratios, G, two_mul, sub_sub] using congrArg some (scale 1 (3*t/(2*(t+1))))
    | succ m =>
      let R := ratios t (m+1)
      have hr : coordinates ((m+1+1) • G) = some (x*R.1,y*R.2) := ih
      cases hP : (m+1+1) • G with
      | zero => simp [hP, coordinates] at hr
      | some X Y H =>
        rw [hP] at hr
        simp only [coordinates, Option.some.injEq, Prod.mk.injEq] at hr
        obtain ⟨rfl,rfl⟩ := hr
        have hne : x ≠ x*R.1 := by
          rcases hreg with hG | hr
          · exact multiple_abscissa_ne (by omega : 2 ≤ m+1+1) hG hP
          · intro he
            apply hr (m+1) (by omega)
            exact mul_left_cancel₀ hx (by simpa only [mul_one,R,t] using he.symm)
        rw [secant_coordinates hne h H, scaled_secant]
        simpa [ratios, G, R] using congrArg some (scale R.1 ((R.2-1)/(R.1-1)))

theorem multiple_coordinates {k x y : ℚ} (hk : k ≠ 0) (h : (curve k).Nonsingular x y)
    (hG : InfiniteOrder (Point.some x y h)) (n : ℕ) :
    let t := x^3/k
    let R := ratios t n
    coordinates ((n+1) • Point.some x y h) = some (x*R.1,y*R.2) := by
  obtain ⟨hx,hy⟩ := affine_nonzero h hG
  exact multiple_coordinates_of_regular hk h hx hy (Or.inl hG) n

theorem infiniteOrder_of_regular_ratios {k x y : ℚ} (hk : k ≠ 0)
    (h : (curve k).Nonsingular x y) (hx : x ≠ 0) (hy : y ≠ 0)
    (hr : ∀ i, 0 < i → (ratios (x^3/k) i).1 ≠ 1) :
    InfiniteOrder (Point.some x y h) := by
  intro n hn hz
  have H := multiple_coordinates_of_regular hk h hx hy (Or.inr hr) (n-1)
  dsimp only at H
  rw [show n-1+1=n by omega,hz] at H
  cases H

theorem ratio_abscissa_ne_one {k x y : ℚ} (hk : k ≠ 0) (h : (curve k).Nonsingular x y)
    (hG : InfiniteOrder (Point.some x y h)) (n : ℕ) :
    (ratios (x^3/k) (n+1)).1 ≠ 1 := by
  have hr := multiple_coordinates hk h hG (n+1)
  let R := ratios (x^3/k) (n+1)
  change coordinates ((n+1+1) • Point.some x y h) = some (x*R.1,y*R.2) at hr
  cases hP : (n+1+1) • Point.some x y h with
  | zero => simp [hP, coordinates] at hr
  | some X Y H =>
    rw [hP] at hr
    simp only [coordinates, Option.some.injEq, Prod.mk.injEq] at hr
    obtain ⟨rfl,rfl⟩ := hr
    have hn := multiple_abscissa_ne (by omega : 2 ≤ n+1+1) hG hP
    exact fun e => hn (by rw [show R.1 = 1 from e, mul_one])

theorem ratio_abscissa_ne_zero {k x y : ℚ} (hk : k ≠ 0) (h : (curve k).Nonsingular x y)
    (hG : InfiniteOrder (Point.some x y h)) (n : ℕ) :
    (ratios (x^3/k) n).1 ≠ 0 := by
  have hi : InfiniteOrder ((n+1) • Point.some x y h) := by
    intro j hj
    rw [smul_smul]
    exact hG _ (Nat.mul_pos hj (by omega))
  have hr := multiple_coordinates hk h hG n
  let R := ratios (x^3/k) n
  change coordinates ((n+1) • Point.some x y h) = some (x*R.1,y*R.2) at hr
  cases hP : (n+1) • Point.some x y h with
  | zero => simp [hP, coordinates] at hr
  | some X Y H =>
    rw [hP] at hi hr
    simp only [coordinates, Option.some.injEq, Prod.mk.injEq] at hr
    obtain ⟨rfl,rfl⟩ := hr
    exact fun e => (affine_nonzero H hi).1 (by rw [show R.1 = 0 from e, mul_zero])

theorem doubling_x_ratio {t : ℚ} (_ht : t ≠ 0) (h1 : t+1 ≠ 0) :
    (ratios t 1).1 = (t-8)/(4*(t+1)) := by
  simp [ratios, step]
  field_simp [h1]
  ring

theorem parameter_regular {k x y : ℚ} (hk : k ≠ 0) (h : (curve k).Nonsingular x y)
    (hG : InfiniteOrder (Point.some x y h)) :
    let t := x^3/k
    t ≠ 0 ∧ t+1 ≠ 0 ∧ t ≠ 8 ∧ t ≠ -4 := by
  have ⟨hx,hy⟩ := affine_nonzero h hG
  have he : y^2 = x^3+k := by
    simpa [curve, equation_iff] using h.1
  have ht := div_ne_zero (pow_ne_zero 3 hx) hk
  have h1 := (scaled_tangent hx hy hk he).1
  have h2 := doubling_x_ratio ht h1
  refine ⟨ht,h1,?_,?_⟩
  · intro h8
    apply ratio_abscissa_ne_zero hk h hG 1
    rw [h2,h8]
    norm_num
  · intro h4
    apply ratio_abscissa_ne_one hk h hG 0
    rw [h2,h4]
    norm_num

#print axioms multiple_coordinates
#print axioms coordinates_neg
#print axioms parameter_regular

theorem signed_coordinates {k x y : ℚ} (hk : k ≠ 0) (h : (curve k).Nonsingular x y)
    (hG : InfiniteOrder (Point.some x y h)) {n : ℤ} (hn : n ≠ 0) :
    let R := ratios (x^3/k) (n.natAbs-1)
    coordinates (n • Point.some x y h) = some (x*R.1,(n.sign : ℚ)*(y*R.2)) := by
  cases n with
  | ofNat m =>
    cases m with
    | zero => exact (hn rfl).elim
    | succ m =>
      change coordinates (((m+1 : ℕ) : ℤ) • Point.some x y h) =
        some (x*(ratios (x^3/k) m).1,1*(y*(ratios (x^3/k) m).2))
      rw [natCast_zsmul, one_mul]
      exact multiple_coordinates hk h hG m
  | negSucc m =>
    rw [negSucc_zsmul, coordinates_neg, multiple_coordinates hk h hG m]
    simp

def ordinate {k : ℚ} (P : Point k) : ℚ :=
  ((coordinates P).map Prod.snd).getD 0

theorem pure_packet_trace {k x y : ℚ} (hk : k ≠ 0) (h : (curve k).Nonsingular x y)
    (hG : InfiniteOrder (Point.some x y h))
    {a b c : ℤ} (ha : 0 < a) (hb : 0 < b) (hc : c ≠ 0)
    (hmark : let G := Point.some x y h
      let A := ordinate (a • G)
      let B := ordinate (b • G)
      let C := ordinate (c • G)
      A*B + A*C + B*C = -k) :
    let t := x^3/k
    let U := (ratios t (a.natAbs-1)).2
    let V := (ratios t (b.natAbs-1)).2
    let W := (c.sign : ℚ)*(ratios t (c.natAbs-1)).2
    1+(t+1)*(U*V+U*W+V*W) = 0 := by
  dsimp only at hmark ⊢
  unfold ordinate at hmark
  rw [signed_coordinates hk h hG (ne_of_gt ha), signed_coordinates hk h hG (ne_of_gt hb),
    signed_coordinates hk h hG hc] at hmark
  simp only [Option.map_some,Option.getD_some,Int.sign_eq_one_of_pos ha,
    Int.sign_eq_one_of_pos hb,Int.cast_one,one_mul] at hmark
  have he : y^2 = x^3+k := by
    simpa [curve,equation_iff] using h.1
  have hscale : y^2 = k*(x^3/k+1) := by
    rw [he]
    field_simp
  apply (mul_eq_zero.mp ?_).resolve_left hk
  let t := x^3/k
  let U := (ratios t (a.natAbs-1)).2
  let V := (ratios t (b.natAbs-1)).2
  let W := (c.sign : ℚ)*(ratios t (c.natAbs-1)).2
  change k*(1+(t+1)*(U*V+U*W+V*W)) = 0
  change y*U*(y*V) + y*U*((c.sign : ℚ)*(y*(ratios t (c.natAbs-1)).2)) +
    y*V*((c.sign : ℚ)*(y*(ratios t (c.natAbs-1)).2)) = -k at hmark
  change y^2 = k*(t+1) at hscale
  linear_combination (norm := (dsimp [W]; ring)) hmark - (U*V+U*W+V*W)*hscale

theorem exceptional_ordinates {k x y : ℚ} (hk : k ≠ 0) (h : (curve k).Nonsingular x y)
    (hG : InfiniteOrder (Point.some x y h)) (ht : x^3/k = 2) :
    let G := Point.some x y h
    ∃ s : ℚ, ordinate G = 144*s^3 ∧ ordinate (2 • G) = 72*s^3 ∧
      ordinate (3 • G) = -80*s^3 := by
  dsimp
  have ⟨hx,hy⟩ := affine_nonzero h hG
  have he : y^2 = x^3+k := by
    simpa [curve,equation_iff] using h.1
  have ht' := (div_eq_iff hk).mp ht
  have hs : y = 144*(y/(6*x))^3 := by
    field_simp
    linear_combination 72*(ht' - 2*he)
  have h2 := multiple_coordinates hk h hG 1
  have h3 := multiple_coordinates hk h hG 2
  dsimp at h2 h3
  rw [ht] at h2 h3
  refine ⟨y/(6*x), hs, ?_, ?_⟩
  · unfold ordinate
    rw [h2]
    norm_num [ratios,step]
    linear_combination hs / 2
  · unfold ordinate
    rw [h3]
    change y*(ratios 2 2).2 = _
    have hv : (ratios 2 2).2 = (-5/9 : ℚ) := by norm_num [ratios,step]
    rw [hv]
    linear_combination (-5/9 : ℚ) * hs

#print axioms signed_coordinates
#print axioms pure_packet_trace
#print axioms exceptional_ordinates

theorem order_two_translation {k x y e : ℚ} (h : (curve k).Nonsingular x y)
    (hT : (curve k).Nonsingular e 0) (hne : x ≠ e) :
    coordinates (Point.some x y h + Point.some e 0 hT) =
      some (e*(x+2*e)/(x-e),-3*e^2*y/(x-e)^2) := by
  have hy : y^2 = x^3+k := by
    simpa [curve,equation_iff] using h.1
  have he : 0 = e^3+k := by
    simpa [curve,equation_iff] using hT.1
  have hdiv : (0-y)/(e-x) = y/(x-e) := by
    field_simp [sub_ne_zero.mpr hne,sub_ne_zero.mpr hne.symm]
    ring
  have hX : (y/(x-e))^2-x-e = e*(x+2*e)/(x-e) := by
    field_simp [sub_ne_zero.mpr hne]
    linear_combination (hy-he)
  rw [secant_coordinates hne h hT,hdiv,hX]
  congr 2
  field_simp [sub_ne_zero.mpr hne]
  ring

#print axioms order_two_translation

end EffectiveHeights.RankOne.PureMultiples
