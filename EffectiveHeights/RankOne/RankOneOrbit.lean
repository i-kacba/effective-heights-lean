import EffectiveHeights.RankOne.RankOneCore

/-! The equal-index case for each possible rational torsion family. -/

namespace EffectiveHeights.RankOne

/-- The order-three translation acts by this fractional linear map on the
normalized ordinate. This lemma is the trace computation for its three-cycle. -/
theorem orderThreeOrbit {F : Type*} [Field F] (y : F)
    (hp : y + 1 ≠ 0) (hm : y - 1 ≠ 0) :
    let y₁ := (y-3)/(y+1)
    let y₂ := (-y-3)/(y-1)
    y*y₁ + y*y₂ + y₁*y₂ = -9 := by
  dsimp
  field_simp
  ring

theorem shiftedOrbit_not_packet (y : ℚ) (hp : y + 1 ≠ 0) (hm : y - 1 ≠ 0) :
    let y₁ := (y-3)/(y+1)
    let y₂ := (-y-3)/(y-1)
    y*y₁ + y*y₂ + y₁*y₂ ≠ -1 := by
  simp [orderThreeOrbit y hp hm]

#print axioms orderThreeOrbit

def ThreeOrbitOrdinates (L : Line) : Prop :=
  ∃ (π : Equiv.Perm (Fin 3)) (m y : ℚ),
    m^2 = L.k ∧ y+1 ≠ 0 ∧ y-1 ≠ 0 ∧
    L.ordinate (π 0) = m*y ∧
    L.ordinate (π 1) = m*((y-3)/(y+1)) ∧ L.ordinate (π 2) = m*((-y-3)/(y-1))

