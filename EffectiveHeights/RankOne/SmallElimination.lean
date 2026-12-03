import EffectiveHeights.RankOne.SmallPoint

/-! A checked arithmetic range excludes the corresponding rational shifted
presentations once the rational torsion family is supplied. -/

namespace EffectiveHeights.RankOne.SmallShifted

open PureMultiples (ordinate InfiniteOrder)

/-- Complete arithmetic coverage for one fixed word in one torsion family. -/
def Covers (order : ℕ) (w : Word) : Prop :=
  ∀ o ∈ offsetChoices order, ∃ c : Certificate,
    c.word = w ∧ c.offsets = o ∧ check order (table order) c = true

theorem covers_of_chunk {order start count : ℕ} {cases : List Certificate}
    (h : checkChunk order start count (table order) cases = true) {w : Word}
    (hw : w ∈ (smallWords.drop start).take count) : Covers order w := by
  intro o ho
  obtain ⟨c,_,hc⟩ := checked_case_of_mem h (List.mem_flatMap.mpr ⟨w,hw,List.mem_map.mpr ⟨o,ho,rfl⟩⟩)
  exact ⟨c,hc⟩

theorem covers_take_add {order start count : ℕ} {cases : List Certificate}
    (hprev : ∀ w ∈ smallWords.take start, Covers order w)
    (h : checkChunk order start count (table order) cases = true) :
    ∀ w ∈ smallWords.take (start+count), Covers order w := by
  intro w hw
  rw [List.take_add,List.mem_append] at hw
  exact hw.elim (hprev w) (covers_of_chunk h)

theorem certified_small_word {w : Word} (h : w ∈ certifiedWords) (hi : wordIndex w ≤ 6) :
    w ∈ smallWords := by
  apply List.mem_filter.mpr
  rw [certifiedWords_agree] at h
  exact ⟨h,decide_eq_true hi⟩

theorem index_ne_zero {L : Line} (P : CyclicPresentation L) (i : Fin 3) :
    P.word.entry i ≠ 0 := by
  rcases hw : P.word with ⟨a,b,c⟩
  have hn := P.normal
  rw [hw] at hn
  change 1 ≤ a ∧ a ≤ b ∧ (c<0 ∨ b≤c) at hn
  fin_cases i
  · change a ≠ 0
    omega
  · change b ≠ 0
    omega
  · change c ≠ 0
    omega

