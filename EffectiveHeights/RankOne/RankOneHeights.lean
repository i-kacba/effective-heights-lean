import EffectiveHeights.RankOne.RankOneCore
import EffectiveHeights.RankOne.ParameterHeight

/-! The packet height hypotheses and their consequences for the index word. -/

namespace EffectiveHeights.RankOne

/-- Replacing the positive generator height by its floor gives integer bounds. -/
theorem integer_upper {u : ℤ} {g : ℝ} (hg : 37 / 500 ≤ g)
    (hu : (u : ℝ) * g ≤ 1897672 / 1000000) : u ≤ 25 := by
  by_contra! h
  have h26 : (26 : ℝ) ≤ (u : ℝ) := by exact_mod_cast (show 26 ≤ u by omega)
  nlinarith [mul_nonneg (sub_nonneg.mpr h26) (show 0 ≤ g by linarith)]

theorem integer_lower {u : ℤ} {g : ℝ} (hg : 37 / 500 ≤ g)
    (hu : (u : ℝ) * g ≤ 5009966 / 1000000) : u ≤ 67 := by
  by_contra! h
  have h68 : (68 : ℝ) ≤ (u : ℝ) := by exact_mod_cast (show 68 ≤ u by omega)
  nlinarith [mul_nonneg (sub_nonneg.mpr h68) (show 0 ≤ g by linarith)]

/-- The diagonal and pairing bounds give bounds on the two scaled
coefficients for one ordering. -/
theorem gram_scaled_bounds {a b c : ℤ} {g K X ξ : ℝ}
    (hK : 0 ≤ K) (hξ : -521588 / 1000000 ≤ ξ)
    (diag : (a : ℝ) ^ 2 * g = K + X + ξ)
    (lo : -X - 4488378 / 1000000 ≤ 2 * (b : ℝ) * (c : ℝ) * g)
    (hi : 2 * (b : ℝ) * (c : ℝ) * g ≤ 2 * X + 2752168 / 1000000) :
    ((b*c-a^2 : ℤ) : ℝ)*g ≤ 1897672/1000000 ∧
    ((-2*b*c-a^2 : ℤ) : ℝ)*g ≤ 5009966/1000000 := by
  push_cast
  constructor
  · linarith only [diag, hK, hξ, hi, show
      ((b : ℝ) * c - (a : ℝ) ^ 2) * g =
        (b : ℝ) * c * g - (a : ℝ) ^ 2 * g by ring]
  · linarith only [diag, hK, hξ, lo, show
      (-2 * (b : ℝ) * c - (a : ℝ) ^ 2) * g =
        -2 * (b : ℝ) * c * g - (a : ℝ) ^ 2 * g by ring]

theorem gram_coefficients {a b c : ℤ} {g K X ξ : ℝ}
    (hg : 37 / 500 ≤ g) (hK : 0 ≤ K) (hξ : -521588 / 1000000 ≤ ξ)
    (diag : (a : ℝ) ^ 2 * g = K + X + ξ)
    (lo : -X - 4488378 / 1000000 ≤ 2 * (b : ℝ) * (c : ℝ) * g)
    (hi : 2 * (b : ℝ) * (c : ℝ) * g ≤ 2 * X + 2752168 / 1000000) :
    b*c-a^2 ≤ 25 ∧ -2*b*c-a^2 ≤ 67 := by
  have H := gram_scaled_bounds hK hξ diag lo hi
  exact ⟨integer_upper hg H.1,integer_lower hg H.2⟩

