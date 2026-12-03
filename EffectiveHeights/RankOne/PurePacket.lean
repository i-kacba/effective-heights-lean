import EffectiveHeights.RankOne.RankOneCore
import EffectiveHeights.RankOne.PureMultiples
import EffectiveHeights.RankOne.PureFactors

/-! The pure-word input of the rank-one classification, obtained from the
kernel-checked trace calculation and the actual rational point group. -/

namespace EffectiveHeights.RankOne

open PureMultiples (coordinates ordinate)

private def Line.abscissa (L : Line) : Fin 3 → ℚ :=
  ![markX (L.b : ℚ) L.c, markX (L.c : ℚ) L.a, markX (L.a : ℚ) L.b]

private theorem coordinates_cast_packet {d d' : ℚ} (h : d=d') (P : MordellPoint (16*d)) :
    coordinates (cast (congrArg (fun D => MordellPoint (16*D)) h) P) = coordinates P := by
  subst d'
  rfl

private theorem Line.coordinates_packet (L : Line) (i : Fin 3) :
    coordinates (L.point i) = some (L.abscissa i,L.ordinate i) := by
  fin_cases i
  · rfl
  · simp [Line.point,Line.abscissa,Line.ordinate]
    exact coordinates_cast_packet (packetDiscriminant_rotate (L.a : ℚ) L.b L.c) _
  · simp [Line.point,Line.abscissa,Line.ordinate]
    exact coordinates_cast_packet
      ((packetDiscriminant_rotate (L.b : ℚ) L.c L.a).trans
        (packetDiscriminant_rotate (L.a : ℚ) L.b L.c)) _

private theorem Line.abscissae_distinct (L : Line) : Function.Injective L.abscissa := by
  have ha : (L.a : ℚ) ≠ 0 := by exact_mod_cast L.nonzero.1
  have hb : (L.b : ℚ) ≠ 0 := by exact_mod_cast L.nonzero.2.1
  have hc : (L.c : ℚ) ≠ 0 := by exact_mod_cast L.nonzero.2.2
  have hab : (L.a : ℚ) ≠ L.b := by exact_mod_cast L.scalene.1
  have hac : (L.a : ℚ) ≠ L.c := by exact_mod_cast L.scalene.2.1
  have hbc : (L.b : ℚ) ≠ L.c := by exact_mod_cast L.scalene.2.2
  have hn (a b c : ℚ) (hc : c ≠ 0) (hn : b ≠ a) :
      markX b c ≠ markX c a := by
    intro he
    have hz : (b-a)*c = 0 := by unfold markX at he; linear_combination he / 4
    exact (mul_ne_zero (sub_ne_zero.mpr hn) hc) hz
  have h01 := hn (L.a : ℚ) L.b L.c hc hab.symm
  have h12 := hn (L.b : ℚ) L.c L.a ha hbc.symm
  have h20 := hn (L.c : ℚ) L.a L.b hb hac
  intro i j h
  fin_cases i <;> fin_cases j
  · rfl
  · exact (h01 h).elim
  · exact (h20 h.symm).elim
  · exact (h01 h.symm).elim
  · rfl
  · exact (h12 h).elim
  · exact (h20 h).elim
  · exact (h12 h.symm).elim
  · rfl

set_option maxRecDepth 8192 in
theorem certifiedWords_agree : certifiedWords = PureFactors.certifiedRows.flatten := by
  decide +kernel

theorem ratios_agree (t : ℚ) (n : ℕ) :
    PureFactors.Trace.ratios t n = PureMultiples.ratios t n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [PureFactors.Trace.ratios,PureMultiples.ratios,PureMultiples.step,ih]

