import Board
import Mathlib.NumberTheory.PythagoreanTriples
import Mathlib.Data.Int.NatAbs
import Mathlib.Data.Nat.Sqrt

namespace Squares22

def IsOffset (e g : ℤ) : Prop :=
  ∃ a b : ℤ, 0 < a ∧ 0 < b ∧ a^2 = e^2-g ∧ b^2 = e^2+g

private theorem square_mod_two (a : ℤ) : a^2 % 2 = a % 2 := by
  rw [pow_two, Int.mul_emod]
  have h : a % 2 = 0 ∨ a % 2 = 1 := by omega
  rcases h with h | h <;> simp [h]

/-- Convert an opposite pair into an integral Pythagorean triple and
apply Mathlib's Euclidean classification. The full catalogue may also
enumerate nonprimitive parameters. -/
theorem offset_parameters {e g : ℤ} (he : 0 < e) (hg : 0 < g) (ho : IsOffset e g) :
    ∃ k u v : ℕ, 0 < k ∧ 0 < v ∧ v < u ∧
      e.natAbs = k * (u^2 + v^2) ∧ g.natAbs = 4*k^2*u*v*(u^2-v^2) := by
  obtain ⟨a,b,ha,hb,hea,heb⟩ := ho
  have hsum : a^2+b^2 = 2*e^2 := by linarith
  have hpar : a % 2 = b % 2 := by
    have h := congrArg (· % 2) hsum
    rw [Int.add_emod, square_mod_two, square_mod_two] at h
    have hre : 2 * e^2 % 2 = 0 := by omega
    omega
  have hlt : a < b := by
    by_contra! h
    have hh := mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ a+b by omega)
    nlinarith only [hh, hea, heb, hg]
  let X := (b+a)/2
  let Y := (b-a)/2
  have hx : 2*X = b+a := by dsimp [X]; omega
  have hy : 2*Y = b-a := by dsimp [Y]; omega
  have hxpos : 0 < X := by omega
  have hypos : 0 < Y := by omega
  have hP : PythagoreanTriple X Y e := by
    unfold PythagoreanTriple
    have hX := congrArg (· ^ (2 : ℕ)) hx
    have hY := congrArg (· ^ (2 : ℕ)) hy
    nlinarith only [hX,hY,hsum]
  have hgxy : g = 2*X*Y := by
    have hh : (2*X)*(2*Y) = (b+a)*(b-a) := by rw [hx,hy]
    nlinarith only [hh,hea,heb]
  obtain ⟨k,s,t,hXY,hE⟩ := PythagoreanTriple.classification.mp hP
  let K := k.natAbs
  let A := s.natAbs
  let B := t.natAbs
  have hK : 0 < K := by
    apply Int.natAbs_pos.mpr
    intro e0
    rcases hE with hE | hE <;> simp [e0] at hE <;> omega
  have hEabs : e.natAbs = K*(A^2+B^2) := by
    rcases hE with hE | hE
    · rw [hE, Int.natAbs_mul, Int.natAbs_add_of_nonneg (sq_nonneg _) (sq_nonneg _)]
      simp [K,A,B]
    · rw [hE, Int.natAbs_mul, Int.natAbs_neg, Int.natAbs_add_of_nonneg (sq_nonneg _) (sq_nonneg _)]
      simp [K,A,B]
  have hGabs : g.natAbs = 4*K^2*A*B*(s^2-t^2).natAbs := by
    have hG : g = 4*k^2*s*t*(s^2-t^2) := by
      rcases hXY with ⟨hx',hy'⟩ | ⟨hx',hy'⟩ <;> rw [hgxy,hx',hy'] <;> ring
    rw [hG]; simp [K,A,B,Int.natAbs_mul]
  have hgabs : 0 < g.natAbs := Int.natAbs_pos.mpr hg.ne'
  have hab (hle : B ≤ A) : (s^2-t^2).natAbs = A^2-B^2 := by
    rw [← Int.natAbs_pow_two s, ← Int.natAbs_pow_two t, ← Int.natCast_pow, ← Int.natCast_pow]
    exact Int.natAbs_natCast_sub_natCast_of_ge (Nat.pow_le_pow_left hle 2)
  have hba (hle : A ≤ B) : (s^2-t^2).natAbs = B^2-A^2 := by
    rw [← Int.natAbs_pow_two s, ← Int.natAbs_pow_two t, ← Int.natCast_pow, ← Int.natCast_pow]
    exact Int.natAbs_natCast_sub_natCast_of_le (Nat.pow_le_pow_left hle 2)
  rcases le_total B A with h | h
  · rw [hab h] at hGabs
    have hpos : 0 < 4*K^2*A*B*(A^2-B^2) := hGabs ▸ hgabs
    refine ⟨K,A,B,hK,?_,?_,hEabs,hGabs⟩
    · by_contra! h0
      have eql : B = 0 := by omega
      simp [eql] at hpos
    · by_contra! h0
      have eql : A = B := by omega
      simp [eql] at hpos
  · rw [hba h] at hGabs
    have hpos : 0 < 4*K^2*A*B*(B^2-A^2) := hGabs ▸ hgabs
    refine ⟨K,B,A,hK,?_,?_,by simpa [add_comm] using hEabs,?_⟩
    · by_contra! h0
      have eql : A = 0 := by omega
      simp [eql] at hpos
    · by_contra! h0
      have eql : A = B := by omega
      simp [eql] at hpos
    · simpa only [mul_assoc, mul_left_comm, mul_comm] using hGabs