/-- The height-theoretic inputs for an individual packet, with the half-abscissa
Néron–Tate convention. The rational Mordell floor is from Packet §3. The lower
diagonal correction and both bounds for twice the pairing are the outward
decimal endpoints of the Rank-one referee §1, combining the exact real-place
endpoints with the finite residual bounds in Gramproof referee §2 and
its Safe inequalities. The general nine-cell bounds are wider. -/
structure RankOneDeepInputs where
  height : (k : ℚ) → MordellPoint k → ℝ
  floor : ∀ (k : ℚ), k ≠ 0 → ∀ G : MordellPoint k,
    ¬ IsTorsion G → (37/500 : ℝ) ≤ height k G
  cyclicHeight : ∀ (k : ℚ) (G T : MordellPoint k) (a : ℤ), IsTorsion T →
    height k (a • G + T) = (a : ℝ)^2 * height k G
  cyclicPair : ∀ (k : ℚ) (G T U : MordellPoint k) (a b : ℤ),
    IsTorsion T → IsTorsion U →
    let P := a • G + T
    let Q := b • G + U
    height k (P + Q) - height k P - height k Q = 2*(a : ℝ)*b*height k G
  gram : ∀ (L : Line) (i j k : Fin 3), i ≠ j → i ≠ k → j ≠ k →
    let Q := L.point j
    let R := L.point k
    ∃ K X Xω ξ : ℝ, 0 ≤ K ∧ 0 ≤ Xω ∧ Xω ≤ X ∧
      (-521588/1000000 : ℝ) ≤ ξ ∧ ξ ≤ 366205/1000000 ∧
      height L.k (L.point i) = K + X + ξ ∧
      -4488378/1000000 ≤
        height L.k (Q+R) - height L.k Q - height L.k R - (2*X - 3*Xω) ∧
      height L.k (Q+R) - height L.k Q - height L.k R - (2*X - 3*Xω) ≤ 2752168/1000000
  /-- The comparison for (W=x(G)^3/(4k)) gives this bound for (t=4W).
  See *Primitive denominators of cyclic Heron packets*, §3. -/
  naiveComparison : ∀ (k : ℚ), k ≠ 0 → ∀ G : MordellPoint k, ¬ IsTorsion G →
    (rationalHeight ((pointAbscissa G)^3/k) : ℝ) ≤ 72*Real.exp (6*height k G)