theorem no_threeOrbit {L : Line} (h : ThreeOrbitOrdinates L) : False := by
  obtain ⟨π,m,y,hk,hp,hm,hy,hy1,hy2⟩ := h
  have E01 : π 0 ≠ π 1 := π.injective.ne (by decide)
  have E02 : π 0 ≠ π 2 := π.injective.ne (by decide)
  have E12 : π 1 ≠ π 2 := π.injective.ne (by decide)
  have hr := L.ordered_packet_relation (π 0) (π 1) (π 2) E01 E02 E12
  rw [hy,hy1,hy2] at hr
  have hh : -9 * L.k = -L.k := calc
    -9 * L.k = m^2 * (y*((y-3)/(y+1)) + y*((-y-3)/(y-1)) +
        ((y-3)/(y+1))*((-y-3)/(y-1))) := by
      have hm' := orderThreeOrbit y hp hm
      dsimp at hm'
      rw [hm', hk]
      ring
    _ = -L.k := by
      rw [← hr]
      ring
  exact L.k_ne_zero (by linarith)

/-- The arithmetic equal-word condition after a torsion-family identification:
the three permuted marks are P, P+(0,m), and P+(0,-m) on the same short model. -/
def EqualFlexOrbit (L : Line) : Prop :=
  ∃ (π : Equiv.Perm (Fin 3)) (x y m : ℚ) (_ : x ≠ 0)
    (hm : m^2 = L.k) (h : y^2 = x^3+L.k),
      L.point (π 0) = shortPoint L.k L.k_ne_zero x y h ∧
      L.point (π 1) = shortPoint L.k L.k_ne_zero x y h +
        shortPoint L.k L.k_ne_zero 0 m (by simpa using hm) ∧
      L.point (π 2) = shortPoint L.k L.k_ne_zero x y h +
        shortPoint L.k L.k_ne_zero 0 (-m) (by nlinarith only [hm])

theorem equalFlexOrbit_ordinates {L : Line} (h : EqualFlexOrbit L) :
    ThreeOrbitOrdinates L := by
  obtain ⟨π,x,y,m,hx,hm,hy,h0,h1,h2⟩ := h
  have hm0 : m ≠ 0 := fun hz => L.k_ne_zero (by simpa [hz] using hm.symm)
  have hc : x^3 = (y-m)*(y+m) := by nlinarith only [hy,hm]
  have hminus : y-m ≠ 0 := by
    intro hz
    rw [hz,zero_mul] at hc
    exact pow_ne_zero _ hx hc
  have hplus : y+m ≠ 0 := by
    intro hz
    rw [hz,mul_zero] at hc
    exact pow_ne_zero _ hx hc
  have hmneg : (-m)^2 = L.k := by rw [neg_sq, hm]
  have hy1 := pointOrdinate_add_flex L.k_ne_zero hm hx hy
  have hy2 := pointOrdinate_add_flex L.k_ne_zero hmneg hx hy
  have hy0' := congrArg RankOne.pointOrdinate h0
  have hy1' := congrArg RankOne.pointOrdinate h1
  have hy2' := congrArg RankOne.pointOrdinate h2
  rw [L.pointOrdinate] at hy0'
  rw [L.pointOrdinate,hy1] at hy1'
  rw [L.pointOrdinate,hy2] at hy2'
  refine ⟨π,m,y/m,hm,?_,?_,?_,?_,?_⟩
  · intro hn
    field_simp at hn
    exact hplus (by linarith)
  · intro hn
    field_simp at hn
    exact hminus (by linarith)
  · have hh : L.ordinate (π 0) = y := Option.some.inj hy0'
    rw [hh]
    field_simp
  · rw [Option.some.inj hy1']
    apply Eq.symm
    rw [show (y/m+1) = (y+m)/m by field_simp]
    field_simp
  · rw [Option.some.inj hy2']
    rw [show y + -m = y-m by ring, show (y/m-1) = (y-m)/m by field_simp]
    rw [show -(y/m)-3 = (-y-3*m)/m by field_simp]
    field_simp [hm0,hminus]
    ring

theorem no_equalFlexOrbit {L : Line} (h : EqualFlexOrbit L) : False :=
  no_threeOrbit (equalFlexOrbit_ordinates h)

theorem Line.point_injective (L : Line) : Function.Injective L.point := by
  intro i j h
  by_contra hij
  obtain ⟨k, hik, hjk⟩ : ∃ k : Fin 3, i ≠ k ∧ j ≠ k := by
    fin_cases i <;> fin_cases j <;> first | contradiction | decide
  have ho : L.ordinate i = L.ordinate j := by
    simpa only [L.pointOrdinate, Option.some.injEq] using congrArg RankOne.pointOrdinate h
  have hci : (L.coeff i : ℚ)^3 = (L.coeff j : ℚ)^3 := by
    linarith only [L.ordinate_sum i j k hij hik hjk,
      L.ordinate_sum j i k (fun e => hij e.symm) hjk hik, ho]
  have hc : L.coeff i = L.coeff j := by
    exact_mod_cast (Odd.strictMono_pow (show Odd 3 by decide)).injective hci
  have hs := L.scalene
  fin_cases i <;> fin_cases j <;> simp_all [Line.coeff, ne_comm]

theorem CyclicPresentation.equalOffsets_injective {L : Line} (P : CyclicPresentation L)
    (hab : P.word.1 = P.word.2.1) (hac : P.word.1 = P.word.2.2) :
    Function.Injective P.offset := by
  have hword (i : Fin 3) : P.word.entry i = P.word.1 := by
    fin_cases i <;> simp [Word.entry, ← hab, ← hac]
  intro i j h
  apply P.order.injective
  apply L.point_injective
  rw [P.mark_eq i, P.mark_eq j, hword i, hword j, h]

theorem CyclicPresentation.no_equal_two_offsets {L : Line} (P : CyclicPresentation L)
    (hab : P.word.1 = P.word.2.1) (hac : P.word.1 = P.word.2.2)
    (T : MordellPoint L.k) (hT : ∀ i, P.offset i = 0 ∨ P.offset i = T) : False := by
  have H := P.equalOffsets_injective hab hac
  rcases hT 0 with h0 | h0 <;> rcases hT 1 with h1 | h1 <;> rcases hT 2 with h2 | h2
  all_goals
    first
    | exact (by decide : (0 : Fin 3) ≠ 1) (H (h0.trans h1.symm))
    | exact (by decide : (0 : Fin 3) ≠ 2) (H (h0.trans h2.symm))
    | exact (by decide : (1 : Fin 3) ≠ 2) (H (h1.trans h2.symm))

private theorem affineMark_cast {a b c d : ℚ} (h : packetDiscriminant a b c = d)
    (hd : 16*d ≠ 0) :
    cast (congrArg (fun e => MordellPoint (16*e)) h)
      (affineMark a b c (by rwa [h])) =
        shortPoint (16*d) hd (markX b c) (markY a b c) (by
          rw [← h]
          exact mark_on_curve a b c) := by
  subst d
  rfl

theorem Line.point_affine (L : Line) (i : Fin 3) :
    ∃ (x y : ℚ), x ≠ 0 ∧ ∃ h : y^2 = x^3+L.k,
      L.point i = shortPoint L.k L.k_ne_zero x y h := by
  have ha : (L.a : ℚ) ≠ 0 := by exact_mod_cast L.nonzero.1
  have hb : (L.b : ℚ) ≠ 0 := by exact_mod_cast L.nonzero.2.1
  have hc : (L.c : ℚ) ≠ 0 := by exact_mod_cast L.nonzero.2.2
  have nonzero (b c : ℚ) (hb : b ≠ 0) (hc : c ≠ 0) : markX b c ≠ 0 :=
    mul_ne_zero (mul_ne_zero (by norm_num) hb) hc
  fin_cases i
  · exact ⟨_, _, nonzero _ _ hb hc, mark_on_curve _ _ _, rfl⟩
  · have h := packetDiscriminant_rotate (L.a : ℚ) (L.b : ℚ) (L.c : ℚ)
    exact ⟨_, _, nonzero _ _ hc ha, by rw [Line.k, ← h]; exact mark_on_curve _ _ _,
      affineMark_cast h L.k_ne_zero⟩
  · have h := (packetDiscriminant_rotate (L.b : ℚ) (L.c : ℚ) (L.a : ℚ)).trans
      (packetDiscriminant_rotate (L.a : ℚ) (L.b : ℚ) (L.c : ℚ))
    exact ⟨_, _, nonzero _ _ ha hb, by rw [Line.k, ← h]; exact mark_on_curve _ _ _,
      affineMark_cast h L.k_ne_zero⟩

theorem CyclicPresentation.equalFlexOrbit_of_offsets {L : Line} (P : CyclicPresentation L)
    (hab : P.word.1 = P.word.2.1) (hac : P.word.1 = P.word.2.2)
    (m : ℚ) (hm : m^2 = L.k)
    (hT : ∀ i, P.offset i = 0 ∨
      P.offset i = shortPoint L.k L.k_ne_zero 0 m (by simpa using hm) ∨
      P.offset i = shortPoint L.k L.k_ne_zero 0 (-m) (by nlinarith only [hm])) :
    EqualFlexOrbit L := by
  let T : Fin 3 → MordellPoint L.k :=
    ![0, shortPoint L.k L.k_ne_zero 0 m (by simpa using hm),
      shortPoint L.k L.k_ne_zero 0 (-m) (by nlinarith only [hm])]
  have h (i : Fin 3) : ∃ j, P.offset i = T j := by
    rcases hT i with h0 | h1 | h2
    · exact ⟨0,h0⟩
    · exact ⟨1,h1⟩
    · exact ⟨2,h2⟩
  choose f hf using h
  have hf_injective : Function.Injective f := by
    intro i j e
    apply P.equalOffsets_injective hab hac
    rw [hf i,hf j,e]
  let π := (Equiv.ofBijective f hf_injective.bijective_of_finite).symm
  have hmark (i : Fin 3) :
      L.point (P.order (π i)) = P.word.1 • P.generator + T i := by
    have hword (j : Fin 3) : P.word.entry j = P.word.1 := by
      fin_cases j <;> simp [Word.entry, ← hab, ← hac]
    rw [P.mark_eq, hword, hf]
    change P.word.1 • P.generator + T (π.symm (π i)) = _
    rw [Equiv.symm_apply_apply]
  obtain ⟨x,y,hx,he,hp⟩ := L.point_affine (P.order (π 0))
  have hbase : P.word.1 • P.generator = shortPoint L.k L.k_ne_zero x y he := by
    simpa [T] using (hmark 0).symm.trans hp
  refine ⟨π.trans P.order,x,y,m,hx,hm,he,hp,?_,?_⟩
  · change L.point (P.order (π 1)) = shortPoint L.k L.k_ne_zero x y he + T 1
    rw [hmark, hbase]
  · change L.point (P.order (π 2)) = shortPoint L.k L.k_ne_zero x y he + T 2
    rw [hmark, hbase]

#print axioms no_equalFlexOrbit
#print axioms CyclicPresentation.no_equal_two_offsets
#print axioms CyclicPresentation.equalFlexOrbit_of_offsets


/-- The second iterate of order-three translation on the normalized ordinate. -/
theorem orderThreeIterates (y : ℚ) (hp : y+1 ≠ 0) (hm : y-1 ≠ 0) :
    let f := fun z : ℚ => (z-3)/(z+1)
    f (f y) = (-y-3)/(y-1) ∧ f ((-y-3)/(y-1)) = y := by
  dsimp
  have h1 : (y-3)/(y+1)+1 ≠ 0 := by
    intro hz
    field_simp at hz
    exact hm (by linarith)
  have h2 : (-y-3)/(y-1)+1 ≠ 0 := by
    intro hz
    field_simp at hz
    linarith
  constructor
  · apply (div_eq_iff h1).mpr
    field_simp
    ring
  · apply (div_eq_iff h2).mpr
    field_simp
    ring

#print axioms no_threeOrbit
#print axioms orderThreeIterates

end EffectiveHeights.RankOne