private def offsetsUpTo (limit : ℕ) : List (ℕ × ℕ) :=
  (List.range (limit.sqrt+1)).flatMap fun u =>
    (List.range' 1 (u-1)).flatMap fun v =>
      let hyp := u^2+v^2
      (List.range' 1 (limit/hyp)).map fun k => (k*hyp, 4*k^2*u*v*(u^2-v^2))

private theorem offset_pair_mem {e g : ℤ} {limit : ℕ} (he : 0 < e) (hg : 0 < g)
    (he' : e.natAbs ≤ limit) (hf : IsOffset e g) : (e.natAbs,g.natAbs) ∈ offsetsUpTo limit := by
  obtain ⟨k,u,v,hk,hv,hvu,hE,hG⟩ := offset_parameters he hg hf
  let hyp := u^2+v^2
  have hpos : 0 < hyp := by unfold hyp; positivity
  have hlim : k*hyp ≤ limit := hE ▸ he'
  have hulek : u^2 ≤ limit := by
    calc
      u^2 ≤ hyp := Nat.le_add_right ..
      _ ≤ k*hyp := by simpa using Nat.mul_le_mul_right hyp (show 1 ≤ k by omega)
      _ ≤ limit := hlim
  have hu := Nat.le_sqrt'.mpr hulek
  have hkdiv : k ≤ limit/(u^2+v^2) := (Nat.le_div_iff_mul_le hpos).mpr hlim
  unfold offsetsUpTo
  refine List.mem_flatMap.mpr ⟨u,List.mem_range.mpr (by omega),
    List.mem_flatMap.mpr ⟨v,?_,List.mem_map.mpr ⟨k,?_,?_⟩⟩⟩
  · exact List.mem_range'_1.mpr ⟨by omega,by omega⟩
  · exact List.mem_range'_1.mpr ⟨by omega,by omega⟩
  · exact Prod.ext hE.symm hG.symm

private def insertOffset (a : Array (List ℕ)) (pair : ℕ × ℕ) : Array (List ℕ) :=
  a.modify pair.1 (pair.2 :: ·)

def offsetCatalogue (limit : ℕ) : Array (List ℕ) :=
  (offsetsUpTo limit).foldl insertOffset (Array.replicate (limit+1) [])

private theorem catalogue_aux (xs : List (ℕ × ℕ)) (a : Array (List ℕ)) {e g : ℕ}
    (he : e < a.size) (h : (e,g) ∈ xs ∨ g ∈ a[e]!) :
    g ∈ (xs.foldl insertOffset a)[e]! := by
  induction xs generalizing a with
  | nil => simpa using h
  | cons x xs ih =>
    obtain ⟨u,v⟩ := x
    simp only [List.foldl_cons]
    have he' : e < (insertOffset a (u,v)).size := by simpa [insertOffset] using he
    have hpush : (insertOffset a (u,v))[e]! = if e = u then v :: a[e]! else a[e]! := by
      simp [insertOffset, getElem!_pos, he, Array.getElem_modify, eq_comm]
    apply ih _ he'
    rcases h with h | h
    · rcases List.mem_cons.mp h with h | h
      · cases h; right; simp [hpush]
      · exact Or.inl h
    · right
      rw [hpush]
      split
      · exact List.mem_cons_of_mem _ h
      · exact h

theorem catalogue_mem {e g : ℤ} {limit : ℕ} (he : 0 < e) (hg : 0 < g)
    (he' : e.natAbs ≤ limit) (hf : IsOffset e g) : g.natAbs ∈ (offsetCatalogue limit)[e.natAbs]! := by
  apply catalogue_aux
  · simp; omega
  · exact Or.inl (offset_pair_mem he hg he' hf)

private def noStepPair (values : List ℕ) : Bool :=
  if values.length < 4 then true else
    values.all fun d => values.all fun s =>
      !(s > 0 && s < d && d != 2*s && values.contains (d+s) && values.contains (d-s))

def centerCheck (limit : ℕ) : Bool := (offsetCatalogue limit).all noStepPair

private theorem noStepPair_sound {values : List ℕ} {d s : ℕ} (h : noStepPair values = true)
    (hl : 4 ≤ values.length) (h₁ : d ∈ values) (h₂ : s ∈ values) (h₃ : d+s ∈ values)
    (h₄ : d-s ∈ values) (hs : 0 < s) (hd : s < d) (hne : d ≠ 2*s) : False := by
  unfold noStepPair at h
  simp only [if_neg (by omega : ¬values.length < 4)] at h
  have hh := List.all_eq_true.mp (List.all_eq_true.mp h _ h₁) _ h₂
  simp [hs,hd,hne,h₃,h₄] at hh

private theorem list_length_four {l : List ℕ} {a b c d : ℕ}
    (ha : a ∈ l) (hb : b ∈ l) (hc : c ∈ l) (hd : d ∈ l)
    (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d) (hbc : b ≠ c) (hbd : b ≠ d) (hcd : c ≠ d) :
    4 ≤ l.length := by
  have hn : ([a,b,c,d] : List ℕ).Nodup := by simp [hab,hac,had,hbc,hbd,hcd]
  simpa using hn.length_le_of_subset (by simpa using And.intro ha (And.intro hb (And.intro hc hd)) : [a,b,c,d] ⊆ l)

theorem center_floor_of_check {limit : ℕ} (h : centerCheck limit = true) (B : Board) :
    limit < B.e.natAbs := by
  by_contra! he
  have central (g : ℤ) (i j k l : Fin 3)
      (h₁ : cell B.m B.D B.S i j = B.e^2-g) (h₂ : cell B.m B.D B.S k l = B.e^2+g) :
      IsOffset B.e g := ⟨B.root i j,B.root k l,B.root_pos ..,B.root_pos ..,
        (B.square_eq i j).trans h₁,(B.square_eq k l).trans h₂⟩
  have hDS : B.D ≠ B.S := by
    intro h
    have eq : ((1 : Fin 3),(2 : Fin 3)) = (2,1) := B.distinct (by
      norm_num [cell,middle,offset,h])
    exact (by decide : ((1 : Fin 3),(2 : Fin 3)) ≠ (2,1)) eq
  have oh (D S : ℤ) (hs : 0 < S) (hd : S < D) (hne : D ≠ 2*S)
      (od : IsOffset B.e D) (os : IsOffset B.e S) (op : IsOffset B.e (D+S))
      (om : IsOffset B.e (D-S)) : False := by
    let V := (offsetCatalogue limit)[B.e.natAbs]!
    let d := D.natAbs
    let s := S.natAbs
    have hdpos : 0 < D := by omega
    have hsd := sub_nonneg.mpr hd.le
    have hd' : d ∈ V := catalogue_mem B.center_pos hdpos he od
    have hs' : s ∈ V := catalogue_mem B.center_pos hs he os
    have hp : d+s ∈ V := by
      simpa [d,s,Int.natAbs_add_of_nonneg hdpos.le hs.le] using
        catalogue_mem B.center_pos (by omega : 0 < D+S) he op
    have hm : d-s ∈ V := by
      simpa [d,s,Int.natAbs_sub_of_nonneg_of_le hs.le hd.le] using
        catalogue_mem B.center_pos (by omega : 0 < D-S) he om
    have hsizeA (l : List (ℕ×ℕ)) (a : Array (List ℕ)) :
        (l.foldl insertOffset a).size = a.size := by
      induction l generalizing a with
      | nil => rfl
      | cons x xs ih => simp [List.foldl_cons,ih,insertOffset]
    have hei : B.e.natAbs < (offsetCatalogue limit).size := by
      simp [offsetCatalogue, hsizeA]; omega
    have hc : noStepPair V = true := by
      change noStepPair (offsetCatalogue limit)[B.e.natAbs]! = true
      simpa only [getElem!_pos,hei] using
        (Array.all_eq_true.mp (show (offsetCatalogue limit).all noStepPair = true from h) B.e.natAbs hei)
    have hs0 : 0 < s := Int.natAbs_pos.mpr hs.ne'
    have hsd' : s < d := by
      exact_mod_cast (show (s : ℤ) < (d : ℤ) by simpa [s,d,Int.natAbs_of_nonneg hdpos.le,Int.natAbs_of_nonneg hs.le] using hd)
    have hn' : d ≠ 2*s := by
      intro h0; apply hne
      have h := congrArg (fun x : ℕ => (x : ℤ)) h0
      simpa [d,s,Int.natAbs_of_nonneg hdpos.le,Int.natAbs_of_nonneg hs.le] using h
    have hlen := list_length_four hd' hs' hp hm (by omega) (by omega) (by omega)
      (by omega) (by omega) (by omega)
    exact noStepPair_sound hc hlen hd' hs' hp hm hs0 hsd' hn'
  have d0 := central B.D 1 0 1 2 (by simp [cell,middle,offset,Board.m,sub_eq_add_neg])
    (by simp [cell,middle,offset,Board.m])
  have s0 := central B.S 0 1 2 1 (by simp [cell,middle,offset,Board.m,sub_eq_add_neg])
    (by simp [cell,middle,offset,Board.m])
  have plus0 := central (B.D+B.S) 0 0 2 2
    (by simp [cell,middle,offset,Board.m]; ring) (by simp [cell,middle,offset,Board.m]; ring)
  rcases lt_or_gt_of_ne hDS with hlt | hlt
  · apply oh B.S B.D B.stepD_pos hlt _ s0 d0 (by simpa [add_comm] using plus0)
      (central (B.S-B.D) 0 2 2 0 (by simp [cell,middle,offset,Board.m]; ring)
        (by simp [cell,middle,offset,Board.m]; ring))
    intro e
    have eq : ((0 : Fin 3),(2 : Fin 3)) = (1,0) := B.distinct (by
      simp [cell,middle,offset]; omega)
    exact (by decide : ((0 : Fin 3),(2 : Fin 3)) ≠ (1,0)) eq
  · apply oh B.D B.S B.stepS_pos hlt _ d0 s0 plus0
      (central (B.D-B.S) 2 0 0 2 (by simp [cell,middle,offset,Board.m]; ring)
        (by simp [cell,middle,offset,Board.m]; ring))
    intro e
    have eq : ((2 : Fin 3),(0 : Fin 3)) = (0,1) := B.distinct (by
      simp [cell,middle,offset]; omega)
    exact (by decide : ((2 : Fin 3),(0 : Fin 3)) ≠ (0,1)) eq

set_option maxHeartbeats 0 in
theorem center_check_64 : centerCheck 64 = true := by decide +kernel

theorem center_floor_64 (B : Board) : 64 < B.e.natAbs := center_floor_of_check center_check_64 B

#print axioms offset_parameters
#print axioms catalogue_mem
#print axioms center_floor_of_check
#print axioms center_floor_64

end Squares22
