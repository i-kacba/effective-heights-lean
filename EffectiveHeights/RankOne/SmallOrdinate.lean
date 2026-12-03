import EffectiveHeights.RankOne.SmallShifted

/-! Specialization of the saved ordinate fractions in the two torsion families. -/

namespace EffectiveHeights.RankOne.SmallShifted

open PureFactors.Identity (Expr checkZero checkZero_sound)

private def substitute (cs : List ℤ) (x : Expr) : Expr :=
  cs.foldr (fun c e => poly [c] + x*e) (poly [])

@[simp] private theorem eval_substitute (cs : List ℤ) (x : Expr) (q : ℚ) :
    (substitute cs x).eval q = (poly cs).eval (x.eval q) := by
  induction cs with
  | nil => rfl
  | cons c cs ih =>
    change (poly [c]+x*substitute cs x).eval q = _
    simp [ih,PureFactors.evalRat]

@[simp] theorem eval_parameter (order : ℕ) (q : ℚ) :
    (parameter order).eval q = parameterValue order q := by
  by_cases h : order=2 <;> simp [parameter,parameterValue,h]

private def normalizedAbscissa (order : ℕ) : Expr :=
  let t := parameter order
  t*(t+one)

private def normalizedOrdinate (order : ℕ) : Expr :=
  let t := parameter order
  t*power (t+one) 2

def twoAbscissa (q : ℚ) : ℚ := -q^2*(parameterValue 2 q+1)
def flexOrdinate (q : ℚ) (j : ℕ) : ℚ :=
  (if j=1 then 1 else -1) * (parameterValue 3 q*q^3)

def translate (order : ℕ) (q x y : ℚ) (j : ℕ) : ℚ :=
  if j=0 then y else if order=2 then
    -3*(twoAbscissa q)^2*y/(x-twoAbscissa q)^2
  else let m := flexOrdinate q j
       m*(y-3*m)/(y+m)

def translationRegular (order : ℕ) (q x y : ℚ) (j : ℕ) : Prop :=
  j ≠ 0 → if order=2 then x ≠ twoAbscissa q else y + flexOrdinate q j ≠ 0

def xMultiple (order : ℕ) (q : ℚ) (n : ℤ) : ℚ :=
  let t := parameterValue order q
  t*(t+1)*(PureFactors.Trace.ratios t (n.natAbs-1)).1

def yMultiple (order : ℕ) (q : ℚ) (n : ℤ) : ℚ :=
  let t := parameterValue order q
  (n.sign : ℚ)*(t*(t+1)^2)*(PureFactors.Trace.ratios t (n.natAbs-1)).2

private def rawOrdinate (order : ℕ) (n : ℤ) (j : ℕ) : Expr × Expr :=
  let (A,B,C,D,_,_) := PureFactors.Trace.multiple (n.natAbs-1)
  let t := parameter order
  let X := normalizedAbscissa order * substitute A t
  let DX := substitute B t
  let Y := poly [n.sign] * normalizedOrdinate order * substitute C t
  let DY := substitute D t
  if j=0 then (Y,DY) else if order=2 then
    let e := poly [-1]*power indeterminate 2*(t+one)
    (poly [-3]*power e 2*Y*power DX 2,DY*power (X-e*DX) 2)
  else
    let m := poly [if j=1 then 1 else -1]*t*power indeterminate 3
    (m*(Y-poly [3]*m*DY),Y+m*DY)

def checkOrdinate (order : ℕ) (n : ℤ) (j : ℕ) : Bool :=
  let (A,B,G) := ordinateAt order (table order) n j
  let (P,Q) := rawOrdinate order n j
  checkZero (P - poly G*poly A) && checkZero (Q - poly G*poly B)

