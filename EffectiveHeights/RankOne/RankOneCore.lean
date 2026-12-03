import EffectiveHeights.RankOne.RankOneWords
import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Point
import Mathlib.Data.Fintype.Fin
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import EffectiveHeights.Packet

/-! Finite certificates for the corrected rank-one theorem, based on the same
owner's earlier attack on semi-magic squares of cubes. -/

namespace EffectiveHeights.RankOne

def mordell (k : ℚ) : WeierstrassCurve.Affine ℚ := ⟨0, 0, 0, 0, k⟩

abbrev MordellPoint (k : ℚ) := (mordell k).Point

theorem mordell_delta (k : ℚ) : (mordell k).Δ = -432 * k ^ 2 := by
  unfold WeierstrassCurve.Δ WeierstrassCurve.b₂ WeierstrassCurve.b₄
    WeierstrassCurve.b₆ WeierstrassCurve.b₈ mordell
  ring

def affineMark (a b c : ℚ) (hk : 16 * packetDiscriminant a b c ≠ 0) :
    MordellPoint (16 * packetDiscriminant a b c) :=
  .some (markX b c) (markY a b c) <|
    ((mordell _).equation_iff_nonsingular_of_Δ_ne_zero (by
      rw [mordell_delta]
      exact mul_ne_zero (by norm_num) (pow_ne_zero _ hk))).mp <| by
        rw [WeierstrassCurve.Affine.equation_iff]
        simpa [mordell] using mark_on_curve a b c

theorem packetDiscriminant_rotate (a b c : ℚ) :
    packetDiscriminant b c a = packetDiscriminant a b c := by
  unfold packetDiscriminant
  ring

structure Line where
  a : ℤ
  b : ℤ
  c : ℤ
  nonzero : a ≠ 0 ∧ b ≠ 0 ∧ c ≠ 0
  scalene : a ≠ b ∧ a ≠ c ∧ b ≠ c
  primitive : ∀ t : ℤ, t ∣ a → t ∣ b → t ∣ c → t = 1 ∨ t = -1
  smooth : packetDiscriminant (a : ℚ) (b : ℚ) (c : ℚ) ≠ 0

def Line.k (L : Line) : ℚ := 16 * packetDiscriminant (L.a : ℚ) (L.b : ℚ) (L.c : ℚ)

theorem Line.k_ne_zero (L : Line) : L.k ≠ 0 :=
  mul_ne_zero (by norm_num) L.smooth

def Line.coeff (L : Line) : Fin 3 → ℤ := ![L.a, L.b, L.c]

def Line.ordinate (L : Line) : Fin 3 → ℚ :=
  ![markY (L.a : ℚ) L.b L.c, markY (L.b : ℚ) L.c L.a, markY (L.c : ℚ) L.a L.b]

def Line.point (L : Line) : Fin 3 → MordellPoint L.k :=
  ![affineMark L.a L.b L.c L.k_ne_zero,
    by
      have h := packetDiscriminant_rotate (L.a : ℚ) (L.b : ℚ) (L.c : ℚ)
      exact cast (congrArg (fun d => MordellPoint (16*d)) h)
        (affineMark L.b L.c L.a (by rw [h]; exact L.k_ne_zero)),
    by
      have h := (packetDiscriminant_rotate (L.b : ℚ) (L.c : ℚ) (L.a : ℚ)).trans
        (packetDiscriminant_rotate (L.a : ℚ) (L.b : ℚ) (L.c : ℚ))
      exact cast (congrArg (fun d => MordellPoint (16*d)) h)
        (affineMark L.c L.a L.b (by rw [h]; exact L.k_ne_zero))]

