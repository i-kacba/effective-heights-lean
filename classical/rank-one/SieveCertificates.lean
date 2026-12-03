import Mathlib.Data.Int.GCD
import Mathlib.Data.Fintype.Fin
import Mathlib.Tactic.FinCases

/-! Exact modular certificates for shifted index words from the same owner's earlier
cube attack. A pole, a parameter with nonunit denominator, or a singular model
never rejects a candidate. -/

namespace EffectiveHeights.RankOne.Sieve

open Lean Elab Term in
elab "sieve_data% " file:str : term <= expected => do
  let source := System.FilePath.mk (← getFileName)
  let contents ← IO.FS.readFile (source.parent.getD "." / file.getString)
  let term ← ofExcept (Parser.runParserCategory (← getEnv) (Name.mkSimple "term") contents)
  elabTerm term expected

abbrev Word := ℤ × ℤ × ℤ
abbrev OffsetWord := (ℤ × ℕ) × (ℤ × ℕ) × (ℤ × ℕ)
abbrev ResiduePoint := Option (ℤ × ℤ)
abbrev Ordinates := Option (ℤ × Array ℤ)
abbrev ResidueRow := ℤ × Ordinates × ℕ
abbrev Stage := ℕ × List ResidueRow

def wordRows : List (List Word) := sieve_data% "words.data"
def shiftedWords : List Word := wordRows.flatten.filter fun (a,b,c) =>
  7 ≤ max a.natAbs (max b.natAbs c.natAbs)

def casesForWord (order : ℕ) (word : Word) : List OffsetWord :=
  let (a,b,c) := word
  let residues := List.range order
  residues.flatMap fun i => residues.flatMap fun j =>
    residues.filterMap fun k => if i = 0 ∧ j = 0 ∧ k = 0 then none
      else some ((a,i),(b,j),(c,k))

def cases (order : ℕ) : List OffsetWord := shiftedWords.flatMap (casesForWord order)

def reduceAdd (p : ℕ) (point other : ResiduePoint) : ResiduePoint :=
  match point, other with
  | none, r => r
  | r, none => r
  | some (x,y), some (u,v) =>
    if x = u ∧ (y+v) % p = 0 then none else
    let num := if x = u then 3*x*x else v-y
    let den := if x = u then 2*y else u-x
    let slope := (num * (den % p) ^ (p-2)) % p
    let s := (slope^2-x-u) % p
    some (s,(slope*(x-s)-y) % p)

def ordinateTable (order p : ℕ) (q : ℤ) : Ordinates :=
  let t := (if order = 2 then q^3 else q*q-1) % p
  let k := (t*t*(t+1)^3) % p
  if k = 0 then none else
    let G : ResiduePoint := some (t*(t+1) % p,t*(t+1)^2 % p)
    let T : ResiduePoint := if order = 2 then some ((-q^2*(t+1)) % p,0) else
      some (0,(t*q^3) % p)
    let offsets := List.scanl (reduceAdd p) none (List.replicate (order-1) T)
    let multiples := (List.scanl (reduceAdd p) none (List.replicate 34 G)).drop 1
    let ys := multiples.flatMap fun nG => offsets.map fun jT =>
      match reduceAdd p nG jT with | none => -1 | some (_,y) => y
    some (k, ys.toArray)

def shiftedY (order p : ℕ) (ys : Array ℤ) (m : ℤ × ℕ) : ℤ :=
  let (n,j) := m
  let start := (n.natAbs-1)*order
  if n > 0 then ys[start+j]?.getD (-1) else
    let y := ys[start+((order-j)%order)]?.getD (-1)
    if y = -1 then -1 else (-y) % p

def allows (order p : ℕ) (coords : Ordinates) (tuple : OffsetWord) : Bool :=
  match coords with
  | none => true
  | some (k, ys) =>
      let a := shiftedY order p ys tuple.1
      let b := shiftedY order p ys tuple.2.1
      let c := shiftedY order p ys tuple.2.2
      a == -1 || b == -1 || c == -1 || (a*b+a*c+b*c+k) % p == 0

def mask (order p : ℕ) (coords : Ordinates) : ℕ :=
  (cases order).reverse.foldl
    (fun bits c => 2*bits + if allows order p coords c then 1 else 0) 0

