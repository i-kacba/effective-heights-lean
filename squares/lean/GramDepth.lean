module

public import GramCriterion
public import GramVertex
public import HeightConstants
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

public noncomputable section

namespace EffectiveHeights.Squares22

/-- The four estimates of (5.1) after division by the logarithm of the centre.
The first depth is that of this axis and the second is that of the other axis. -/
structure GramEnvelope (G : Matrix (Fin 3) (Fin 3) ℝ) (own opposite : ℝ) : Prop where
  diagonal : ∀ i, own ≤ G i i ∧ G i i ≤ gramCap
  trace : 2+own ≤ ∑ i, G i i
  crossing : ∀ i, (3/2-2*opposite)/6 ≤ G i i
  offDiagonal : ∀ i j, i ≠ j → |G i j| ≤ offDiagCap+opposite/2

private theorem envelope_vertex {G : Matrix (Fin 3) (Fin 3) ℝ}
    {u T k : ℝ} (hu : 0 < u) (hk : 0 ≤ k)
    (hv : u < T-u-gramCap ∧ T-u-gramCap < gramCap)
    (hd : ∀ i, u ≤ G i i ∧ G i i ≤ gramCap) (hT : T ≤ ∑ i, G i i)
    (ho : ∀ i j, i ≠ j → |G i j| ≤ k)
    (hp : k^2*T+2*k^3 < u*(T-u-gramCap)*gramCap) : gramPositive G := by
  have hr := reciprocal_sum_le_vertex hu hk hv (hd 0) (hd 1) (hd 2)
    (by simpa only [Fin.sum_univ_three] using hT)
  have hvc := (reciprocal_criterion_iff hu (hu.trans hv.1) (hu.trans (hv.1.trans hv.2)) hk).2
    (show k^2*(u+(T-u-gramCap)+gramCap)+2*k^3 < u*(T-u-gramCap)*gramCap by
      rwa [show u+(T-u-gramCap)+gramCap=T by ring])
  apply gram_positive_of_reciprocal G hk (fun i => hu.trans_le (hd i).1) ho
  rw [Fin.sum_univ_three]
  simpa only [reciprocalSum, div_eq_mul_inv, mul_add] using hr.trans_lt hvc

private theorem shallow_forces_positive {G : Matrix (Fin 3) (Fin 3) ℝ} {a b : ℝ}
    (ha : 0 ≤ a) (H : GramEnvelope G a b) (hb : b ≤ shallowDepth) :
    gramPositive G := by
  apply envelope_vertex (u := (19/100 : ℝ)) (T := 2) (k := 121/500)
  · norm_num
  · norm_num
  · norm_num [gramCap]
  · intro i
    refine ⟨le_trans ?_ (H.crossing i), (H.diagonal i).2⟩
    unfold shallowDepth at hb
    linarith
  · exact (by linarith : 2 ≤ 2+a).trans H.trace
  · intro i j hij
    apply (H.offDiagonal i j hij).trans
    unfold offDiagCap
    unfold shallowDepth at hb
    linarith
  · norm_num [gramCap]

def spectralMargin (x : ℝ) : ℝ :=
  x*gramCap*(2-gramCap) - (offDiagCap+x/2)^2*(2+2*x+2*offDiagCap)

theorem spectral_margin_positive {x : ℝ} (ha : shallowDepth ≤ x) (hb : x ≤ deepDepth) :
    0 < spectralMargin x := by
  let a := shallowDepth
  let b := deepDepth
  have hw : 0 < b-a := by norm_num [a,b,shallowDepth,deepDepth]
  have hfa : 0 < spectralMargin a := by norm_num [spectralMargin,a,shallowDepth,gramCap,offDiagCap]
  have hfb : 0 < spectralMargin b := by norm_num [spectralMargin,b,deepDepth,gramCap,offDiagCap]
  have hx : 0 ≤ x := ha.trans' (by norm_num [shallowDepth])
  have hcoef : 0 ≤ x/2 + (a+b)/2 + 22/25 := by
    norm_num [a,b,shallowDepth,deepDepth]; linarith
  have hchord : spectralMargin x =
      ((b-x)*spectralMargin a+(x-a)*spectralMargin b)/(b-a)
        +(x-a)*(b-x)*(x/2+(a+b)/2+22/25) := by
    dsimp [spectralMargin,a,b,shallowDepth,deepDepth,gramCap,offDiagCap]
    ring
  rw [hchord]
  apply add_pos_of_pos_of_nonneg
  · apply div_pos _ hw
    rcases lt_or_ge x b with h | h
    · exact add_pos_of_pos_of_nonneg (mul_pos (sub_pos.mpr h) hfa)
        (mul_nonneg (sub_nonneg.mpr ha) hfb.le)
    · have hxb : x = b := le_antisymm hb h
      rw [hxb, sub_self, zero_mul, zero_add]
      exact mul_pos hw hfb
  · exact mul_nonneg (mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)) hcoef

private theorem lesser_depth_forces_positive {G : Matrix (Fin 3) (Fin 3) ℝ} {a b : ℝ}
    (H : GramEnvelope G a b) (hab : b ≤ a) (h₀ : shallowDepth < b) (h₁ : b ≤ deepDepth) :
    gramPositive G := by
  have hb : 0 < b := (by norm_num [shallowDepth] : 0 < shallowDepth).trans h₀
  apply envelope_vertex (u := b) (T := 2+b) (k := offDiagCap+b/2)
  · exact hb
  · unfold offDiagCap; linarith
  · have h : b < 2-gramCap := h₁.trans_lt (by norm_num [deepDepth,gramCap])
    constructor <;> unfold gramCap at * <;> linarith
  · intro i
    exact ⟨hab.trans (H.diagonal i).1, (H.diagonal i).2⟩
  · exact (by linarith : 2+b ≤ 2+a).trans H.trace
  · exact H.offDiagonal
  · have hh := spectral_margin_positive h₀.le h₁
    unfold spectralMargin at hh
    nlinarith only [hh]

/-- Proposition 5.4. A singular Gram on both axes makes both common
depths exceed the threshold. No elliptic-curve facts occur in the proof. -/
theorem coupled_depth_of_gram_envelopes {G G' : Matrix (Fin 3) (Fin 3) ℝ} {a b : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (H : GramEnvelope G a b) (H' : GramEnvelope G' b a)
    (hs : ¬ gramPositive G) (hs' : ¬ gramPositive G') : deepDepth < a ∧ deepDepth < b := by
  have hb₀ : shallowDepth < b := lt_of_not_ge (fun h => hs (shallow_forces_positive ha H h))
  have ha₀ : shallowDepth < a := lt_of_not_ge (fun h => hs' (shallow_forces_positive hb H' h))
  rcases le_total a b with h | h
  · have ha₁ : deepDepth < a := lt_of_not_ge
      (fun hh => hs' (lesser_depth_forces_positive H' h ha₀ hh))
    exact ⟨ha₁,ha₁.trans_le h⟩
  · have hb₁ : deepDepth < b := lt_of_not_ge
      (fun hh => hs (lesser_depth_forces_positive H h hb₀ hh))
    exact ⟨hb₁.trans_le h,hb₁⟩

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.spectral_margin_positive
#print axioms EffectiveHeights.Squares22.coupled_depth_of_gram_envelopes
