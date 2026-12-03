import EffectiveHeights.RankOne.LargeMask
import EffectiveHeights.RankOne.RationalWord
import EffectiveHeights.RankOne.SmallElimination
import Mathlib.FieldTheory.Finite.Basic

/-! Passage from the normalized rational trace to the modular mask test.
The specialization of the selected point ordinates is explicit. -/

namespace EffectiveHeights.RankOne.Sieve

open ClearedReduction
open SmallShifted (ShiftedNormalization parameterValue coefficient translate xMultiple yMultiple)

def normalizedKey {order : ℕ} {L : Line} {P : CyclicPresentation L}
    (N : ShiftedNormalization order P) : OffsetWord :=
  ((P.word.entry 0,N.offsetIndex 0),(P.word.entry 1,N.offsetIndex 1),
    (P.word.entry 2,N.offsetIndex 2))

def normalizedY {order : ℕ} {L : Line} {P : CyclicPresentation L}
    (N : ShiftedNormalization order P) (i : Fin 3) : ℚ :=
  translate order N.q (xMultiple order N.q (P.word.entry i))
    (yMultiple order N.q (P.word.entry i)) (N.offsetIndex i)

private theorem coefficient_residue {p order : ℕ} [Fact p.Prime]
    {q : ℚ} {r kmod : ℤ} {ys : Array ℤ} (hq : HasResidue q (r : ZMod p))
    (htable : ordinateTable order p r = some (kmod,ys)) :
    HasResidue ((coefficient order).eval q) (kmod : ZMod p) := by
  let t : ℤ := (if order = 2 then r^3 else r*r-1) % (p : ℤ)
  have h₁ : HasResidue (1 : ℚ) (1 : ZMod p) :=
    ⟨⟨1,1⟩,by simp [Fraction.val],by simp,by simp [Fraction.val]⟩
  have ht : HasResidue (parameterValue order q) (t : ZMod p) := by
    rcases eq_or_ne order 2 with he | he
    · simpa [parameterValue,t,he,ZMod.intCast_mod,pow_succ] using (hq.times hq).times hq
    · simpa [parameterValue,t,he,ZMod.intCast_mod,pow_two] using (hq.times hq).minus h₁
  have hu := ht.plus h₁
  have hc : kmod = (t*t*(t+1)^3) % (p : ℤ) := by
    by_cases ho : order = 2
    · simp only [ordinateTable,if_pos ho] at htable
      simp only [t,if_pos ho]
      split at htable
      · cases htable
      · exact (Prod.mk.inj (Option.some.inj htable)).1.symm
    · simp only [ordinateTable,if_neg ho] at htable
      simp only [t,if_neg ho]
      split at htable
      · cases htable
      · exact (Prod.mk.inj (Option.some.inj htable)).1.symm
  rw [SmallShifted.eval_coefficient, hc]
  simpa [ZMod.intCast_mod,pow_succ] using (ht.times ht).times ((hu.times hu).times hu)

