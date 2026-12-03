import EffectiveHeights.RankOne.SmallOrdinate
import EffectiveHeights.RankOne.PureMultiples
import EffectiveHeights.RankOne.PurePacket

/-! The normalized shifted ordinates on the actual rational point group. -/

namespace EffectiveHeights.RankOne.SmallShifted

open PureMultiples (coordinates ordinate InfiniteOrder)

def twoOffset {k : ℚ} (hk : k ≠ 0) (e : ℚ) (he : e^3 = -k) (j : ℕ) : MordellPoint k :=
  if j=0 then 0 else shortPoint k hk e 0 (by linarith only [he])

def threeOffset {k : ℚ} (hk : k ≠ 0) (m : ℚ) (hm : m^2 = k) (j : ℕ) : MordellPoint k :=
  if j=0 then 0 else if j=1 then shortPoint k hk 0 m (by simpa using hm)
    else shortPoint k hk 0 (-m) (by nlinarith only [hm])

structure Scaling (order : ℕ) (q x y k : ℚ) where
  scale : ℚ
  nonzero : scale ≠ 0
  hx : scale^2*x = parameterValue order q*(parameterValue order q+1)
  hy : scale^3*y = parameterValue order q*(parameterValue order q+1)^2
  hk : scale^6*k = (coefficient order).eval q
  param_eq : x^3/k = parameterValue order q

theorem scaling_exists {order : ℕ} {q x y k : ℚ} (h : y^2=x^3+k) (hk : k≠0)
    (hx : x≠0) (hy : y≠0) (ht : x^3/k = parameterValue order q) :
    Nonempty (Scaling order q x y k) := by
  obtain ⟨s,hs,hx',hy',hk'⟩ := normalize_generator_coordinates hk hx hy h
  rw [ht] at hx' hy' hk'
  exact ⟨⟨s,hs,hx',hy',by rw [eval_coefficient]; exact hk',ht⟩⟩

theorem infinite_zsmul {k : ℚ} {P : PureMultiples.Point k} (h : InfiniteOrder P)
    {n : ℤ} (hn : n≠0) : InfiniteOrder (n • P) := by
  intro i hi hz
  cases n with
  | ofNat m =>
    change (m : ℤ) ≠ 0 at hn
    change i • ((m : ℤ) • P) = 0 at hz
    have hm : 0 < m := by omega
    rw [natCast_zsmul,smul_smul] at hz
    exact h _ (Nat.mul_pos hi hm) hz
  | negSucc m =>
    have hneg (A : PureMultiples.Point k) (j : ℕ) : j • (-A) = -(j • A) := by
      induction j with
      | zero => simp
      | succ j ih => rw [succ_nsmul, ih, succ_nsmul, neg_add_rev, add_comm]
    rw [negSucc_zsmul,hneg,neg_eq_zero,smul_smul] at hz
    exact h _ (Nat.mul_pos hi (by omega)) hz

theorem scaled_multiple {order : ℕ} {q x y k : ℚ} (S : Scaling order q x y k)
    (hk : k≠0) (h : (mordell k).Nonsingular x y)
    (hG : InfiniteOrder (WeierstrassCurve.Affine.Point.some x y h)) {n : ℤ} (hn : n≠0) :
    ∃ (X Y : ℚ) (hXY : Y^2=X^3+k),
      n • WeierstrassCurve.Affine.Point.some x y h = shortPoint k hk X Y hXY ∧
      X ≠ 0 ∧ Y ≠ 0 ∧
      S.scale^2*X = xMultiple order q n ∧ S.scale^3*Y = yMultiple order q n := by
  have H := PureMultiples.signed_coordinates hk h hG hn
  let Q : PureMultiples.Point k := n • WeierstrassCurve.Affine.Point.some x y h
  have hN : InfiniteOrder Q := infinite_zsmul hG hn
  change coordinates Q = some
    (x*(PureMultiples.ratios (x^3/k) (n.natAbs-1)).1,
      (n.sign : ℚ)*(y*(PureMultiples.ratios (x^3/k) (n.natAbs-1)).2)) at H
  cases Hn : Q with
  | zero => rw [Hn] at H; cases H
  | some X Y hS =>
    have hXY : Y^2 = X^3+k := by
      simpa [PureMultiples.curve,WeierstrassCurve.Affine.equation_iff] using hS.1
    have ⟨hx,hy⟩ := PureMultiples.affine_nonzero hS (Hn ▸ hN)
    rw [Hn] at H
    simp only [PureMultiples.coordinates,Option.some.injEq,Prod.mk.injEq] at H
    refine ⟨X,Y,hXY,(show Q = _ from Hn.trans (by rfl)),hx,hy,?_ ,?_⟩
    · rw [H.1, ← mul_assoc, S.hx, S.param_eq, ← ratios_agree]
      rfl
    · rw [H.2, S.param_eq, ← ratios_agree]
      dsimp only [yMultiple]
      rw [← S.hy]
      ring

private theorem raw_order_two_scaled (s x y e : ℚ) (hs : s≠0) (hxe : x≠e) :
    s^2*x ≠ s^2*e ∧
    s^3*(-3*e^2*y/(x-e)^2) = -3*(s^2*e)^2*(s^3*y)/(s^2*x-s^2*e)^2 := by
  have hs2 := pow_ne_zero 2 hs
  refine ⟨fun h => hxe (mul_left_cancel₀ hs2 h),?_⟩
  rw [show s^2*x-s^2*e = s^2*(x-e) by ring]
  field_simp [hs,sub_ne_zero.mpr hxe]