theorem Line.ordinate_sum (L : Line) (i j k : Fin 3)
    (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    L.ordinate j + L.ordinate k = -8 * (L.coeff i : ℚ) ^ 3 := by
  fin_cases i <;> fin_cases j <;> fin_cases k <;>
    simp_all [Line.ordinate, Line.coeff, markY] <;> ring

def Exceptional (L : Line) : Prop :=
  ∃ (π : Equiv.Perm (Fin 3)) (s : ℤ), (s = 1 ∨ s = -1) ∧
    L.coeff (π 0) = s ∧ L.coeff (π 1) = -2*s ∧ L.coeff (π 2) = -3*s

/-- Raw ordinates of the unique pure word, up to scale and permutation. -/
def ExceptionalOrdinates (L : Line) : Prop :=
  ∃ (π : Equiv.Perm (Fin 3)) (s : ℚ),
    L.ordinate (π 0) = 144*s^3 ∧ L.ordinate (π 1) = 72*s^3 ∧
    L.ordinate (π 2) = -80*s^3

theorem exceptional_of_ordinates {L : Line} (hor : ExceptionalOrdinates L) :
    Exceptional L := by
  obtain ⟨π, s, h0, h1, h2⟩ := hor
  have E01 : π 0 ≠ π 1 := π.injective.ne (by decide)
  have E02 : π 0 ≠ π 2 := π.injective.ne (by decide)
  have E12 : π 1 ≠ π 2 := π.injective.ne (by decide)
  have hinj : Function.Injective (fun x : ℚ => x^3) :=
    (Odd.strictMono_pow (show Odd 3 by decide)).injective
  have ha : (L.coeff (π 0) : ℚ) = s := by
    apply hinj
    have hh := L.ordinate_sum (π 0) (π 1) (π 2) E01 E02 E12
    rw [h1,h2] at hh
    dsimp
    linarith
  have hb : (L.coeff (π 1) : ℚ) = -2*s := by
    apply hinj
    have hh := L.ordinate_sum (π 1) (π 0) (π 2) E01.symm E12 E02
    rw [h0,h2] at hh
    dsimp
    rw [mul_pow]
    norm_num
    linarith
  have hc : (L.coeff (π 2) : ℚ) = -3*s := by
    apply hinj
    have hh := L.ordinate_sum (π 2) (π 0) (π 1) E02.symm E12.symm E01
    rw [h0,h1] at hh
    dsimp
    rw [mul_pow]
    norm_num
    linarith
  let t := L.coeff (π 0)
  rw [← ha] at hb hc
  have hb' : L.coeff (π 1) = -2*t := by exact_mod_cast hb
  have hc' : L.coeff (π 2) = -3*t := by exact_mod_cast hc
  have hdvd' (j : Fin 3) : t ∣ L.coeff (π j) := by
    fin_cases j
    · exact dvd_refl t
    · change t ∣ L.coeff (π 1)
      rw [hb']
      exact dvd_mul_left _ _
    · change t ∣ L.coeff (π 2)
      rw [hc']
      exact dvd_mul_left _ _
  have hdvd (i : Fin 3) : t ∣ L.coeff i := by
    simpa only [π.apply_symm_apply] using hdvd' (π.symm i)
  exact ⟨π, t, L.primitive t (hdvd 0) (hdvd 1) (hdvd 2), rfl, hb', hc'⟩

def IsTorsion {k : ℚ} (P : MordellPoint k) : Prop :=
  ∃ n : ℕ, 0 < n ∧ n • P = 0

def Word.entry (w : Word) : Fin 3 → ℤ := ![w.1, w.2.1, w.2.2]

def Word.Normal (w : Word) : Prop :=
  1 ≤ w.1 ∧ w.1 ≤ w.2.1 ∧ (w.2.2 < 0 ∨ w.2.1 ≤ w.2.2)

/-- Integer multiples of one nontorsion rational point on the unscaled short
Mordell model. The same permutation orders the marks and their attached rational
torsion offsets. No ambient Mordell–Weil rank or primitivity of the generator is
required. Normalization only sorts the index word and allows a common change of
sign by changing the generator. -/
structure CyclicPresentation (L : Line) where
  order : Equiv.Perm (Fin 3)
  generator : MordellPoint L.k
  generator_nontorsion : ¬ IsTorsion generator
  word : Word
  normal : word.Normal
  offset : Fin 3 → MordellPoint L.k
  offset_torsion : ∀ i, IsTorsion (offset i)
  mark_eq : ∀ i, L.point (order i) = word.entry i • generator + offset i

theorem Line.ordered_packet_relation (L : Line) (i j k : Fin 3)
    (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    L.ordinate i * L.ordinate j + L.ordinate i * L.ordinate k +
      L.ordinate j * L.ordinate k = -L.k := by
  fin_cases i <;> fin_cases j <;> fin_cases k <;>
    simp_all [Line.ordinate, Line.k, markY, packetDiscriminant] <;> ring

/-- The order-three torsion orbit, after normalizing ordinates by a square root of k. -/
def shortPoint (k : ℚ) (hk : k ≠ 0) (x y : ℚ) (h : y^2 = x^3+k) :
    MordellPoint k :=
  .some x y <| ((mordell k).equation_iff_nonsingular_of_Δ_ne_zero (by
      rw [mordell_delta]
      exact mul_ne_zero (by norm_num) (pow_ne_zero _ hk))).mp <| by
    rw [WeierstrassCurve.Affine.equation_iff]
    simpa [mordell] using h

def pointAbscissa {k : ℚ} : MordellPoint k → ℚ
  | .zero => 0
  | .some x _ _ => x

def pointOrdinate {k : ℚ} : MordellPoint k → Option ℚ
  | .zero => none
  | .some _ y _ => some y

theorem pointOrdinate_cast {k k' : ℚ} (h : k = k') (P : MordellPoint k) :
    pointOrdinate (cast (congrArg MordellPoint h) P) = pointOrdinate P := by
  subst k'
  rfl

private theorem pointOrdinate_castScale {d d' : ℚ} (h : d = d') (P : MordellPoint (16*d)) :
    pointOrdinate (cast (congrArg (fun e => MordellPoint (16*e)) h) P) = pointOrdinate P := by
  subst d'
  rfl

theorem Line.pointOrdinate (L : Line) (i : Fin 3) :
    RankOne.pointOrdinate (L.point i) = some (L.ordinate i) := by
  fin_cases i
  · rfl
  · simp [Line.point, Line.ordinate]
    exact pointOrdinate_castScale
      (packetDiscriminant_rotate (L.a : ℚ) (L.b : ℚ) (L.c : ℚ)) _
  · simp [Line.point, Line.ordinate]
    exact pointOrdinate_castScale
      ((packetDiscriminant_rotate (L.b : ℚ) (L.c : ℚ) (L.a : ℚ)).trans
        (packetDiscriminant_rotate (L.a : ℚ) (L.b : ℚ) (L.c : ℚ))) _

/-- The ordinate of the secant sum with (0,m), expressed without a division
by the scaled x-coordinate. The opposite flex is obtained by changing m's sign. -/
theorem flex_secant_ordinate {x y m : ℚ} (hx : x ≠ 0) (hp : y+m ≠ 0)
    (h : x^3 = (y-m)*(y+m)) :
    let slope := (y-m)/x
    slope*(x-(slope^2-x))-y = m*(y-3*m)/(y+m) := by
  dsimp
  have hm : y-m ≠ 0 := by
    intro he
    rw [he, zero_mul] at h
    exact pow_ne_zero _ hx h
  calc
    ((y-m)/x)*(x-(((y-m)/x)^2-x))-y = y-2*m-(y-m)^3/x^3 := by
      field_simp
      ring
    _ = y-2*m-(y-m)^2/(y+m) := by rw [h]; field_simp
    _ = m*(y-3*m)/(y+m) := by field_simp; ring

/-- At an affine non-flex input, Mathlib addition gives the secant formula
used in the orbit exclusion. -/
theorem pointOrdinate_add_flex {k x y m : ℚ} (hk : k ≠ 0) (hm : m^2 = k)
    (hx : x ≠ 0) (h : y^2 = x^3+k) :
    pointOrdinate (shortPoint k hk x y h + shortPoint k hk 0 m (by simpa using hm)) =
      some (m*(y-3*m)/(y+m)) := by
  have hc : x^3 = (y-m)*(y+m) := by nlinarith only [h,hm]
  have hp : y+m ≠ 0 := by
    intro hz
    rw [hz,mul_zero] at hc
    exact pow_ne_zero _ hx hc
  unfold shortPoint
  rw [WeierstrassCurve.Affine.Point.add_of_X_ne hx]
  simp only [pointOrdinate, WeierstrassCurve.Affine.addY, WeierstrassCurve.Affine.negAddY,
    WeierstrassCurve.Affine.negY, WeierstrassCurve.Affine.addX, WeierstrassCurve.Affine.slope,
    if_neg hx, mordell, mul_zero, zero_mul, add_zero, sub_zero, Option.some.injEq]
  convert flex_secant_ordinate hx hp hc using 1; ring

#print axioms Line.ordinate_sum
#print axioms exceptional_of_ordinates

end EffectiveHeights.RankOne


namespace EffectiveHeights.RankOne

private def swap01 : Equiv.Perm (Fin 3) := Equiv.swap 0 1
private def swap02 : Equiv.Perm (Fin 3) := Equiv.swap 0 2
private def swap12 : Equiv.Perm (Fin 3) := Equiv.swap 1 2

def Word.reorder (w : Word) (π : Equiv.Perm (Fin 3)) (e : ℤ) : Word :=
  (e*w.entry (π 0), e*w.entry (π 1), e*w.entry (π 2))

theorem reorder_entry (w : Word) (π : Equiv.Perm (Fin 3)) (e : ℤ) (i : Fin 3) :
    (w.reorder π e).entry i = e*w.entry (π i) := by
  fin_cases i <;> rfl

theorem normalize_indices (w : Word) (h : ∀ i, w.entry i ≠ 0) :
    ∃ (π : Equiv.Perm (Fin 3)) (e : ℤ), (e = 1 ∨ e = -1) ∧ (w.reorder π e).Normal := by
  rcases w with ⟨a,b,c⟩
  have ha := h 0
  have hb := h 1
  have hc := h 2
  change a ≠ 0 at ha
  change b ≠ 0 at hb
  change c ≠ 0 at hc
  have hcandidates :
      Word.Normal (a,b,c) ∨ Word.Normal (a,c,b) ∨ Word.Normal (b,a,c) ∨
      Word.Normal (b,c,a) ∨ Word.Normal (c,a,b) ∨ Word.Normal (c,b,a) ∨
      Word.Normal (-a,-b,-c) ∨ Word.Normal (-a,-c,-b) ∨ Word.Normal (-b,-a,-c) ∨
      Word.Normal (-b,-c,-a) ∨ Word.Normal (-c,-a,-b) ∨ Word.Normal (-c,-b,-a) := by
    unfold Word.Normal
    dsimp
    by_cases hpa : 0 < a <;> by_cases hpb : 0 < b <;> by_cases hpc : 0 < c <;> omega
  rcases hcandidates with h|h|h|h|h|h|h|h|h|h|h|h
  all_goals first
    | exact ⟨Equiv.refl _, 1, Or.inl rfl, by simpa [Word.reorder, Word.entry] using h⟩
    | exact ⟨swap12, 1, Or.inl rfl, by simpa [swap12, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap01, 1, Or.inl rfl, by simpa [swap01, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap01.trans swap02, 1, Or.inl rfl, by
        simpa [swap01, swap02, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap02.trans swap01, 1, Or.inl rfl, by
        simpa [swap01, swap02, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap02, 1, Or.inl rfl, by simpa [swap02, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨Equiv.refl _, -1, Or.inr rfl, by simpa [Word.reorder, Word.entry] using h⟩
    | exact ⟨swap12, -1, Or.inr rfl, by simpa [swap12, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap01, -1, Or.inr rfl, by simpa [swap01, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap01.trans swap02, -1, Or.inr rfl, by
        simpa [swap01, swap02, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap02.trans swap01, -1, Or.inr rfl, by
        simpa [swap01, swap02, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap02, -1, Or.inr rfl, by simpa [swap02, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩

/-- A rank-one rational span is expressed as multiples of a common nontorsion
point, with torsion offsets. No order is imposed on the three indices. -/
def CyclicSpan (L : Line) : Prop :=
  ∃ (G : MordellPoint L.k) (w : Word) (T : Fin 3 → MordellPoint L.k),
    ¬ IsTorsion G ∧ (∀ i, IsTorsion (T i)) ∧ ∀ i, L.point i = w.entry i • G + T i

theorem cyclicSpan_presentation {L : Line} (h : CyclicSpan L)
    (nontorsion : ∀ i, ¬ IsTorsion (L.point i)) : Nonempty (CyclicPresentation L) := by
  obtain ⟨G,w,T,hG,hT,heq⟩ := h
  have hw (i : Fin 3) : w.entry i ≠ 0 := by
    intro hi
    have hh := heq i
    rw [hi, zero_zsmul, zero_add] at hh
    exact nontorsion i (hh ▸ hT i)
  obtain ⟨π,e,he,hn⟩ := normalize_indices w hw
  rcases he with rfl|rfl
  · refine ⟨⟨π,G,hG,w.reorder π 1,hn,T ∘ π, fun i => hT (π i), ?_⟩⟩
    intro i
    simpa [reorder_entry] using heq (π i)
  · have hnG : ¬ IsTorsion (-G) := by
      rintro ⟨n,hn,hzero⟩
      exact hG ⟨n,hn,by simpa using hzero⟩
    refine ⟨⟨π,-G,hnG,w.reorder π (-1),hn,T ∘ π, fun i => hT (π i), ?_⟩⟩
    intro i
    simpa [reorder_entry] using heq (π i)

#print axioms normalize_indices
#print axioms cyclicSpan_presentation

end EffectiveHeights.RankOne


namespace EffectiveHeights.RankOne

/-- All rational Mordell generators with parameter t admit the same short model
after a rational scale change. The three equalities specify the scaled x, y and k. -/
theorem normalize_generator_coordinates {x y k : ℚ} (hk : k ≠ 0) (hx : x ≠ 0)
    (hy : y ≠ 0) (h : y^2 = x^3+k) :
    let t := x^3/k
    ∃ scale : ℚ, scale ≠ 0 ∧
      scale^2*x = t*(t+1) ∧ scale^3*y = t*(t+1)^2 ∧ scale^6*k = t^2*(t+1)^3 := by
  dsimp only
  set t := x^3/k with ht
  have hx3 : x^3 = k*t := by rw [ht]; field_simp
  have hy2 : y^2 = k*(t+1) := by rw [h,hx3]; ring
  have h1 : t+1 ≠ 0 := by
    intro hz
    rw [hz,mul_zero] at hy2
    exact pow_ne_zero _ hy hy2
  refine ⟨(t+1)*x/y, div_ne_zero (mul_ne_zero h1 hx) hy, ?_, ?_, ?_⟩
  · calc
      ((t+1)*x/y)^2*x = ((t+1)^2*x^3)/y^2 := by field_simp
      _ = t*(t+1) := by rw [hy2,hx3]; field_simp
  · calc
      ((t+1)*x/y)^3*y = ((t+1)^3*x^3)/y^2 := by field_simp
      _ = t*(t+1)^2 := by rw [hy2,hx3]; field_simp
  · have hy6 : y^6 = (y^2)^3 := by ring
    have hx6 : x^6 = (x^3)^2 := by ring
    calc
      ((t+1)*x/y)^6*k = ((t+1)^6*x^6*k)/y^6 := by field_simp
      _ = t^2*(t+1)^3 := by
        rw [hy6,hy2,hx6,hx3]
        field_simp

theorem order_two_parameter {x k e : ℚ} (hk : k ≠ 0) (he : e^3 = -k) :
    x^3/k = (-x/e)^3 := by
  have hne : e ≠ 0 := by
    intro hz
    rw [hz, zero_pow (by decide : (3 : ℕ) ≠ 0)] at he
    exact hk (by linarith)
  field_simp
  rw [he]
  ring

theorem order_three_parameter {x y k m : ℚ} (hm : m ≠ 0)
    (hk : m^2 = k) (h : y^2 = x^3+k) :
    x^3/k = (y/m)^2 - 1 := by
  rw [← hk] at h ⊢
  field_simp
  linarith


#print axioms normalize_generator_coordinates
#print axioms order_two_parameter
#print axioms order_three_parameter
#print axioms flex_secant_ordinate

end EffectiveHeights.RankOne

namespace EffectiveHeights.RankOne

def OrderTwoOffsets (L : Line) (P : CyclicPresentation L) : Prop :=
  ∃ (e : ℚ) (he : e^3 = -L.k), ∀ i, P.offset i = 0 ∨
    P.offset i = shortPoint L.k L.k_ne_zero e 0 (by linarith only [he])

def OrderThreeOffsets (L : Line) (P : CyclicPresentation L) : Prop :=
  ∃ (m : ℚ) (hm : m^2 = L.k), ∀ i, P.offset i = 0 ∨
    P.offset i = shortPoint L.k L.k_ne_zero 0 m (by simpa using hm) ∨
    P.offset i = shortPoint L.k L.k_ne_zero 0 (-m) (by nlinarith only [hm])

/-- The possible families of rational offsets on a Mordell curve with a
nontorsion rational point. -/
def OffsetFamily (L : Line) (P : CyclicPresentation L) : Prop :=
  (∀ i, P.offset i = 0) ∨ OrderTwoOffsets L P ∨ OrderThreeOffsets L P

end EffectiveHeights.RankOne