private theorem indices_regular {L : Line} (P : CyclicPresentation L) (hw : wordIndex P.word ≤ 6)
    (i : Fin 3) : P.word.entry i ≠ 0 ∧ (P.word.entry i).natAbs ≤ 6 := by
  rcases hw' : P.word with ⟨a,b,c⟩
  have hn := P.normal
  rw [hw'] at hn hw
  change 1 ≤ a ∧ a ≤ b ∧ (c<0 ∨ b≤c) at hn
  change max a.natAbs (max b.natAbs c.natAbs) ≤ 6 at hw
  obtain ⟨ha,hb,hc⟩ := (max_le_iff.mp hw).imp_right max_le_iff.mp
  fin_cases i
  · exact ⟨by change a ≠ 0; omega,ha⟩
  · exact ⟨by change b ≠ 0; omega,hb⟩
  · exact ⟨by change c ≠ 0; omega,hc⟩

private theorem offsets_in_choices {order : ℕ} (J : Fin 3 → ℕ)
    (hJ : ∀ i, J i < order) (hne : ∃ i, J i ≠ 0) :
    (J 0,J 1,J 2) ∈ offsetChoices order := by
  have hne' : (J 0,J 1,J 2) ≠ (0,0,0) := by
    intro hz
    obtain ⟨i,hi⟩ := hne
    fin_cases i
    · exact hi (congrArg Prod.fst hz)
    · exact hi (congrArg (fun p : Offsets => p.2.1) hz)
    · exact hi (congrArg (fun p : Offsets => p.2.2) hz)
  unfold offsetChoices
  apply List.mem_flatMap.mpr
  refine ⟨J 0,List.mem_range.mpr (hJ 0),?_⟩
  apply List.mem_flatMap.mpr
  refine ⟨J 1,List.mem_range.mpr (hJ 1),?_⟩
  apply List.mem_filterMap.mpr
  exact ⟨J 2,List.mem_range.mpr (hJ 2),if_neg hne'⟩

theorem avoid_roots {order : ℕ} (hm : order=2 ∨ order=3) {q : ℚ}
    (ht : parameterValue order q ≠ 0) (h1 : parameterValue order q+1 ≠ 0)
    (h8 : parameterValue order q ≠ 8) :
    ∀ r : ℤ, allowed order r = true → q ≠ r := by
  intro r hr hq
  subst q
  rcases hm with rfl | rfl
  · simp only [allowed,if_true,Bool.or_eq_true,beq_iff_eq] at hr
    rcases hr with (hr|hr)|hr
    · exact h1 (by norm_num [parameterValue,hr])
    · exact ht (by norm_num [parameterValue,hr])
    · exact h8 (by norm_num [parameterValue,hr])
  · simp only [allowed,if_neg (by decide : (3:ℕ)≠2),Bool.or_eq_true,beq_iff_eq] at hr
    rcases hr with (((hr|hr)|hr)|hr)|hr
    · exact h8 (by norm_num [parameterValue,hr])
    · exact ht (by norm_num [parameterValue,hr])
    · exact h1 (by norm_num [parameterValue,hr])
    · exact ht (by norm_num [parameterValue,hr])
    · exact h8 (by norm_num [parameterValue,hr])

private theorem exclude_scaled {L : Line} (P : CyclicPresentation L)
    {order : ℕ} (hof : order=2 ∨ order=3) (cov : Covers order P.word)
    (hw : wordIndex P.word ≤ 6) {q s : ℚ} (hs : s^6*L.k = (coefficient order).eval q)
    (hk : (coefficient order).eval q ≠ 0)
    (ht : parameterValue order q ≠ 0) (h1 : parameterValue order q+1 ≠ 0)
    (h8 : parameterValue order q ≠ 8)
    (hvert : ∀ i, 0 < i → (PureFactors.Trace.ratios (parameterValue order q) i).1 ≠ 1)
    (J : Fin 3 → ℕ) (hJ : ∀ i, J i < order) (hne : ∃ i, J i ≠ 0)
    (hcoord : ∀ i,
      let n := P.word.entry i
      translationRegular order q (xMultiple order q n) (yMultiple order q n) (J i) ∧
        s^3*L.ordinate (P.order i) =
          translate order q (xMultiple order q n) (yMultiple order q n) (J i)) : False := by
  let o := (J 0,J 1,J 2)
  obtain ⟨cert,hwc,hoc,hcheck⟩ := cov o (offsets_in_choices J hJ hne)
  have he (i : Fin 3) :
      let n := P.word.entry i
      let row := ordinateAt order (table order) n (J i)
      evaluateDenominator row q ≠ 0 ∧
      ordinateValue row q = s^3*L.ordinate (P.order i) := by
    obtain ⟨hd,hv⟩ := ordinate_specializes hof (indices_regular P hw i).1
      (indices_regular P hw i).2 (hJ i) q ht h1 hvert (hcoord i).1
    exact ⟨hd,hv.trans (hcoord i).2.symm⟩
  have hm := checked_trace_ne hcheck q (avoid_roots hof ht h1 h8) hk
  rw [hwc,hoc] at hm
  have hnon := hm (he 0).1 (he 1).1 (he 2).1
  apply hnon
  change (coefficient order).eval q+
      ordinateValue (ordinateAt order (table order) (P.word.entry 0) (J 0)) q *
      ordinateValue (ordinateAt order (table order) (P.word.entry 1) (J 1)) q+
      ordinateValue (ordinateAt order (table order) (P.word.entry 0) (J 0)) q *
      ordinateValue (ordinateAt order (table order) (P.word.entry 2) (J 2)) q+
      ordinateValue (ordinateAt order (table order) (P.word.entry 1) (J 1)) q *
      ordinateValue (ordinateAt order (table order) (P.word.entry 2) (J 2)) q = 0
  rw [(he 0).2, (he 1).2, (he 2).2, ← hs]
  have hrel := L.ordered_packet_relation (P.order 0) (P.order 1) (P.order 2)
    (P.order.injective.ne (by decide)) (P.order.injective.ne (by decide)) (P.order.injective.ne (by decide))
  linear_combination s^6*hrel

private theorem scale_two_offset {q x y k e : ℚ} (S : Scaling 2 q x y k)
    (hq : q ≠ 0) (hx : x = -q*e) : S.scale^2*e = twoAbscissa q := by
  apply mul_left_cancel₀ hq
  have hh := (congrArg (fun u : ℚ => S.scale^2*u) hx).symm.trans S.hx
  unfold twoAbscissa
  simp [parameterValue] at hh ⊢
  linear_combination -hh

private theorem scale_three_offset {q x y k m : ℚ} (S : Scaling 3 q x y k)
    (hq : q ≠ 0) (hy : y = q*m) : S.scale^3*m = parameterValue 3 q*q^3 := by
  apply mul_left_cancel₀ hq
  have hh := (congrArg (fun u : ℚ => S.scale^3*u) hy).symm.trans S.hy
  change S.scale^3*(q*m) = (q^2-1)*((q^2-1)+1)^2 at hh
  change q*(S.scale^3*m) = q*((q^2-1)*q^3)
  linear_combination hh

private theorem ordinate_mark (L : Line) (i : Fin 3) : ordinate (L.point i) = L.ordinate i := by
  have H := L.pointOrdinate i
  cases hP : L.point i with
  | zero => simp [hP,pointOrdinate] at H
  | some x y h =>
    simp [hP,pointOrdinate] at H
    simpa [hP,PureMultiples.ordinate,PureMultiples.coordinates] using H

/-- The arithmetic data after the change of scale. The positive integer
entries of the offset word select the indicated nonzero torsion translates. -/
structure ShiftedNormalization (order : ℕ) {L : Line} (P : CyclicPresentation L) where
  q : ℚ
  scale : ℚ
  scale_ne : scale ≠ 0
  coefficient_eq : scale^6*L.k = (coefficient order).eval q
  param_eq : (pointAbscissa P.generator)^3 / L.k =
    parameterValue order q
  param_ne_zero : parameterValue order q ≠ 0
  param_ne_neg_one : parameterValue order q+1 ≠ 0
  param_ne_eight : parameterValue order q ≠ 8
  ratios_regular : ∀ i, 0 < i → (PureFactors.Trace.ratios (parameterValue order q) i).1 ≠ 1
  offsetIndex : Fin 3 → ℕ
  offsetIndex_lt : ∀ i, offsetIndex i < order
  shifted : ∃ i, offsetIndex i ≠ 0
  coords : ∀ i,
    let n := P.word.entry i
    translationRegular order q (xMultiple order q n) (yMultiple order q n) (offsetIndex i) ∧
      scale^3*L.ordinate (P.order i) =
        translate order q (xMultiple order q n) (yMultiple order q n) (offsetIndex i)

theorem ShiftedNormalization.trace {order : ℕ} {L : Line} {P : CyclicPresentation L}
    (N : ShiftedNormalization order P) :
    let y := fun i =>
      translate order N.q (xMultiple order N.q (P.word.entry i))
        (yMultiple order N.q (P.word.entry i)) (N.offsetIndex i)
    y 0*y 1+y 0*y 2+y 1*y 2+(coefficient order).eval N.q = 0 := by
  dsimp only
  rw [← (N.coords 0).2,← (N.coords 1).2,← (N.coords 2).2, ← N.coefficient_eq]
  have hrel := L.ordered_packet_relation (P.order 0) (P.order 1) (P.order 2)
    (P.order.injective.ne (by decide)) (P.order.injective.ne (by decide)) (P.order.injective.ne (by decide))
  linear_combination N.scale^6*hrel

theorem normalize_two {L : Line} (P : CyclicPresentation L)
    (hshift : ∃ i, P.offset i ≠ 0) (hfam : OrderTwoOffsets L P) :
    Nonempty (ShiftedNormalization 2 P) := by
  classical
  obtain ⟨e,he,hT⟩ := hfam
  have hk := L.k_ne_zero
  have he0 : e ≠ 0 := by
    intro h
    exact hk (by simpa [h] using he.symm)
  let J (i : Fin 3) : ℕ := if P.offset i=0 then 0 else 1
  have hJ (i : Fin 3) : J i < 2 := by unfold J; split <;> decide
  have hOff (i : Fin 3) : P.offset i = twoOffset hk e he (J i) := by
    by_cases h : P.offset i=0
    · simp [twoOffset,J,h]
    · simpa [twoOffset,J,h] using (hT i).resolve_left h
  have hne : ∃ i, J i ≠ 0 := by
    obtain ⟨i,hi⟩ := hshift
    exact ⟨i,by simp [J,hi]⟩
  cases hG : P.generator with
  | zero => exact (P.generator_nontorsion ⟨1,by decide,by rw [one_nsmul,hG];rfl⟩).elim
  | some x y h =>
    have hG' : InfiniteOrder (WeierstrassCurve.Affine.Point.some x y h) := by
      intro i hi hz
      exact P.generator_nontorsion ⟨i,hi,by rwa [hG]⟩
    have hxy : y^2=x^3+L.k := by
      simpa [mordell,WeierstrassCurve.Affine.equation_iff] using h.1
    have ⟨hx,hy⟩ := PureMultiples.affine_nonzero h hG'
    let q := -x/e
    have hq : q ≠ 0 := div_ne_zero (neg_ne_zero.mpr hx) he0
    have htq : x^3/L.k = parameterValue 2 q := order_two_parameter hk he
    have hxq : x = -q*e := by unfold q; field_simp
    obtain ⟨S⟩ := scaling_exists hxy hk hx hy htq
    have heS := scale_two_offset S hq hxq
    have ⟨ht,h1,h8,_⟩ := PureMultiples.parameter_regular hk h hG'
    rw [htq] at ht h1 h8
    have hv (i : ℕ) (hi : 0 < i) : (PureFactors.Trace.ratios (parameterValue 2 q) i).1 ≠ 1 := by
      rw [← htq,ratios_agree]
      obtain ⟨n,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : i≠0)
      exact PureMultiples.ratio_abscissa_ne_one hk h hG' n
    have hp : (pointAbscissa P.generator)^3 / L.k = parameterValue 2 q := by
      simpa [hG,pointAbscissa] using htq
    refine ⟨⟨q,S.scale,S.nonzero,S.hk,hp,ht,h1,h8,hv,J,hJ,hne,?_⟩⟩
    intro i
    obtain ⟨X,Y,hXY,hP,_,hY,hXscale,hYscale⟩ :=
      scaled_multiple S hk h hG' (index_ne_zero P i)
    have hh := scale_two_point S hk he heS hXY hY (J i)
    have hmark := P.mark_eq i
    rw [hG,hP,hOff i] at hmark
    simpa only [hXscale,hYscale,← hmark,ordinate_mark] using hh