private theorem cast_good_of_row {p order : ℕ} [Fact p.Prime] {r kmod : ℤ}
    {ys : Array ℤ} (htable : ordinateTable order p r = some (kmod,ys)) :
    seedCoefficient order (r : ZMod p) = (kmod : ZMod p) ∧ (kmod : ZMod p) ≠ 0 := by
  let t := (if order = 2 then r^3 else r*r-1) % (p : ℤ)
  let k := (t*t*(t+1)^3) % (p : ℤ)
  change (if k = 0 then none else some (k,_)) = some (kmod,ys) at htable
  have ⟨hk,hmod⟩ : k ≠ 0 ∧ k = kmod := by
    split at htable
    · cases htable
    · exact ⟨by assumption,(Prod.mk.inj (Option.some.inj htable)).1⟩
  have hp : (0 : ℤ) < p := by exact_mod_cast (Fact.out : p.Prime).pos
  subst kmod
  constructor
  · by_cases h : order = 2 <;>
      simp [k,t,h,seedCoefficient,seedParameter,ZMod.intCast_mod,pow_two]
  · intro hz
    have hz' := Int.dvd_iff_emod_eq_zero.mp ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hz)
    exact hk (by simpa only [k,Int.emod_emod] using hz')

theorem shifted_ordinates_specialize
    {p : ℕ} [Fact p.Prime] (hp : 3 < p) {order : ℕ} (ho : order=2 ∨ order=3)
    {L : Line} {P : CyclicPresentation L} (N : ShiftedNormalization order P)
    (hw : P.word ∈ certifiedWords)
    {r kmod : ℤ} {ys : Array ℤ} (hq : HasResidue N.q (r : ZMod p))
    (hrow : ordinateTable order p r = some (kmod,ys)) :
    SelectedOrdinatesSpecialize p (normalizedY N) (chosenOrdinates order p ys (normalizedKey N)) := by
  obtain ⟨hk,hkn⟩ := cast_good_of_row hrow
  have hn {n : ℤ} (h₀ : 0 < n) (hl : n < p) : (n : ZMod p) ≠ 0 := by
    intro hz
    have hz' := Int.dvd_iff_emod_eq_zero.mp ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hz)
    rw [Int.emod_eq_of_lt (by omega) hl] at hz'
    omega
  have hkq := (coefficient_residue hq hrow).rational_ne_zero hkn
  have hc : seedCoefficient order N.q = (coefficient order).eval N.q := by
    rw [SmallShifted.eval_coefficient]
    by_cases h : order = 2 <;>
      simp [seedCoefficient,seedParameter,parameterValue,h,pow_two]
  let G := ShiftedSeeds.of_good ho (by norm_num : (2 : ℚ) ≠ 0) (by norm_num) (by rwa [hc])
  let g := ShiftedSeeds.of_good (q := (r : ZMod p)) ho
    (by simpa using hn (n := 2) (by omega) (by omega))
    (by simpa using hn (n := 3) (by omega) (by omega)) (by rwa [hk])
  obtain ⟨hκ,hG,hT⟩ := seed_residues hq G g
  have h₀ : HasResidue (0 : ℚ) (0 : ZMod p) := by simpa using residue_int (ZMod p) 0
  have hg : g.generator ≠ 0 := WeierstrassCurve.Affine.Point.some_ne_zero g.generatorSmooth
  have h₂ : (2 : ZMod p) ≠ 0 := by simpa using hn (n := 2) (by omega) (by omega)
  have hk' : seedCoefficient order (r : ZMod p) ≠ 0 := by rwa [hk]
  intro _ i a hi
  let v := shiftedY order p ys (P.word.entry i,N.offsetIndex i)
  have hread : chosenOrdinates order p ys (normalizedKey N) i =
      (if v = -1 then none else some v) := by
    fin_cases i <;> rfl
  rw [hread] at hi
  have hv : v ≠ -1 := by
    intro hz
    simp [hz] at hi
  have hval : v = a := by simpa [hv] using hi
  have hindex : wordIndex P.word ≤ 34 :=
    of_decide_eq_true (List.all_eq_true.mp word_certificate_stats.2.2.2.2.1 _ hw)
  have hbound : (P.word.entry i).natAbs ≤ 34 := by
    rcases (max_le_iff.mp hindex).imp_right max_le_iff.mp with ⟨h0,h1,h2⟩
    fin_cases i <;> assumption
  have hv' := shiftedY_ordinate ho g h₂ hk' hrow (SmallShifted.index_ne_zero P i) hbound
    (N.offsetIndex_lt i) hv
  change affineOrdinate (P.word.entry i • g.generator + N.offsetIndex i • g.torsion) =
    some (v : ZMod p) at hv'
  rw [hval] at hv'
  exact anchored_word_ordinate_specializes h₀ hκ hG hg hT
    (normalized_rational_ordinate ho N G i) hv'

theorem normalized_trace_allows
    {p : ℕ} [Fact p.Prime] (hp : 3 < p) {order : ℕ} (ho : order=2 ∨ order=3)
    {L : Line} {P : CyclicPresentation L} (N : ShiftedNormalization order P)
    (hw : P.word ∈ certifiedWords)
    (r : ℤ) (hq : HasResidue N.q (r : ZMod p)) :
    allows order p (ordinateTable order p r) (normalizedKey N) = true := by
  rcases htable : ordinateTable order p r with _ | ⟨k,ys⟩
  · rfl
  · obtain ⟨κ,hval,hden,hk⟩ := coefficient_residue hq htable
    exact allows_of_specialization order k ys _ κ (normalizedY N) hden hk
      (shifted_ordinates_specialize hp ho N hw hq htable) (by rw [hval]; exact N.trace)

set_option maxRecDepth 8192 in
theorem normalized_key_mem {order : ℕ} {L : Line} {P : CyclicPresentation L}
    (N : ShiftedNormalization order P) (hw : P.word ∈ certifiedWords)
    (hi : 7 ≤ wordIndex P.word) : normalizedKey N ∈ cases order := by
  have hwords : wordRows.flatten = certifiedWords := by
    rw [certifiedWords_agree]
    rfl
  have hw' : P.word ∈ shiftedWords := by
    apply List.mem_filter.mpr
    exact ⟨by rwa [hwords], decide_eq_true hi⟩
  have hn : ¬ (N.offsetIndex 0 = 0 ∧ N.offsetIndex 1 = 0 ∧ N.offsetIndex 2 = 0) := by
    rintro ⟨h₀,h₁,h₂⟩
    obtain ⟨i,hi⟩ := N.shifted
    fin_cases i <;> contradiction
  unfold cases
  apply List.mem_flatMap.mpr
  refine ⟨P.word,hw',?_⟩
  unfold casesForWord
  apply List.mem_flatMap.mpr
  refine ⟨N.offsetIndex 0,List.mem_range.mpr (N.offsetIndex_lt 0),?_⟩
  apply List.mem_flatMap.mpr
  refine ⟨N.offsetIndex 1,List.mem_range.mpr (N.offsetIndex_lt 1),?_⟩
  apply List.mem_filterMap.mpr
  exact ⟨N.offsetIndex 2,List.mem_range.mpr (N.offsetIndex_lt 2),if_neg hn⟩

/-- The box bound on the rational torsion parameter gives membership in the
enumerated parameter list. Regularity removes all the omitted parameters. -/
theorem parameter_mem {order height : ℕ} (ho : order=2 ∨ order=3)
    {L : Line} {P : CyclicPresentation L} (N : ShiftedNormalization order P)
    (hH : max N.q.num.natAbs N.q.den ≤ height) :
    (N.q.num,N.q.den) ∈ parameters order height := by
  let q := N.q
  change max q.num.natAbs q.den ≤ height at hH
  change (q.num,q.den) ∈ parameters order height
  have ⟨hn,hd⟩ := max_le_iff.mp hH
  have hdpos : 0 < q.den := q.den_pos
  let i := (q.num+(height : ℤ)).toNat
  have hnum : -(height : ℤ) ≤ q.num ∧ q.num ≤ height := by
    change q.num.natAbs ≤ height at hn
    omega
  have hi : (i : ℤ) = q.num+(height : ℤ) := Int.toNat_of_nonneg (by omega)
  have hi' : i < 2*height+1 := by omega
  have hcop : Int.gcd q.num q.den = 1 := q.reduced
  have hreg : excluded order q.num q.den = false := by
    cases he : excluded order q.num q.den
    · rfl
    · exfalso
      change ((q.den == 1) && SmallShifted.allowed order q.num) = true at he
      simp only [Bool.and_eq_true,beq_iff_eq] at he
      have hq : q = (q.num : ℚ) := by
        simpa [he.1] using (Rat.num_div_den q).symm
      exact SmallShifted.avoid_roots ho N.param_ne_zero N.param_ne_neg_one N.param_ne_eight
        _ he.2 hq
  unfold parameters
  apply List.mem_flatMap.mpr
  refine ⟨i,List.mem_range.mpr hi',?_⟩
  unfold parameterRow
  have hn' : (i : ℤ)-height = q.num := by omega
  rw [hn']
  apply List.mem_filterMap.mpr
  refine ⟨q.den,List.mem_range'.mpr ⟨q.den-1,by omega,by omega⟩,?_⟩
  simp [hcop,hreg]

private theorem residue_of_num_den {p : ℕ} [Fact p.Prime] (q : ℚ) (hp : 2 ≤ p)
    (hden : q.den % p ≠ 0) :
    HasResidue q
      ((((q.num * ((q.den % p : ℕ) : ℤ) ^ (p-2)) % (p : ℤ)).toNat : ℕ) : ZMod p) := by
  have hp0 : (p : ℤ) ≠ 0 := by omega
  have hd : (q.den : ZMod p) ≠ 0 := by
    intro hz
    have hz' : ((q.den : ℤ) : ZMod p) = 0 := by simpa using hz
    have hh := (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hz'
    exact hden (Nat.mod_eq_zero_of_dvd (by exact_mod_cast hh))
  have hi : (q.den : ZMod p) ^ (p-2) = (q.den : ZMod p)⁻¹ := by
    apply eq_inv_of_mul_eq_one_left
    rw [← pow_succ, show p-2+1=p-1 by omega]
    exact ZMod.pow_card_sub_one_eq_one hd
  refine ⟨⟨q.num,q.den⟩,?_,by simpa using hd,?_⟩
  · simpa [Fraction.val] using Rat.num_div_den q
  · have hr : 0 ≤ (q.num * ((q.den % p : ℕ) : ℤ) ^ (p-2)) % (p : ℤ) :=
      Int.emod_nonneg _ hp0
    rw [← Int.cast_natCast (R := ZMod p), Int.toNat_of_nonneg hr, ZMod.intCast_mod]
    simp [Fraction.val,hi,div_eq_mul_inv]

private theorem selected_bit
    {order : ℕ} (ho : order=2 ∨ order=3)
    {L : Line} {P : CyclicPresentation L} (N : ShiftedNormalization order P)
    (hw : P.word ∈ certifiedWords)
    {stage : PackedStage} [Fact stage.1.Prime] (hp : 3 < stage.1)
    {i b : ℕ} (hkey : (cases order)[i]? = some (normalizedKey N))
    (hcheck : ∀ r b, stage.2[r]?.join = some b → directMaskRowMatches order stage r = true)
    (hmask : selectedMask (N.q.num,N.q.den) stage = some b) : b.testBit i = true := by
  have hden : N.q.den % stage.1 ≠ 0 := by
    intro hz
    simp [selectedMask,hz] at hmask
  let r := ((N.q.num * ((N.q.den % stage.1 : ℕ) : ℤ) ^ (stage.1-2)) % (stage.1 : ℤ)).toNat
  have hrow : stage.2[r]?.join = some b := by simpa [selectedMask,hden,r] using hmask
  rw [direct_mask_bit hrow (hcheck r b hrow) hkey]
  exact normalized_trace_allows hp ho N hw (r : ℤ)
    (by
      rw [Int.cast_natCast]
      exact residue_of_num_den N.q (by omega : 2 ≤ stage.1) hden)

private theorem candidate_no_packed {order height count : ℕ} {stages : Array PackedStage}
    (ho : order=2 ∨ order=3)
    (maskChecks : MaskChecks order stages)
    (hprimes : stages.toList.all (fun s => decide (3 < s.1 ∧ s.1.Prime)) = true)
    (hcount : (cases order).length = count)
    (empty : ∀ q ∈ parameters order height, packedAfter stages count q = 0)
    {L : Line} {P : CyclicPresentation L} (N : ShiftedNormalization order P)
    (hw : P.word ∈ certifiedWords) (hlarge : 7 ≤ wordIndex P.word)
    (hbox : (N.q.num,N.q.den) ∈ parameters order height) : False := by
  obtain ⟨i,hi,hentry⟩ := List.mem_iff_getElem.mp (normalized_key_mem N hw hlarge)
  have hkey : (cases order)[i]? = some (normalizedKey N) := by
    rw [List.getElem?_eq_getElem hi,hentry]
  have hi' : i < count := hcount ▸ hi
  have keep : ∀ stage ∈ stages.toList, ∀ b,
      selectedMask (N.q.num,N.q.den) stage = some b → b.testBit i = true := by
    intro stage hs b hb
    have ⟨hp,hprime⟩ := of_decide_eq_true (List.all_eq_true.mp hprimes _ hs)
    let : Fact stage.1.Prime := ⟨hprime⟩
    exact selected_bit ho N hw hp hkey (maskChecks stage hs) hb
  have hbit := packedAfter_sound hi' keep
  rw [empty _ hbox] at hbit
  simp at hbit

theorem large_two_by_sieve
    (maskChecks : MaskChecks 2 packedTwo)
    {L : Line} {P : CyclicPresentation L} (N : ShiftedNormalization 2 P)
    (hw : P.word ∈ certifiedWords) (hi : 7 ≤ wordIndex P.word)
    (hbox : (N.q.num,N.q.den) ∈ parameters 2 8) : False :=
  candidate_no_packed (Or.inl rfl) maskChecks two_good_primes
    cases_two_count (fun _ => packed_two_empty_at) N hw hi hbox

theorem large_three_by_sieve
    (maskChecks : MaskChecks 3 packedThree)
    {L : Line} {P : CyclicPresentation L} (N : ShiftedNormalization 3 P)
    (hw : P.word ∈ certifiedWords) (hi : 7 ≤ wordIndex P.word)
    (hbox : (N.q.num,N.q.den) ∈ parameters 3 38) : False :=
  candidate_no_packed (Or.inr rfl) maskChecks three_good_primes
    cases_three_count (fun _ => packed_three_empty_at) N hw hi hbox

#print axioms shifted_ordinates_specialize
#print axioms normalized_trace_allows
#print axioms normalized_key_mem
#print axioms parameter_mem
#print axioms large_two_by_sieve
#print axioms large_three_by_sieve

end EffectiveHeights.RankOne.Sieve