private theorem raw_flex_scaled (s y m : ℚ) (hs : s≠0) (hym : y+m≠0) :
    s^3*y+s^3*m ≠ 0 ∧
    s^3*(m*(y-3*m)/(y+m)) = (s^3*m)*(s^3*y-3*(s^3*m))/(s^3*y+s^3*m) := by
  rw [show s^3*y+s^3*m = s^3*(y+m) by ring]
  refine ⟨mul_ne_zero (pow_ne_zero _ hs) hym,?_⟩
  field_simp [hs,hym]

private theorem ordinate_cast {k : ℚ} (P : MordellPoint k) :
    ordinate P = (pointOrdinate P).getD 0 := by
  cases P <;> rfl

private theorem shortNonsingular {k X Y : ℚ} (hk : k ≠ 0) (h : Y^2 = X^3+k) :
    (mordell k).Nonsingular X Y := by
  apply ((mordell k).equation_iff_nonsingular_of_Δ_ne_zero (by
    rw [mordell_delta]; exact mul_ne_zero (by norm_num) (pow_ne_zero _ hk))).mp
  simpa [mordell,WeierstrassCurve.Affine.equation_iff] using h

theorem scale_two_point {q e X Y k : ℚ} {x y : ℚ} (S : Scaling 2 q x y k)
    (hk : k≠0) (he : e^3 = -k) (heS : S.scale^2*e = twoAbscissa q)
    (hXY : Y^2 = X^3+k) (hY : Y≠0) (j : ℕ) :
    translationRegular 2 q (S.scale^2*X) (S.scale^3*Y) j ∧
    S.scale^3 * ordinate (shortPoint k hk X Y hXY + twoOffset hk e he j) =
      translate 2 q (S.scale^2*X) (S.scale^3*Y) j := by
  by_cases hj : j=0
  · have hy : ordinate (shortPoint k hk X Y hXY) = Y := rfl
    simp [hj,translationRegular,twoOffset,translate,hy]
  · have hxe : X ≠ e := by
      intro hx
      rw [hx,he,neg_add_cancel] at hXY
      exact pow_ne_zero _ hY hXY
    obtain ⟨hne,hclear⟩ := raw_order_two_scaled S.scale X Y e S.nonzero hxe
    have hEq : 0^2 = e^3+k := by linarith only [he]
    have hON := PureMultiples.order_two_translation (shortNonsingular hk hXY)
      (shortNonsingular hk hEq) hxe
    have hor : ordinate (shortPoint k hk X Y hXY + twoOffset hk e he j) =
        -3*e^2*Y/(X-e)^2 := by
      unfold twoOffset
      rw [if_neg hj]
      unfold ordinate
      change ((coordinates (shortPoint k hk X Y hXY + shortPoint k hk e 0 hEq)).map Prod.snd).getD 0 = _
      rw [show coordinates (shortPoint k hk X Y hXY + shortPoint k hk e 0 hEq) = _ from hON]
      rfl
    refine ⟨fun _ => ?_,?_⟩
    · simpa [heS] using hne
    · rw [hor,hclear,heS]
      simp [translate,hj]

private theorem scale_flex_point {q m X Y k : ℚ} {x y : ℚ} (S : Scaling 3 q x y k)
    (hk : k≠0) (hm : m^2=k) (hXY : Y^2=X^3+k) (hX : X≠0) :
    S.scale^3*Y+S.scale^3*m ≠ 0 ∧
    S.scale^3 * ordinate (shortPoint k hk X Y hXY + shortPoint k hk 0 m (by simpa using hm)) =
      (S.scale^3*m)*(S.scale^3*Y-3*(S.scale^3*m))/(S.scale^3*Y+S.scale^3*m) := by
  have hY : Y+m≠0 := by
    intro hy
    have hy' : Y = -m := eq_neg_of_add_eq_zero_left hy
    rw [hy',neg_sq,hm] at hXY
    exact pow_ne_zero 3 hX (by linarith only [hXY])
  obtain ⟨hn,hs⟩ := raw_flex_scaled S.scale Y m S.nonzero hY
  refine ⟨hn,?_⟩
  rw [ordinate_cast, pointOrdinate_add_flex hk hm hX hXY, Option.getD_some]
  exact hs

theorem scale_three_point {q m X Y k : ℚ} {x y : ℚ} (S : Scaling 3 q x y k)
    (hk : k≠0) (hm : m^2=k) (hmS : S.scale^3*m = parameterValue 3 q*q^3)
    (hXY : Y^2=X^3+k) (hX : X≠0) (j : ℕ) :
    translationRegular 3 q (S.scale^2*X) (S.scale^3*Y) j ∧
    S.scale^3 * ordinate (shortPoint k hk X Y hXY + threeOffset hk m hm j) =
      translate 3 q (S.scale^2*X) (S.scale^3*Y) j := by
  by_cases hj : j=0
  · have hy : ordinate (shortPoint k hk X Y hXY) = Y := rfl
    simp [hj,translationRegular,threeOffset,translate,hy]
  · by_cases hj1 : j=1
    · obtain ⟨hreg,hy⟩ := scale_flex_point S hk hm hXY hX
      rw [hmS] at hreg hy
      refine ⟨fun _ => ?_,?_⟩
      · simpa [translationRegular,flexOrdinate,hj1] using hreg
      · simpa [threeOffset,translate,hj,hj1,flexOrdinate] using hy
    · have hneg : (-m)^2=k := by rwa [neg_sq]
      obtain ⟨hreg,hy⟩ := scale_flex_point S hk hneg hXY hX
      rw [mul_neg,hmS] at hreg hy
      refine ⟨fun _ => ?_,?_⟩
      · simpa [translationRegular,flexOrdinate,hj1] using hreg
      · simpa [threeOffset,translate,hj,hj1,flexOrdinate] using hy

#print axioms scaled_multiple
#print axioms scale_two_point
#print axioms scale_three_point

end EffectiveHeights.RankOne.SmallShifted
