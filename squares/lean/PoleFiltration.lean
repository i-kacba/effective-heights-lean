module

public import ChordPoleOrder
public import CongruentHeight

public section

namespace EffectiveHeights.Squares22

/-- Lemma 2.2(1): each positive pole-order cut for the normalised abscissa
is an additive subgroup. The pole order is twice the depth in the proof.
Tau Ceti's `WeierstrassCurve.mem_formalPointFiltration_iff_valuation_xCoord`
and reduction-kernel API identify the local cuts before pullback. -/
def CongruentPoleFiltration : Prop :=
  ∀ (d : ℚ), d ≠ 0 → ∀ (p k : ℕ), p.Prime → k ≠ 0 →
    ∃ G : AddSubgroup (congruentCurve d).Point, ∀ P : (congruentCurve d).Point,
      P ∈ G ↔ P = 0 ∨ (k : ℤ) ≤ poleOrder p (P.xRep 0 / d)

private theorem prime_pow_dvd_normalized_denominator_iff {d : ℚ}
    {P : (congruentCurve d).Point} (hP : P ≠ 0) {p : ℕ} (hp : p.Prime) (k : ℕ) :
    (p : ℤ)^k ∣ (normalizedAbscissa P).2 ↔ (k : ℤ) ≤ poleOrder p (P.xRep 0 / d) := by
  rw [normalizedAbscissa, if_neg hP, poleOrder, rationalPoleOrder_eq_den_factorization hp]
  change (p : ℤ)^k ∣ ((P.xRep 0 / d).den : ℤ) ↔ _
  rw [← Int.natCast_pow, Int.natCast_dvd_natCast, hp.pow_dvd_iff_le_factorization (Rat.den_ne_zero _)]
  exact_mod_cast Iff.rfl

/-- Lemma 3.5: each prime power of the common denominator persists in the
marked subgroup, by taking the closure inside its pole-order cut. -/
theorem Board.commonDenominator_dvd_marked (B : Board) (hB : Primitive B.m B.D B.S)
    (localDepth : CongruentPoleFiltration) (P : MarkedLattice B) (hP : P ≠ 0) :
    B.commonDenominator ∣ (normalizedAbscissa P.val).2 := by
  have hDq : (B.D : ℚ) ≠ 0 := by exact_mod_cast B.stepD_pos.ne'
  have hP0 : P.val ≠ 0 := fun h => hP (Subtype.ext h)
  let n := B.commonDenominator.natAbs
  let q := P.val.xRep 0 / (B.D : ℚ)
  have hn : n ≠ 0 := Int.natAbs_ne_zero.mpr (left_ne_zero_of_mul
    (B.commonDenominator_mul_contents hB ▸ B.stepD_pos.ne'))
  apply Int.natAbs_dvd_natAbs.mp
  rw [normalizedAbscissa, if_neg hP0]
  change n ∣ q.den
  rw [← Nat.factorization_le_iff_dvd hn q.den_ne_zero, Finsupp.le_def]
  intro p
  by_cases hp : p.Prime
  · let k := n.factorization p
    by_cases hk : k = 0
    · change k ≤ _
      omega
    obtain ⟨G,hG⟩ := localDepth (B.D : ℚ) hDq p k hp hk
    have hdiv : (p : ℤ)^k ∣ B.commonDenominator := by
      apply Int.dvd_natAbs.mp
      rw [← Int.natCast_pow,Int.natCast_dvd_natCast, hp.pow_dvd_iff_le_factorization hn]
    have hmarks := (B.dvd_commonDenominator_iff hB ((p : ℤ)^k)).mp hdiv
    have hsub : MarkedLattice B ≤ G := (AddSubgroup.closure_le G).mpr (by
      rintro _ ⟨i,rfl⟩
      refine (hG _).mpr (Or.inr ?_)
      exact (prime_pow_dvd_normalized_denominator_iff
        (show B.mark i ≠ 0 from WeierstrassCurve.Affine.Point.some_ne_zero _) hp k).mp (hmarks i))
    have hdepth := ((hG P.val).mp (hsub P.property)).resolve_left hP0
    change k ≤ _
    unfold poleOrder at hdepth
    rw [rationalPoleOrder_eq_den_factorization hp] at hdepth
    exact_mod_cast hdepth
  · rw [Nat.factorization_eq_zero_of_not_prime n hp]
    exact Nat.zero_le _

/-- Lemma 3.5(2): the denominator comparison for a double supplies the floor
once the local pole-order cut has been pulled back to the marked group. -/
theorem Board.lower_of_pole_filtration (B : Board) (hB : Primitive B.m B.D B.S)
    (localDepth : CongruentPoleFiltration) {h : (congruentCurve (B.D : ℚ)).Point → ℝ}
    (hh : IsDoublingHeight h) (P : MarkedLattice B) (hP : P ≠ 0) : B.firstAxisDepth ≤ h P.val :=
  B.height_floor_of_commonDenominator_dvd hB hh P hP (B.commonDenominator_dvd_marked hB localDepth P hP)

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.Board.commonDenominator_dvd_marked
#print axioms EffectiveHeights.Squares22.Board.lower_of_pole_filtration