private def indexWord (i : ℕ) : ℤ := if i<6 then (i : ℤ)-6 else (i : ℤ)-5

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem twoTableChecked (i : Fin 12) (j : Fin 2) :
    checkOrdinate 2 (indexWord i.val) j.val = true := by
  fin_cases i <;> fin_cases j <;> decide +kernel

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem threeTableChecked (i : Fin 12) (j : Fin 3) :
    checkOrdinate 3 (indexWord i.val) j.val = true := by
  fin_cases i <;> fin_cases j <;> decide +kernel

private theorem indexWord_complete {n : ℤ} (h0 : n ≠ 0) (hn : n.natAbs ≤ 6) :
    ∃ i : Fin 12, indexWord i.val = n := by
  by_cases h : n < 0
  · have hi : (n+6).toNat < 12 := by omega
    refine ⟨⟨(n+6).toNat,hi⟩,?_⟩
    change (if (n+6).toNat < 6 then ((n+6).toNat : ℤ)-6 else ((n+6).toNat : ℤ)-5) = n
    rw [if_pos (by omega)]
    omega
  · have hi : (n+5).toNat < 12 := by omega
    refine ⟨⟨(n+5).toNat,hi⟩,?_⟩
    change (if (n+5).toNat < 6 then ((n+5).toNat : ℤ)-6 else ((n+5).toNat : ℤ)-5) = n
    rw [if_neg (by omega)]
    omega

theorem ordinateChecked {order : ℕ} (hm : order = 2 ∨ order = 3)
    {n : ℤ} (h0 : n ≠ 0) (hn : n.natAbs ≤ 6) {j : ℕ} (hj : j < order) :
    checkOrdinate order n j = true := by
  obtain ⟨i,rfl⟩ := indexWord_complete h0 hn
  rcases hm with rfl | rfl
  · exact twoTableChecked i ⟨j,hj⟩
  · exact threeTableChecked i ⟨j,hj⟩

private theorem checked_quotient {A B P Q G : ℚ}
    (hP : P = G*A) (hQ : Q = G*B) (hq : Q ≠ 0) :
    B ≠ 0 ∧ A/B = P/Q := by
  have hn := mul_ne_zero_iff.mp (hQ ▸ hq)
  exact ⟨hn.2, by rw [hP,hQ,mul_div_mul_left _ _ hn.1]⟩