theorem normalize_three {L : Line} (P : CyclicPresentation L)
    (hshift : ∃ i, P.offset i ≠ 0) (hfam : OrderThreeOffsets L P) :
    Nonempty (ShiftedNormalization 3 P) := by
  classical
  obtain ⟨m,hm,hT⟩ := hfam
  have hk := L.k_ne_zero
  have hm0 : m ≠ 0 := by
    intro h
    exact hk (by simpa [h] using hm.symm)
  let J (i : Fin 3) : ℕ :=
    if P.offset i=0 then 0 else if P.offset i=shortPoint L.k hk 0 m (by simpa using hm) then 1 else 2
  have hJ (i : Fin 3) : J i < 3 := by
    unfold J
    split
    · decide
    · split <;> decide
  have hOff (i : Fin 3) : P.offset i = threeOffset hk m hm (J i) := by
    by_cases h : P.offset i=0
    · simp [threeOffset,J,h]
    · by_cases h' : P.offset i=shortPoint L.k hk 0 m (by simpa using hm)
      · rw [show J i = 1 by simp only [J,if_neg h,if_pos h']]
        exact h'
      · rw [show J i = 2 by simp only [J,if_neg h,if_neg h']]
        exact ((hT i).resolve_left h).resolve_left h'
  have hne : ∃ i, J i ≠ 0 := by
    obtain ⟨i,hi⟩ := hshift
    refine ⟨i,?_⟩
    unfold J
    rw [if_neg hi]
    split <;> decide
  cases hG : P.generator with
  | zero => exact (P.generator_nontorsion ⟨1,by decide,by rw [one_nsmul,hG];rfl⟩).elim
  | some x y h =>
    have hG' : InfiniteOrder (WeierstrassCurve.Affine.Point.some x y h) := by
      intro i hi hz
      exact P.generator_nontorsion ⟨i,hi,by rwa [hG]⟩
    have hxy : y^2=x^3+L.k := by
      simpa [mordell,WeierstrassCurve.Affine.equation_iff] using h.1
    have ⟨hx,hy⟩ := PureMultiples.affine_nonzero h hG'
    let q := y/m
    have hq : q ≠ 0 := div_ne_zero hy hm0
    have htq : x^3/L.k = parameterValue 3 q := order_three_parameter hm0 hm hxy
    have hyq : y = q*m := by unfold q; field_simp
    obtain ⟨S⟩ := scaling_exists hxy hk hx hy htq
    have hmS := scale_three_offset S hq hyq
    have ⟨ht,h1,h8,_⟩ := PureMultiples.parameter_regular hk h hG'
    rw [htq] at ht h1 h8
    have hv (i : ℕ) (hi : 0 < i) : (PureFactors.Trace.ratios (parameterValue 3 q) i).1 ≠ 1 := by
      rw [← htq,ratios_agree]
      obtain ⟨n,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : i≠0)
      exact PureMultiples.ratio_abscissa_ne_one hk h hG' n
    have hp : (pointAbscissa P.generator)^3 / L.k = parameterValue 3 q := by
      simpa [hG,pointAbscissa] using htq
    refine ⟨⟨q,S.scale,S.nonzero,S.hk,hp,ht,h1,h8,hv,J,hJ,hne,?_⟩⟩
    intro i
    obtain ⟨X,Y,hXY,hP,hX,_,hXscale,hYscale⟩ :=
      scaled_multiple S hk h hG' (index_ne_zero P i)
    have hh := scale_three_point S hk hm hmS hXY hX (J i)
    have hmark := P.mark_eq i
    rw [hG,hP,hOff i] at hmark
    simpa only [hXscale,hYscale,← hmark,ordinate_mark] using hh

private theorem exclude_normalized {order : ℕ} {L : Line} {P : CyclicPresentation L}
    (hof : order=2 ∨ order=3) (cov : Covers order P.word)
    (hw : wordIndex P.word ≤ 6) (N : ShiftedNormalization order P) : False :=
  exclude_scaled P hof cov hw N.coefficient_eq
    (N.coefficient_eq ▸ mul_ne_zero (pow_ne_zero _ N.scale_ne) L.k_ne_zero)
    N.param_ne_zero N.param_ne_neg_one N.param_ne_eight N.ratios_regular
    N.offsetIndex N.offsetIndex_lt N.shifted N.coords

theorem exclude_two {L : Line} (P : CyclicPresentation L) (hw : wordIndex P.word ≤ 6)
    (hshift : ∃ i, P.offset i ≠ 0) (hfam : OrderTwoOffsets L P)
    (cov : Covers 2 P.word) : False := by
  obtain ⟨N⟩ := normalize_two P hshift hfam
  exact exclude_normalized (Or.inl rfl) cov hw N

theorem exclude_three {L : Line} (P : CyclicPresentation L) (hw : wordIndex P.word ≤ 6)
    (hshift : ∃ i, P.offset i ≠ 0) (hfam : OrderThreeOffsets L P)
    (cov : Covers 3 P.word) : False := by
  obtain ⟨N⟩ := normalize_three P hshift hfam
  exact exclude_normalized (Or.inr rfl) cov hw N

#print axioms ShiftedNormalization.trace
#print axioms normalize_two
#print axioms normalize_three
#print axioms exclude_two
#print axioms exclude_three

end EffectiveHeights.RankOne.SmallShifted