theorem presentation_scaled_bounds (deep : RankOneDeepInputs) {L : Line}
    (P : CyclicPresentation L) (i j k : Fin 3) (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    let g := deep.height L.k P.generator
    ((P.word.entry j * P.word.entry k - P.word.entry i ^ 2 : ℤ) : ℝ)*g ≤ 1897672/1000000 ∧
    ((-2 * P.word.entry j * P.word.entry k - P.word.entry i ^ 2 : ℤ) : ℝ)*g ≤ 5009966/1000000 := by
  obtain ⟨K,X,Xω,ξ,hK,hω,hωX,hξ,_,hdiag,hlo,hhi⟩ :=
    deep.gram L (P.order i) (P.order j) (P.order k)
    (P.order.injective.ne hij) (P.order.injective.ne hik) (P.order.injective.ne hjk)
  rw [P.mark_eq i, deep.cyclicHeight _ _ _ _ (P.offset_torsion i)] at hdiag
  simp only [P.mark_eq j, P.mark_eq k,
    deep.cyclicPair _ _ _ _ _ _ (P.offset_torsion j) (P.offset_torsion k)] at hlo hhi
  exact gram_scaled_bounds hK hξ hdiag (by linarith [hlo,hωX]) (by linarith [hhi,hω])

theorem presentation_coefficients (deep : RankOneDeepInputs) {L : Line}
    (P : CyclicPresentation L) (i j k : Fin 3) (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    P.word.entry j * P.word.entry k - P.word.entry i ^ 2 ≤ 25 ∧
    -2 * P.word.entry j * P.word.entry k - P.word.entry i ^ 2 ≤ 67 := by
  have hg := deep.floor L.k L.k_ne_zero P.generator P.generator_nontorsion
  have H := presentation_scaled_bounds deep P i j k hij hik hjk
  exact ⟨integer_upper hg H.1,integer_lower hg H.2⟩

theorem presentation_in_certificate (deep : RankOneDeepInputs) {L : Line}
    (P : CyclicPresentation L) :
    (P.word.1 = P.word.2.1 ∧ P.word.1 = P.word.2.2) ∨ P.word ∈ certifiedWords := by
  rcases hw : P.word with ⟨a,b,c⟩
  change (a = b ∧ a = c) ∨ (a,b,c) ∈ certifiedWords
  have p := presentation_coefficients deep P 0 1 2 (by decide) (by decide) (by decide)
  have q := presentation_coefficients deep P 1 0 2 (by decide) (by decide) (by decide)
  have r := presentation_coefficients deep P 2 0 1 (by decide) (by decide) (by decide)
  have h : boundedCoefficients a b c := by
    simp [hw, Word.entry] at p q r
    refine ⟨?_,?_,?_,?_,?_,?_⟩
    all_goals nlinarith only [p.1,q.1,r.1,p.2,q.2,r.2]
  have hn := P.normal
  rw [hw] at hn
  change 1 ≤ a ∧ a ≤ b ∧ (c < 0 ∨ b ≤ c) at hn
  obtain ⟨ha,hab,hc|hbc⟩ := hn
  · right
    rw [← wordTable_eq_certifiedWords]
    exact mixed_mem_wordTable ha hab hc h
  · by_cases he : a = c
    · left
      exact ⟨by omega, he⟩
    · right
      rw [← wordTable_eq_certifiedWords]
      exact positive_mem_wordTable ha hab hbc he h

theorem large_word_height_cap {a b c : ℤ} {g : ℝ} (hg : 37/500 ≤ g)
    (hw : (a,b,c) ∈ certifiedWords) (hindex : 7 ≤ wordIndex (a,b,c))
    (hupper : (wordUpper a b c : ℝ)*g ≤ 1897672/1000000)
    (hlower : (wordLower a b c : ℝ)*g ≤ 5009966/1000000) :
    g ≤ 385382/1000000 := by
  have hm : (a,b,c) ∈ certifiedWords.filter (fun w => wordIndex w ≥ 7) :=
    List.mem_filter.mpr ⟨hw, decide_eq_true hindex⟩
  rcases of_decide_eq_true (List.all_eq_true.mp large_word_cap_certificate _ hm) with hu|hl
  · have hu' : (5 : ℝ) ≤ (wordUpper a b c : ℝ) := by exact_mod_cast hu
    have := mul_le_mul_of_nonneg_right hu' (show 0 ≤ g by linarith)
    linarith
  · have hl' : (13 : ℝ) ≤ (wordLower a b c : ℝ) := by exact_mod_cast hl
    have := mul_le_mul_of_nonneg_right hl' (show 0 ≤ g by linarith)
    linarith

/-- The finite large-word cap applied to the height of the given generator. -/
theorem presentation_height_cap (deep : RankOneDeepInputs) {L : Line}
    (P : CyclicPresentation L) (hw : P.word ∈ certifiedWords) (hindex : 7 ≤ wordIndex P.word) :
    deep.height L.k P.generator ≤ 385382/1000000 := by
  let g := deep.height L.k P.generator
  have hg : 37/500 ≤ g := deep.floor L.k L.k_ne_zero P.generator P.generator_nontorsion
  have hg0 : 0 ≤ g := by linarith
  have p := presentation_scaled_bounds deep P 0 1 2 (by decide) (by decide) (by decide)
  have q := presentation_scaled_bounds deep P 1 0 2 (by decide) (by decide) (by decide)
  have r := presentation_scaled_bounds deep P 2 0 1 (by decide) (by decide) (by decide)
  rcases hw' : P.word with ⟨a,b,c⟩
  rw [hw'] at hw hindex
  apply large_word_height_cap hg hw hindex
  · simp only [wordUpper,Int.cast_max,max_mul_of_nonneg _ _ hg0,max_le_iff]
    exact ⟨by simpa [Word.entry,hw',g] using p.1,
      by simpa [Word.entry,hw',g] using q.1,
      by simpa [Word.entry,hw',g] using r.1⟩
  · simp only [wordLower,Int.cast_max,max_mul_of_nonneg _ _ hg0,max_le_iff]
    exact ⟨by simpa [Word.entry,hw',g] using p.2,
      by simpa [Word.entry,hw',g] using q.2,
      by simpa [Word.entry,hw',g] using r.2⟩

#print axioms gram_coefficients
#print axioms presentation_in_certificate
#print axioms presentation_height_cap

end EffectiveHeights.RankOne
