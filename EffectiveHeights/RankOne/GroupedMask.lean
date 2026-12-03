import EffectiveHeights.RankOne.LargeMask

/-! A column certificate records the case indices having each signed mark.
For a residue row, the column masks are joined at equal ordinates and the
trace test is applied to triples of ordinate values. -/

namespace EffectiveHeights.RankOne.Sieve

abbrev Mark := ℤ × ℕ
abbrev Bucket := Mark × ℕ × List ℕ

def union (bits : List ℕ) : ℕ := bits.foldr (· ||| ·) 0

@[simp] theorem union_bit (bits : List ℕ) (i : ℕ) :
    (union bits).testBit i = bits.any (fun m => m.testBit i) := by
  induction bits with
  | nil => simp [union]
  | cons a xs ih =>
    change (a ||| union xs).testBit i = (a.testBit i || xs.any (fun m => m.testBit i))
    rw [Nat.testBit_or,ih]

private def mergeIndices : ℕ → List (Mark × ℕ) → List (Mark × ℕ) → List (Mark × ℕ)
  | 0, xs, ys => xs++ys
  | _+1, [], ys => ys
  | _+1, xs, [] => xs
  | fuel+1, x::xs, y::ys =>
    if x.2 ≤ y.2 then x :: mergeIndices fuel xs (y::ys)
    else y :: mergeIndices fuel (x::xs) ys

private theorem mergeIndices_perm (n : ℕ) (xs ys : List (Mark × ℕ)) :
    (mergeIndices n xs ys).Perm (xs++ys) := by
  induction n generalizing xs ys with
  | zero => rfl
  | succ n ih =>
    cases xs with
    | nil => simp [mergeIndices]
    | cons x xs =>
      cases ys with
      | nil => simp [mergeIndices]
      | cons y ys =>
        by_cases h : x.2 ≤ y.2
        · simpa [mergeIndices,h] using (ih xs (y::ys)).cons x
        · simpa [mergeIndices,h] using
            ((ih (x::xs) ys).cons y).trans
              (List.perm_middle (a := y) (l₁ := x::xs) (l₂ := ys)).symm

private def mergePairs : List (List (Mark × ℕ)) → List (List (Mark × ℕ))
  | a::b::tail => mergeIndices (a.length+b.length) a b :: mergePairs tail
  | q => q

private theorem mergePairs_perm : ∀ runs : List (List (Mark × ℕ)),
    (mergePairs runs).flatten.Perm runs.flatten
  | [] => by simp [mergePairs]
  | [a] => by simp [mergePairs]
  | a::b::tail => by
    simpa [mergePairs,List.append_assoc] using
      (mergeIndices_perm (a.length+b.length) a b).append (mergePairs_perm tail)

private def mergeRuns : ℕ → List (List (Mark × ℕ)) → List (Mark × ℕ)
  | 0, runs => runs.flatten
  | n+1, runs => mergeRuns n (mergePairs runs)

private theorem mergeRuns_perm (fuel : ℕ) (runs : List (List (Mark × ℕ))) :
    (mergeRuns fuel runs).Perm runs.flatten := by
  induction fuel generalizing runs with
  | zero => rfl
  | succ n ih => exact (ih (mergePairs runs)).trans (mergePairs_perm runs)

def bucketsSorted (buckets : List Bucket) : List (Mark × ℕ) :=
  mergeRuns 8 (buckets.map (fun (m, _, js) => js.map (m, ·)))

def checkedBuckets (xs : List Mark) (buckets : List Bucket) : Bool :=
  (bucketsSorted buckets == xs.zipIdx) &&
    buckets.all (fun (_, b, js) => b == union (js.map (2^·)))

def bucketBitsMatch (bs : List Bucket) : Bool :=
  bs.all (fun (_, b, js) => b == union (js.map (2^·)))