private theorem raw_order_two (X DX Y DY e : ℚ) (hDX : DX ≠ 0) (hDY : DY ≠ 0)
    (hx : X/DX ≠ e) :
    DY*(X-e*DX)^2 ≠ 0 ∧
    (-3*e^2*Y*DX^2)/(DY*(X-e*DX)^2) = -3*e^2*(Y/DY)/(X/DX-e)^2 := by
  have hx' : X-e*DX ≠ 0 := fun h => hx ((div_eq_iff hDX).mpr (sub_eq_zero.mp h))
  have hs : X/DX-e = (X-e*DX)/DX := by field_simp
  refine ⟨mul_ne_zero hDY (pow_ne_zero _ hx'), ?_⟩
  rw [hs]
  field_simp

private theorem raw_order_three (Y DY m : ℚ) (hDY : DY ≠ 0)
    (hy : Y/DY+m ≠ 0) :
    Y+m*DY ≠ 0 ∧ m*(Y-3*m*DY)/(Y+m*DY) = m*(Y/DY-3*m)/(Y/DY+m) := by
  have hs : Y/DY+m = (Y+m*DY)/DY := by field_simp
  have hs' : Y/DY-3*m = (Y-3*m*DY)/DY := by field_simp
  have hn : Y+m*DY ≠ 0 := by
    intro hz
    exact hy (by rw [hs,hz,zero_div])
  refine ⟨hn, ?_⟩
  rw [hs,hs',← mul_div_assoc,div_div_div_cancel_right₀ hDY]

theorem ordinate_specializes {order : ℕ} (hm : order=2 ∨ order=3) {n : ℤ} (h0 : n ≠ 0)
    (hn : n.natAbs ≤ 6) {j : ℕ} (hj : j < order) (q : ℚ)
    (ht : parameterValue order q ≠ 0) (h1 : parameterValue order q+1 ≠ 0)
    (hvert : ∀ i, 0 < i → (PureFactors.Trace.ratios (parameterValue order q) i).1 ≠ 1)
    (hreg : translationRegular order q (xMultiple order q n) (yMultiple order q n) j) :
    let entry := ordinateAt order (table order) n j
    evaluateDenominator entry q ≠ 0 ∧
      ordinateValue entry q = translate order q (xMultiple order q n) (yMultiple order q n) j := by
  have hcheck := ordinateChecked hm h0 hn hj
  let t := parameterValue order q
  have heval := PureFactors.Trace.evaluate_multiple t ht h1 hvert (n.natAbs-1) (by omega)
  rcases he : PureFactors.Trace.multiple (n.natAbs-1) with ⟨A,B,C,D,qu,qv⟩
  rcases hs : ordinateAt order (table order) n j with ⟨U,V,G⟩
  rw [he] at heval
  change (poly B).eval t ≠ 0 ∧ (poly D).eval t ≠ 0 ∧
    PureFactors.Trace.ratios t (n.natAbs-1) =
      ((poly A).eval t/(poly B).eval t,(poly C).eval t/(poly D).eval t) at heval
  obtain ⟨hB,hD,hr⟩ := heval
  let X := (t*(t+1))*(poly A).eval t
  let DX := (poly B).eval t
  let Y := (n.sign : ℚ)*(t*(t+1)^2)*(poly C).eval t
  let DY := (poly D).eval t
  have hx : xMultiple order q n = X/DX := by
    simp only [xMultiple,show parameterValue order q = t from rfl,hr,X,DX]
    rw [mul_div_assoc]
  have hy : yMultiple order q n = Y/DY := by
    simp only [yMultiple,show parameterValue order q = t from rfl,hr,Y,DY]
    rw [mul_div_assoc]
  simp only [checkOrdinate,hs,rawOrdinate,he,Bool.and_eq_true] at hcheck
  have eP := checkZero_sound hcheck.1 q
  have eQ := checkZero_sound hcheck.2 q
  have hraw : (rawOrdinate order n j).2.eval q ≠ 0 ∧
      (rawOrdinate order n j).1.eval q/(rawOrdinate order n j).2.eval q =
        translate order q (xMultiple order q n) (yMultiple order q n) j := by
    rw [hx,hy]
    by_cases hj0 : j=0
    · simpa [rawOrdinate,he,translate,hj0,normalizedOrdinate,t,DY,Y,PureFactors.evalRat] using hD
    · have hreg' := hreg hj0
      rw [hx,hy] at hreg'
      by_cases h2 : order=2
      · rw [if_pos h2] at hreg'
        subst order
        have hcase := raw_order_two X DX Y DY (twoAbscissa q) hB hD hreg'
        simpa [rawOrdinate,he,hj0,translate,normalizedAbscissa,normalizedOrdinate,
          twoAbscissa,t,X,DX,Y,DY,PureFactors.evalRat] using hcase
      · rw [if_neg h2] at hreg'
        have h3 := hm.resolve_left h2
        subst order
        have hcase := raw_order_three Y DY (flexOrdinate q j) hD hreg'
        by_cases hj1 : j=1 <;>
          simpa [rawOrdinate,he,hj0,hj1,translate,normalizedOrdinate,
            flexOrdinate,t,Y,DY,PureFactors.evalRat] using hcase
  simp only [rawOrdinate,he] at hraw
  rw [eval_sub,sub_eq_zero,eval_mul] at eP eQ
  obtain ⟨hV,hvalue⟩ := checked_quotient eP eQ hraw.1
  simpa only [hs,evaluateDenominator,ordinateValue] using And.intro hV (hvalue.trans hraw.2)

#print axioms twoTableChecked
#print axioms threeTableChecked
#print axioms ordinate_specializes

end EffectiveHeights.RankOne.SmallShifted