theorem pureWords_proved (L : Line) (P : CyclicPresentation L)
    (hw : P.word ∈ certifiedWords) (hT : ∀ i, P.offset i = 0) :
    ExceptionalOrdinates L := by
  cases hG : P.generator with
  | zero =>
    exact (P.generator_nontorsion ⟨1, by decide, by rw [one_nsmul,hG]; rfl⟩).elim
  | some x y h =>
    let G : MordellPoint L.k := .some x y h
    have hG' : P.generator = G := hG
    have horder : PureMultiples.InfiniteOrder G := by
      intro n hn hz
      exact P.generator_nontorsion ⟨n, hn, by rwa [hG']⟩
    have hm (i : Fin 3) : L.point (P.order i) = P.word.entry i • G := by
      simpa only [hT i, hG', add_zero] using P.mark_eq i
    rcases hword : P.word with ⟨a,b,c⟩
    have hnorm := P.normal
    rw [hword] at hnorm
    change 1 ≤ a ∧ a ≤ b ∧ (c < 0 ∨ b ≤ c) at hnorm
    have ha : 0 < a := by omega
    have hb : 0 < b := by omega
    have hc : c ≠ 0 := by omega
    have hentry (i : Fin 3) : P.word.entry i ≠ 0 := by
      fin_cases i
      · simpa [hword,Word.entry] using ne_of_gt ha
      · simpa [hword,Word.entry] using ne_of_gt hb
      · simpa [hword,Word.entry] using hc
    let t := x^3/L.k
    have hcoord (i : Fin 3) :
        coordinates (P.word.entry i • G) =
          some (x*(PureMultiples.ratios t ((P.word.entry i).natAbs-1)).1,
            ((P.word.entry i).sign : ℚ)*(y*(PureMultiples.ratios t ((P.word.entry i).natAbs-1)).2)) :=
      PureMultiples.signed_coordinates L.k_ne_zero h horder (hentry i)
    have hAbs : Function.Injective (fun i => (P.word.entry i).natAbs) := by
      intro i j he
      apply P.order.injective
      apply L.abscissae_distinct
      have hi := (L.coordinates_packet (P.order i)).symm.trans
        ((congrArg coordinates (hm i)).trans (hcoord i))
      have hj := (L.coordinates_packet (P.order j)).symm.trans
        ((congrArg coordinates (hm j)).trans (hcoord j))
      have H := congrArg Prod.fst (Option.some.inj hi)
      have J := congrArg Prod.fst (Option.some.inj hj)
      exact H.trans ((congrArg (fun n => x*(PureMultiples.ratios t (n-1)).1) he).trans J.symm)
    have habs01 : a.natAbs ≠ b.natAbs := by
      simpa [hword,Word.entry] using hAbs.ne (by decide : (0 : Fin 3) ≠ 1)
    have habs02 : a.natAbs ≠ c.natAbs := by
      simpa [hword,Word.entry] using hAbs.ne (by decide : (0 : Fin 3) ≠ 2)
    have habs12 : b.natAbs ≠ c.natAbs := by
      simpa [hword,Word.entry] using hAbs.ne (by decide : (1 : Fin 3) ≠ 2)
    have hmember : (a,b,c) ∈ PureFactors.pureWords := by
      apply List.mem_filter.mpr
      refine ⟨?_, by simp [habs01,habs02,habs12]⟩
      simpa [certifiedWords_agree,hword] using hw
    have hY (i : Fin 3) : ordinate (P.word.entry i • G) = L.ordinate (P.order i) := by
      change ((coordinates (P.word.entry i • G)).map Prod.snd).getD 0 = L.ordinate (P.order i)
      rw [← hm i, L.coordinates_packet]
      rfl
    have hA : ordinate (a • G) = L.ordinate (P.order 0) := by
      simpa [hword,Word.entry] using hY 0
    have hB : ordinate (b • G) = L.ordinate (P.order 1) := by
      simpa [hword,Word.entry] using hY 1
    have hC : ordinate (c • G) = L.ordinate (P.order 2) := by
      simpa [hword,Word.entry] using hY 2
    have hpacket := L.ordered_packet_relation (P.order 0) (P.order 1) (P.order 2)
      (P.order.injective.ne (by decide)) (P.order.injective.ne (by decide))
      (P.order.injective.ne (by decide))
    rw [← hA, ← hB, ← hC] at hpacket
    have htrace := PureMultiples.pure_packet_trace L.k_ne_zero h horder ha hb hc hpacket
    have hZ : PureFactors.Trace.normalizedTrace t (a,b,c) = 0 := by
      let U := (PureFactors.Trace.ratios t (a.natAbs-1)).2
      let V := (PureFactors.Trace.ratios t (b.natAbs-1)).2
      let W := (PureFactors.Trace.ratios t (c.natAbs-1)).2
      let e := (Int.sign (a*b) : ℚ)
      let f := (Int.sign (a*c) : ℚ)
      change 1+(t+1)*(U*(e*V)+U*(f*W)+(e*V)*(f*W)) = 0
      simpa [U,V,W,e,f,ratios_agree,
        Int.sign_mul,Int.sign_eq_one_of_pos ha,Int.sign_eq_one_of_pos hb,t] using htrace
    have ⟨ht0,ht1,ht8,_⟩ := PureMultiples.parameter_regular L.k_ne_zero h horder
    have hv (i : ℕ) (hi : 0 < i) : (PureFactors.Trace.ratios t i).1 ≠ 1 := by
      rw [ratios_agree]
      obtain ⟨n,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt hi)
      exact PureMultiples.ratio_abscissa_ne_one L.k_ne_zero h horder n
    obtain ⟨hex,ht2⟩ := PureFactors.Trace.normalizedTrace_complete hmember t ht0 ht1 ht8 hv hZ
    injection hex with ea ebc
    injection ebc with eb ec
    obtain ⟨s,h0,h1,h2⟩ := PureMultiples.exceptional_ordinates L.k_ne_zero h horder ht2
    refine ⟨P.order,s,?_,?_,?_⟩
    · rw [← hA,ea,one_zsmul]
      exact h0
    · rw [← hB,eb,show (2 : ℤ) = ((2 : ℕ) : ℤ) by rfl,natCast_zsmul]
      exact h1
    · rw [← hC,ec,show (3 : ℤ) = ((3 : ℕ) : ℤ) by rfl,natCast_zsmul]
      exact h2

#print axioms pureWords_proved

end EffectiveHeights.RankOne