private theorem bucketBits_hit {bs : List Bucket}
    (hb : bucketBitsMatch bs = true) (m : Mark) (i : ℕ) :
    (∃ q ∈ bs, q.1 = m ∧ q.2.1.testBit i = true) ↔
      (m,i) ∈ bs.flatMap (fun (v,_,js) => js.map (v, ·)) := by
  simp only [List.mem_flatMap, List.mem_map]
  constructor
  · rintro ⟨⟨a,b,js⟩, hmem, hma, hi⟩
    have hmask : b = union (js.map (2^·)) :=
      beq_iff_eq.mp (List.all_eq_true.mp hb _ hmem)
    simp only [hmask, union_bit, List.any_map, List.any_eq_true,
      Function.comp_apply, Nat.testBit_two_pow, decide_eq_true_eq] at hi
    obtain ⟨j,hj,hji⟩ := hi
    change a = m at hma
    exact ⟨(a,b,js),hmem,j,hj,by rw [hma,hji]⟩
  · rintro ⟨⟨a,b,js⟩, hmem, j, hj, he⟩
    have hmark : a = m := congrArg Prod.fst he
    have hj' : j = i := congrArg Prod.snd he
    refine ⟨(a,b,js),hmem,hmark,?_⟩
    have hmask : b = union (js.map (2^·)) :=
      beq_iff_eq.mp (List.all_eq_true.mp hb _ hmem)
    rw [hmask, union_bit]
    exact List.any_eq_true.mpr ⟨2^j,List.mem_map.mpr ⟨j,hj,rfl⟩,by simp [hj']⟩

theorem checkedBuckets_hit {xs : List Mark} {bs : List Bucket}
    (h : checkedBuckets xs bs = true) (m : Mark) (i : ℕ) :
    (∃ q ∈ bs, q.1 = m ∧ q.2.1.testBit i = true) ↔ xs[i]? = some m := by
  simp only [checkedBuckets,Bool.and_eq_true] at h
  obtain ⟨hs,hb⟩ := h
  rw [bucketBits_hit hb]
  have hperm := (mergeRuns_perm 8 (bs.map (fun (v,_,js) => js.map (v, ·)))).mem_iff (a := (m,i))
  rw [List.flatMap_def,← hperm]
  change (m,i) ∈ bucketsSorted bs ↔ _
  rw [beq_iff_eq.mp hs, List.mk_mem_zipIdx_iff_getElem?]

def sortedWindow (bs : List Bucket) (start width : ℕ) : List (Mark × ℕ) :=
  mergeRuns 8 (bs.map (fun (m, _, js) =>
    (js.filter (fun i => start ≤ i ∧ i < start+width)).map (m, ·)))

def bucketWindowMatches (xs : List Mark) (bs : List Bucket) (start width : ℕ) : Bool :=
  sortedWindow bs start width == ((xs.drop start).take width).zipIdx start

def bucketIndicesBounded (bs : List Bucket) (length : ℕ) : Bool :=
  bs.all (fun q => q.2.2.all (fun i => i < length))

abbrev ResidueBucket := ℤ × ℕ

private def insertResidue (q : ResidueBucket) : List ResidueBucket → List ResidueBucket
  | [] => [q]
  | a::as =>
    if q.1 == a.1 then (a.1,q.2 ||| a.2)::as else a::insertResidue q as

def mergeOrdinates (order p : ℕ) (ys : Array ℤ) (bs : List Bucket) : List ResidueBucket :=
  bs.foldr (fun (m,b,_) acc => insertResidue (shiftedY order p ys m,b) acc) []

def traceTest (p : ℕ) (k a b c : ℤ) : Bool :=
  a == -1 || b == -1 || c == -1 || (a*b+a*c+b*c+k) % p == 0

def combineWith (test : ℤ → ℤ → ℤ → Bool) (A B C : List ResidueBucket) : ℕ :=
  union (A.flatMap fun a => B.filterMap fun b =>
    let hit := a.2 &&& b.2
    if hit == 0 then none
    else some (hit &&& union ((C.filter fun c => test a.1 b.1 c.1).map Prod.snd)))

def combineMasks (p : ℕ) (k : ℤ) (A B C : List ResidueBucket) : ℕ :=
  combineWith (traceTest p k) A B C

def groupedMask (order p : ℕ) (coords : Ordinates) (x y z : List Bucket) : ℕ :=
  match coords with
  | none => 2^(cases order).length-1
  | some (k,ys) =>
      combineMasks p k (mergeOrdinates order p ys x) (mergeOrdinates order p ys y)
        (mergeOrdinates order p ys z)

private def residueBit (v : ℤ) (i : ℕ) (q : ResidueBucket) : Bool :=
  (q.1 == v) && q.2.testBit i

private theorem residueBit_insert (v : ℤ) (i : ℕ) (q : ResidueBucket)
    (xs : List ResidueBucket) :
    (insertResidue q xs).any (residueBit v i) =
      (residueBit v i q || xs.any (residueBit v i)) := by
  induction xs with
  | nil => simp [insertResidue]
  | cons a xs ih =>
    by_cases h : q.1 = a.1
    · simp [insertResidue,residueBit,h,Nat.testBit_or,Bool.and_or_distrib_left,Bool.or_assoc]
    · simp [insertResidue,h,ih]
      ac_rfl

private theorem residueBit_merge (order p : ℕ) (ys : Array ℤ) (bs : List Bucket) (v : ℤ) (i : ℕ) :
    (mergeOrdinates order p ys bs).any (residueBit v i) =
      bs.any (fun q => (shiftedY order p ys q.1 == v) && q.2.1.testBit i) := by
  induction bs with
  | nil => rfl
  | cons q qs ih =>
    rcases q with ⟨m,b,js⟩
    change (insertResidue (shiftedY order p ys m,b)
      (mergeOrdinates order p ys qs)).any (residueBit v i) = _
    rw [residueBit_insert,ih]
    rfl

/-- Each case has a bit in precisely the bucket for its signed mark. -/
def BucketsCover (xs : List Mark) (bs : List Bucket) : Prop :=
  ∀ m i, (∃ q ∈ bs, q.1 = m ∧ q.2.1.testBit i = true) ↔ xs[i]? = some m

theorem bucketsCover_of_checked {xs : List Mark} {bs : List Bucket}
    (h : checkedBuckets xs bs = true) : BucketsCover xs bs :=
  checkedBuckets_hit h

theorem bucketsCover_of_windows {xs : List Mark} {bs : List Bucket} {windows width : ℕ}
    (hw : 0 < width) (hlen : xs.length ≤ windows*width)
    (hbound : bucketIndicesBounded bs (windows*width) = true)
    (hbits : bucketBitsMatch bs = true)
    (hwin : ∀ j : Fin windows, bucketWindowMatches xs bs (j.val*width) width = true) :
    BucketsCover xs bs := by
  intro m i
  rw [bucketBits_hit hbits]
  by_cases hi : i < windows*width
  · have hj : i/width < windows := (Nat.div_lt_iff_lt_mul hw).mpr hi
    let j : Fin windows := ⟨i/width,hj⟩
    let start := j.val*width
    have hh : i%width + start = i := by
      simpa [start,j,Nat.mul_comm] using Nat.mod_add_div i width
    have hm := Nat.mod_lt i hw
    have hlo : start ≤ i := by omega
    have hhi : i < start+width := by omega
    have he : (m,i) ∈ bs.flatMap (fun (v,_,js) => js.map (v, ·)) ↔
        (m,i) ∈ sortedWindow bs start width := by
      unfold sortedWindow
      rw [(mergeRuns_perm 8 _).mem_iff, ← List.flatMap_def]
      simp only [List.mem_flatMap,List.mem_map,List.mem_filter]
      constructor
      · rintro ⟨⟨a,b,js⟩,hb,t,ht,hkey⟩
        have hti : t = i := congrArg Prod.snd hkey
        exact ⟨(a,b,js),hb,t,⟨ht,by simp [hti,hlo,hhi]⟩,hkey⟩
      · rintro ⟨q,hq,t,⟨ht,_⟩,hkey⟩
        exact ⟨q,hq,t,ht,hkey⟩
    have hsort : sortedWindow bs start width = ((xs.drop start).take width).zipIdx start :=
      beq_iff_eq.mp (hwin j)
    rw [he,hsort,List.mk_mem_zipIdx_iff_le_and_getElem?_sub]
    have hsub : i-start < width := by omega
    simp [hlo,List.getElem?_drop,hsub,show start+(i-start)=i by omega]
  · have hnone : xs[i]? = none := List.getElem?_eq_none (by omega)
    rw [hnone]
    simp only [reduceCtorEq,iff_false]
    rintro h
    obtain ⟨⟨a,b,js⟩,hb,h⟩ := List.mem_flatMap.mp h
    obtain ⟨t,ht,he⟩ := List.mem_map.mp h
    have hti : t = i := congrArg Prod.snd he
    have hlt : t < windows*width := of_decide_eq_true
      (List.all_eq_true.mp (List.all_eq_true.mp hbound _ hb) t ht)
    omega

private theorem residue_hit {xs : List Mark} {bs : List Bucket}
    (h : BucketsCover xs bs) {ys : Array ℤ} {order p i : ℕ} (v : ℤ) :
    (∃ b ∈ mergeOrdinates order p ys bs, b.1 = v ∧ b.2.testBit i = true) ↔
      ∃ m, xs[i]? = some m ∧ shiftedY order p ys m = v := by
  have H := Bool.eq_iff_iff.mp (residueBit_merge order p ys bs v i)
  simp only [List.any_eq_true,residueBit,Bool.and_eq_true,beq_iff_eq] at H
  rw [H]
  constructor
  · rintro ⟨b,hb,hv,hi⟩
    exact ⟨b.1,(h b.1 i).mp ⟨b,hb,rfl,hi⟩,hv⟩
  · rintro ⟨m,hm,hv⟩
    obtain ⟨b,hb,rfl,hi⟩ := (h m i).mpr hm
    exact ⟨b,hb,hv,hi⟩

private theorem combine_bit (p : ℕ) (k : ℤ) (A B C : List ResidueBucket) (i : ℕ) :
    (combineMasks p k A B C).testBit i = true ↔
      ∃ a ∈ A, ∃ b ∈ B, ∃ c ∈ C,
        a.2.testBit i = true ∧ b.2.testBit i = true ∧ c.2.testBit i = true ∧
        traceTest p k a.1 b.1 c.1 = true := by
  unfold combineMasks combineWith
  simp only [union_bit,List.any_eq_true,List.mem_flatMap,List.mem_filterMap]
  constructor
  · rintro ⟨u,⟨a,ha,b,hb,hu⟩,hi⟩
    split at hu
    · contradiction
    · simp only [Option.some.injEq] at hu
      subst u
      rw [Nat.testBit_and,Nat.testBit_and,Bool.and_eq_true,Bool.and_eq_true] at hi
      obtain ⟨⟨ha',hb'⟩,hc'⟩ := hi
      simp only [union_bit,List.any_eq_true,List.mem_map,List.mem_filter] at hc'
      obtain ⟨_,⟨c,⟨hc,ht⟩,rfl⟩,hc'⟩ := hc'
      exact ⟨a,ha,b,hb,c,hc,ha',hb',hc',ht⟩
  · rintro ⟨a,ha,b,hb,c,hc,ha',hb',hc',ht⟩
    let hit := a.2 &&& b.2
    have hi : hit.testBit i = true := by simp [hit,Nat.testBit_and,ha',hb']
    have hn : hit ≠ 0 := by intro hz; simp [hz] at hi
    let v := union ((C.filter fun c => traceTest p k a.1 b.1 c.1).map Prod.snd)
    refine ⟨hit &&& v, ⟨a,ha,b,hb,by simp [hit,v,hn]⟩, ?_⟩
    rw [Nat.testBit_and,hi,Bool.true_and]
    rw [union_bit,List.any_eq_true]
    exact ⟨c.2,List.mem_map.mpr ⟨c,List.mem_filter.mpr ⟨hc,ht⟩,rfl⟩,hc'⟩

private theorem testBit_mask_all {α : Type*} (f : α → Bool) (xs : List α) (i : ℕ) :
    (xs.reverse.foldl (fun b x => 2*b + if f x then 1 else 0) 0).testBit i =
      ((xs[i]?).map f).getD false := by
  rw [List.foldl_reverse]
  induction xs generalizing i with
  | nil => simp
  | cons x xs ih =>
    rw [List.foldr_cons]
    have hbit : (if f x then 1 else 0) < 2 ^ 1 := by cases f x <;> decide
    change ((2^1)*_ + (if f x then 1 else 0)).testBit i = _
    rw [Nat.testBit_two_pow_mul_add _ hbit]
    cases i with
    | zero => cases hfx : f x <;> simp [hfx]
    | succ i => simpa using ih i

theorem groupedMask_eq (order p : ℕ) (coords : Ordinates) (x y z : List Bucket)
    (hx : BucketsCover ((cases order).map Prod.fst) x)
    (hy : BucketsCover ((cases order).map (fun key => key.2.1)) y)
    (hz : BucketsCover ((cases order).map (fun key => key.2.2)) z) :
    groupedMask order p coords x y z = mask order p coords := by
  apply Nat.eq_of_testBit_eq
  intro i
  rw [mask,testBit_mask_all]
  cases hc : coords with
  | none =>
    simp only [groupedMask,Nat.testBit_two_pow_sub_one]
    by_cases hi : i < (cases order).length
    · simp [allows,hi]
    · simp [hi]
  | some kv =>
    rcases kv with ⟨k,ys⟩
    simp only [groupedMask]
    have hA := residue_hit hx (i := i) (order := order) (p := p) (ys := ys)
    have hB := residue_hit hy (i := i) (order := order) (p := p) (ys := ys)
    have hC := residue_hit hz (i := i) (order := order) (p := p) (ys := ys)
    rcases hk : (cases order)[i]? with _ | key
    · apply Bool.eq_false_iff.mpr
      intro he
      obtain ⟨a,ha,b,hb,c,hc,ha',hb',hc',ht⟩ := (combine_bit _ _ _ _ _ _).mp he
      obtain ⟨m,hm,_⟩ := (hA a.1).mp ⟨a,ha,rfl,ha'⟩
      simp [List.getElem?_map,hk] at hm
    · simp only [Option.map_some,Option.getD_some]
      apply Bool.eq_iff_iff.mpr
      rw [combine_bit]
      constructor
      · rintro ⟨a,ha,b,hb,c,hc,ha',hb',hc',ht⟩
        obtain ⟨m,hm,hma⟩ := (hA a.1).mp ⟨a,ha,rfl,ha'⟩
        obtain ⟨n,hn,hnb⟩ := (hB b.1).mp ⟨b,hb,rfl,hb'⟩
        obtain ⟨q,hq,hqc⟩ := (hC c.1).mp ⟨c,hc,rfl,hc'⟩
        simp [List.getElem?_map,hk] at hm hn hq
        simpa [allows,traceTest,hm,hn,hq,hma,hnb,hqc] using ht
      · intro ht
        obtain ⟨a,ha,ha',ha''⟩ :=
          (hA (shiftedY order p ys key.1)).mpr ⟨key.1,by simp [List.getElem?_map,hk],rfl⟩
        obtain ⟨b,hb,hb',hb''⟩ :=
          (hB (shiftedY order p ys key.2.1)).mpr ⟨key.2.1,by simp [List.getElem?_map,hk],rfl⟩
        obtain ⟨c,hc',hc'',hc'''⟩ :=
          (hC (shiftedY order p ys key.2.2)).mpr ⟨key.2.2,by simp [List.getElem?_map,hk],rfl⟩
        exact ⟨a,ha,b,hb,c,hc',ha'',hb'',hc''',by simpa [ha',hb',hc'',traceTest,allows] using ht⟩

#print axioms groupedMask_eq

end EffectiveHeights.RankOne.Sieve
