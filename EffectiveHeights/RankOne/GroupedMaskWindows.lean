import EffectiveHeights.RankOne.GroupedMask

namespace EffectiveHeights.RankOne.Sieve

private theorem drop_flatMap_uniform {α β : Type*} (f : α → List β) (w : ℕ)
    (hlen : ∀ a, (f a).length = w) (xs : List α) (n : ℕ) :
    (xs.flatMap f).drop (n*w) = (xs.drop n).flatMap f := by
  induction n generalizing xs with
  | zero => simp
  | succ n ih =>
    cases xs with
    | nil => simp
    | cons x xs =>
      simp only [List.flatMap_cons,List.drop_succ_cons]
      rw [show (n+1)*w = (f x).length+n*w by rw [hlen]; ring,
        ← List.drop_drop,List.drop_append_length,ih]

private theorem take_flatMap_uniform {α β : Type*} (f : α → List β) (w : ℕ)
    (hlen : ∀ a, (f a).length = w) (xs : List α) (n : ℕ) :
    (xs.flatMap f).take (n*w) = (xs.take n).flatMap f := by
  induction n generalizing xs with
  | zero => simp
  | succ n ih =>
    cases xs with
    | nil => simp
    | cons x xs =>
      simp only [List.flatMap_cons,List.take_succ_cons]
      rw [show (n+1)*w = (f x).length+n*w by rw [hlen]; ring,
        List.take_length_add_append,ih]

private theorem casesForWord_three_length (word : Word) : (casesForWord 3 word).length = 26 := by
  rcases word with ⟨a,b,c⟩
  rfl

/-- Drop and take whole words before expanding the 26 shifted cases per word. -/
def checkWordWindow (project : OffsetWord → Mark) (bs : List Bucket) (start width : ℕ) : Bool :=
  sortedWindow bs (start*26) (width*26) ==
    ((((shiftedWords.drop start).take width).flatMap (casesForWord 3)).map project).zipIdx (start*26)

theorem checkWordWindow_eq (project : OffsetWord → Mark) (bs : List Bucket) (start width : ℕ) :
    checkWordWindow project bs start width =
      bucketWindowMatches ((cases 3).map project) bs (start*26) (width*26) := by
  unfold checkWordWindow bucketWindowMatches cases
  rw [← List.map_drop,← List.map_take,drop_flatMap_uniform _ _ casesForWord_three_length,
    take_flatMap_uniform _ _ casesForWord_three_length]

end EffectiveHeights.RankOne.Sieve