def stageOrdinates (order : ℕ) (stage : Stage) : Bool :=
  stage.2.all fun (r, ys, _) => ys == ordinateTable order stage.1 r

def stageMasks (order : ℕ) (stage : Stage) : Bool :=
  stage.2.all fun (_, ys, bits) => bits == mask order stage.1 ys

def excluded (order : ℕ) (n : ℤ) (d : ℕ) : Bool :=
  d == 1 && (if order == 2 then n == -1 || n == 0 || n == 2 else
    n == -3 || n == -1 || n == 0 || n == 1 || n == 3)

def parameterRow (order height i : ℕ) : List (ℤ × ℕ) :=
  let n := (i : ℤ) - height
  (List.range' 1 height).filterMap fun (d : ℕ) =>
    if Int.gcd n d == 1 && !excluded order n d then some (n,d) else none

def parameters (order height : ℕ) : List (ℤ × ℕ) :=
  (List.range (2*height+1)).flatMap (parameterRow order height)

def applyStage (stage : Stage) (candidate : (ℤ × ℕ) × ℕ) :
    Option ((ℤ × ℕ) × ℕ) :=
  let (q,bits) := candidate
  let p := stage.1
  if q.2 % p = 0 then some candidate else
    let r := (q.1 * ((q.2 % p : ℕ) : ℤ) ^ (p-2)) % p
    match stage.2.find? (fun row => row.1 == r) with
    | none => some candidate
    | some row =>
      let remaining := bits &&& row.2.2
      if remaining = 0 then none else some (q,remaining)

def survivors (order : ℕ) (params : List (ℤ × ℕ)) (stages : List Stage) :
    List ((ℤ × ℕ) × ℕ) :=
  let allBits := 2^(cases order).length - 1
  stages.foldl (fun active stage => active.filterMap (applyStage stage))
    (params.map (fun q => (q,allBits)))

/-- At least 64 cases lie in the first ten shifted words for either torsion order. -/
def prefixCases (order : ℕ) : List OffsetWord :=
  ((shiftedWords.take 10).flatMap (casesForWord order)).take 64

def prefixMask (order p : ℕ) (coords : Ordinates) : ℕ :=
  (prefixCases order).reverse.foldl
    (fun bits c => 2*bits + if allows order p coords c then 1 else 0) 0

theorem prefix_length : (prefixCases 2).length = 64 ∧ (prefixCases 3).length = 64 := by
  decide +kernel

abbrev AuditRow := ℕ × ℕ × ℤ × Ordinates × ℕ
private def auditRows : List AuditRow := sieve_data% "shifted-audit.data"

theorem audit_schedule :
    auditRows.map (fun r => (r.1, r.2.1)) =
      [(2,17),(2,19),(2,23),(2,29),(2,31),(2,37),(2,41),(2,43),
       (3,17),(3,19),(3,23),(3,29),(3,31),(3,37),(3,41),(3,43),
       (3,47),(3,53),(3,59),(3,61),(3,67)] := by
  decide +kernel

def checkAudit (row : AuditRow) : Bool :=
  let (order,p,r,ys,bits) := row
  ys == ordinateTable order p r && bits == prefixMask order p ys

set_option maxRecDepth 8192 in
set_option maxHeartbeats 900000 in
theorem audited_table_chunks (i : Fin 21) :
    checkAudit (auditRows[i.val]?.getD (2,17,0,none,2^64-1)) = true := by
  fin_cases i <;> decide +kernel

#print axioms prefix_length
#print axioms audit_schedule
#print axioms audited_table_chunks

end EffectiveHeights.RankOne.Sieve

namespace EffectiveHeights.RankOne.Sieve

/- Only certificate masks are read by this elaborator. Their arithmetic correctness
is a separate obligation from coverage. -/
open Lean Elab Term in
elab "mask_data% " file:str : term => do
  let source := System.FilePath.mk (← getFileName)
  let contents ← IO.FS.readFile (source.parent.getD "." / file.getString)
  let mut stages : Array (ℕ × Array (Option ℕ)) := #[]
  for line in contents.splitOn "\n" do
    if line.isEmpty then continue
    let fields := line.splitOn " "
    let some p := fields.head?.bind String.toNat? | throwError "expected a prime at start of line"
    let masks := fields.drop 1
    unless masks.length = p do throwError "unexpected number of masks"
    let mut row := #[]
    for mask in masks do
      if mask == "-" then
        row := row.push none
      else
        let some value := mask.toNat? | throwError "expected a decimal mask or -"
        row := row.push (some value)
    stages := stages.push (p,row)
  return toExpr stages

abbrev PackedStage := ℕ × Array (Option ℕ)

def packedTwo : Array PackedStage := mask_data% "masks-2.txt"
def packedThree : Array PackedStage := mask_data% "masks-3.txt"

/-- A nonunit denominator and a missing residue row impose no condition. -/
def selectedMask (q : ℤ × ℕ) (stage : PackedStage) : Option ℕ :=
  let (p, row) := stage
  if q.2 % p = 0 then none else
    let r := ((q.1 * ((q.2 % p : ℕ) : ℤ) ^ (p-2)) % p).toNat
    row[r]?.join

def packedStep (q : ℤ × ℕ) (bits : ℕ) (stage : PackedStage) : ℕ :=
  if bits == 0 then 0 else
    match selectedMask q stage with
    | none => bits
    | some good => bits &&& good

def packedAfter (stages : Array PackedStage) (count : ℕ) (q : ℤ × ℕ) : ℕ :=
  stages.foldl (packedStep q) (2^count-1)

def parameterBatch (order height batch width : ℕ) : List (ℤ × ℕ) :=
  ((parameters order height).drop (batch*width)).take width

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
theorem packed_two_batches (i : Fin 6) :
    (parameterBatch 2 8 i.val 16).all (fun q => packedAfter packedTwo 2051 q == 0) = true := by
  fin_cases i <;> decide +kernel

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem packed_three_batches (i : Fin 57) :
    (parameterBatch 3 38 i.val 32).all (fun q => packedAfter packedThree 7618 q == 0) = true := by
  fin_cases i <;> decide +kernel

#print axioms packed_two_batches
#print axioms packed_three_batches

end EffectiveHeights.RankOne.Sieve


namespace EffectiveHeights.RankOne.Sieve

def coordsTwo : Array PackedStage := mask_data% "coords-2.txt"
def coordsThree : Array PackedStage := mask_data% "coords-3.txt"

/-- The first base-128 digit is k+1, the subsequent digits are the ordinates
plus one. A zero ordinate digit denotes the point at infinity. A zero code
for the whole table denotes a singular model. -/
def packOrdinates : Ordinates → ℕ
  | none => 0
  | some (k,ys) =>
    (k+1).toNat + 128 * (ys.toList.reverse.foldl (fun b y => 128*b+(y+1).toNat) 0)

def coordsMatch (order : ℕ) (stage : PackedStage) : Bool :=
  let (p, row) := stage
  row.size == p && (List.range p).all fun r =>
    match row[r]?.join with
    | none => true
    | some code => code == packOrdinates (ordinateTable order p r)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
theorem all_two_ordinate_rows (i : Fin 8) :
    coordsMatch 2 (coordsTwo[i.val]?.getD (0,#[])) = true := by
  fin_cases i <;> decide +kernel

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem all_three_ordinate_rows (i : Fin 13) :
    coordsMatch 3 (coordsThree[i.val]?.getD (0,#[])) = true := by
  fin_cases i <;> decide +kernel

#print axioms all_two_ordinate_rows
#print axioms all_three_ordinate_rows

end EffectiveHeights.RankOne.Sieve


namespace EffectiveHeights.RankOne.Sieve

/-- Finite indices used by the packed ordinate evaluator. The high bit records
negation of the ordinate of the positive multiple with the opposite offset. -/
def packIndex (order : ℕ) (mark : ℤ × ℕ) : ℕ :=
  let (n,j) := mark
  let slot := (n.natAbs-1)*order
  if n > 0 then slot+j else 128 + slot + (order-j)%order

def packedCases (order : ℕ) : List (ℕ × ℕ × ℕ) :=
  (cases order).map fun (a,b,c) => (packIndex order a, packIndex order b, packIndex order c)

def packedY (p coords j : ℕ) : ℕ :=
  let y := (coords >>> (7*(j%128+1))) &&& 127
  if j < 128 ∨ y ≤ 1 then y else p+2-y

def packedAllows (p coords : ℕ) (tuple : ℕ × ℕ × ℕ) : Bool :=
  if coords = 0 then true else
    let a := packedY p coords tuple.1
    let b := packedY p coords tuple.2.1
    let c := packedY p coords tuple.2.2
    a == 0 || b == 0 || c == 0 ||
      ((a-1)*(b-1)+(a-1)*(c-1)+(b-1)*(c-1)+(coords &&& 127)-1)%p == 0

def recomputeMask (order p coords : ℕ) : ℕ :=
  (packedCases order).reverse.foldl
    (fun bits c => 2*bits + if packedAllows p coords c then 1 else 0) 0

def maskRowMatches (order : ℕ) (masks coords : PackedStage) (r : ℕ) : Bool :=
  match masks.2[r]?.join, coords.2[r]?.join with
  | none, none => true
  | some m, some y => m == recomputeMask order masks.1 y
  | _, _ => false

private def firstTwoMasks : PackedStage := packedTwo[0]?.getD (0,#[])
private def firstTwoCoords : PackedStage := coordsTwo[0]?.getD (0,#[])

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1000000 in
theorem order_two_first_stage_masks (r : Fin 17) :
    maskRowMatches 2 firstTwoMasks firstTwoCoords r.val = true := by
  fin_cases r <;> decide +kernel

theorem order_two_first_stage_shape :
    firstTwoMasks.1 = 17 ∧ firstTwoCoords.1 = 17 ∧
      firstTwoMasks.2.size = 17 ∧ firstTwoCoords.2.size = 17 := by
  decide +kernel

#print axioms order_two_first_stage_masks

end EffectiveHeights.RankOne.Sieve


namespace EffectiveHeights.RankOne.Sieve

/-- Sieve soundness conditional only on the meaning of individual mask bits.
Every true input bit retained by each selected mask survives the fold. -/
theorem packedAfter_sound {stages : Array PackedStage} {count i : ℕ} {q : ℤ × ℕ}
    (hi : i < count)
    (keep : ∀ s ∈ stages.toList, ∀ b, selectedMask q s = some b → b.testBit i = true) :
    (packedAfter stages count q).testBit i = true := by
  have preserve (ss : List PackedStage) (bits : ℕ) (hbits : bits.testBit i = true)
      (hs : ∀ s ∈ ss, ∀ b, selectedMask q s = some b → b.testBit i = true) :
      (ss.foldl (packedStep q) bits).testBit i = true := by
    induction ss generalizing bits with
    | nil => exact hbits
    | cons s ss ih =>
      apply ih
      · have hb : bits ≠ 0 := by
          intro h
          subst bits
          simp at hbits
        unfold packedStep
        rw [if_neg (show (bits == 0) ≠ true from
          fun h => hb (Eq.mp (Nat.beq_eq_true_eq bits 0) h))]
        cases hm : selectedMask q s with
        | none => exact hbits
        | some b =>
          rw [Nat.testBit_and, hbits, hs s (by simp) b hm]
          rfl
      · intro s' hm b hsel
        exact hs s' (by simp [hm]) b hsel
  unfold packedAfter
  rw [← Array.foldl_toList]
  apply preserve _ _ _ keep
  simp [Nat.testBit_two_pow_sub_one, hi]

private theorem all_of_batches {α : Type*} {l : List α} {width batches : ℕ}
    {f : α → Bool} (hw : 0 < width) (hl : l.length ≤ batches*width)
    (h : ∀ i : Fin batches, ((l.drop (i.val*width)).take width).all f = true)
    {q : α} (hq : q ∈ l) : f q = true := by
  obtain ⟨n, hn, hget⟩ := List.mem_iff_getElem.mp hq
  have hd : n/width < batches := (Nat.div_lt_iff_lt_mul hw).mpr (lt_of_lt_of_le hn hl)
  let i : Fin batches := ⟨n/width, hd⟩
  have he : n%width + i.val*width = n := by
    dsimp [i]
    simpa [Nat.mul_comm] using Nat.mod_add_div n width
  have hr : n%width < ((l.drop (i.val*width)).take width).length := by
    simp only [List.length_take, List.length_drop, Nat.lt_min]
    constructor
    · exact Nat.mod_lt _ hw
    · omega
  apply List.all_eq_true.mp (h i) q
  exact List.mem_iff_getElem.mpr ⟨n%width, hr, by
    rw [List.getElem_take, List.getElem_drop]
    simpa [Nat.add_comm, he] using hget⟩

private theorem eq_of_zero_beq {n : ℕ} (h : (n == 0) = true) : n = 0 :=
  Eq.mp (Nat.beq_eq_true_eq n 0) h

set_option maxRecDepth 8192 in
private theorem parameters_two_length : (parameters 2 8).length ≤ 6*16 := by
  decide +kernel

private def threeRowLengths : List ℕ :=
  [18,37,13,27,18,24,19,37,10,37,16,26,18,31,13,37,17,22,15,36,
   13,36,19,21,16,36,13,35,15,26,19,33,13,31,19,25,19,37,0,37,
   19,25,19,31,13,33,19,26,15,35,13,36,16,21,19,36,13,36,15,22,
   17,37,13,31,18,26,16,37,10,37,19,24,18,27,13,37,18]

private theorem parameter_three_row_length (i : Fin 77) :
    (parameterRow 3 38 i.val).length = threeRowLengths[i.val]?.getD 0 := by
  fin_cases i <;> decide +kernel

private theorem parameters_three_length : (parameters 3 38).length ≤ 57*32 := by
  have hr : (List.range 77).map (fun i => (parameterRow 3 38 i).length) =
      (List.range 77).map (fun i => threeRowLengths[i]?.getD 0) := by
    apply List.map_congr_left
    intro i hi
    exact parameter_three_row_length ⟨i, List.mem_range.mp hi⟩
  unfold parameters
  rw [List.length_flatMap, hr]
  decide +kernel

set_option maxRecDepth 8192 in
theorem packed_two_empty_at {q : ℤ × ℕ} (hq : q ∈ parameters 2 8) :
    packedAfter packedTwo 2051 q = 0 :=
  eq_of_zero_beq (n := packedAfter packedTwo 2051 q) (all_of_batches
    (l := parameters 2 8) (width := 16) (batches := 6)
    (f := fun q => packedAfter packedTwo 2051 q == 0)
    (by decide) parameters_two_length packed_two_batches hq)

set_option maxRecDepth 8192 in
theorem packed_three_empty_at {q : ℤ × ℕ} (hq : q ∈ parameters 3 38) :
    packedAfter packedThree 7618 q = 0 :=
  eq_of_zero_beq (n := packedAfter packedThree 7618 q) (all_of_batches
    (l := parameters 3 38) (width := 32) (batches := 57)
    (f := fun q => packedAfter packedThree 7618 q == 0)
    (by decide) parameters_three_length packed_three_batches hq)

private theorem no_packed_candidate_of_empty
    {stages : Array PackedStage} {count i : ℕ} {q : ℤ × ℕ} (hi : i < count)
    (keep : ∀ s ∈ stages.toList, ∀ b, selectedMask q s = some b → b.testBit i = true)
    (empty : packedAfter stages count q = 0) : False := by
  have hh := packedAfter_sound hi keep
  simp only [empty, Nat.zero_testBit, Bool.false_eq_true] at hh

theorem no_packed_two_candidate {q : ℤ × ℕ} {i : ℕ} (hi : i < 2051)
    (hq : q ∈ parameters 2 8)
    (keep : ∀ s ∈ packedTwo.toList, ∀ b, selectedMask q s = some b → b.testBit i = true) :
    False :=
  no_packed_candidate_of_empty (stages := packedTwo) (q := q) hi keep (packed_two_empty_at hq)

theorem no_packed_three_candidate {q : ℤ × ℕ} {i : ℕ} (hi : i < 7618)
    (hq : q ∈ parameters 3 38)
    (keep : ∀ s ∈ packedThree.toList, ∀ b, selectedMask q s = some b → b.testBit i = true) :
    False :=
  no_packed_candidate_of_empty (stages := packedThree) (q := q) hi keep (packed_three_empty_at hq)

#print axioms packedAfter_sound
#print axioms no_packed_two_candidate
#print axioms no_packed_three_candidate

end EffectiveHeights.RankOne.Sieve

