import EffectiveHeights.RankOne.TraceLookup

/-! The third column of a trace row is indexed once by its ordinate residue. -/

namespace EffectiveHeights.RankOne.Sieve

private def filteredMask (C : List ResidueBucket) (test : ℤ → Bool) : ℕ :=
  union ((C.filter fun c => test c.1).map Prod.snd)

private theorem filteredMask_or (C : List ResidueBucket) (f g : ℤ → Bool) :
    filteredMask C (fun c => f c || g c) = filteredMask C f ||| filteredMask C g := by
  apply Nat.eq_of_testBit_eq
  intro i
  simp only [filteredMask,union_bit,Nat.testBit_or]
  apply Bool.eq_iff_iff.mpr
  simp only [List.any_eq_true,List.mem_map,List.mem_filter, Bool.or_eq_true]
  aesop

private def residueIndex (p : ℕ) (C : List ResidueBucket) : Array ℕ :=
  ((List.range p).map (fun (i : ℕ) => filteredMask C (fun c => c % (p : ℤ) == (i : ℤ)))).toArray

private theorem residueIndex_get {p : ℕ} (C : List ResidueBucket) {r : ℤ}
    (hn : 0 ≤ r) (hp : r < p) :
    ((residueIndex p C)[r.toNat]?).getD 0 = filteredMask C (fun c => c % (p : ℤ) == r) := by
  have hr : r.toNat < p := by omega
  rw [residueIndex,List.getElem?_toArray,List.getElem?_map,List.getElem?_range hr]
  simp [Int.toNat_of_nonneg hn]

private def restriction (p : ℕ) (k a b : ℤ) (all poles : ℕ) (idx : Array ℕ) : ℕ :=
  if a == -1 || b == -1 then all
  else
    let s := (a+b) % (p : ℤ)
    let t := a*b+k
    if s = 0 then if t % (p : ℤ) == 0 then all else poles
    else poles ||| (idx[((-t * s^(p-2)) % (p : ℤ)).toNat]?).getD 0

private theorem restriction_eq {p : ℕ} (hp : 0 < p) (k a b : ℤ) (C : List ResidueBucket) :
    restriction p k a b (union (C.map Prod.snd)) (filteredMask C (· == -1)) (residueIndex p C) =
      filteredMask C (traceLookup p k a b) := by
  unfold restriction traceLookup
  split
  · simp [filteredMask]
  · by_cases hs : (a+b) % (p : ℤ) = 0
    · simp only [hs,ite_true]
      by_cases ht : (a*b+k) % (p : ℤ) = 0
      · simp [ht,filteredMask]
      · simp [beq_eq_false_iff_ne.mpr ht,filteredMask]
    · simp only [hs,ite_false,filteredMask_or]
      rw [residueIndex_get C (Int.emod_nonneg _ (by omega)) (Int.emod_lt_of_pos _ (by omega))]

def groupedMaskIndexed (order p : ℕ) (coords : Ordinates) (x y z : List Bucket) : ℕ :=
  match coords with
  | none => 2^(cases order).length-1
  | some (k,ys) =>
      let C := mergeOrdinates order p ys z
      let all := union (C.map Prod.snd)
      let poles := filteredMask C (· == -1)
      let idx := residueIndex p C
      union ((mergeOrdinates order p ys x).flatMap fun a =>
        (mergeOrdinates order p ys y).filterMap fun b =>
          let hit := a.2 &&& b.2
          if hit == 0 then none
          else some (hit &&& restriction p k a.1 b.1 all poles idx))

theorem groupedMaskIndexed_eq (order p : ℕ) (coords : Ordinates) (x y z : List Bucket)
    (hp : 0 < p) : groupedMaskIndexed order p coords x y z = groupedMaskFast order p coords x y z := by
  cases coords with
  | none => rfl
  | some c =>
    rcases c with ⟨k,ys⟩
    simp only [groupedMaskIndexed,groupedMaskFast,combineWith,restriction_eq hp]
    rfl

end EffectiveHeights.RankOne.Sieve
