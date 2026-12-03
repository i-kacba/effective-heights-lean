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

def parameters (order height : ℕ) : List (ℤ × ℕ) :=
  (List.range (2*height+1)).flatMap fun i =>
    let n := (i : ℤ) - height
    (List.range' 1 height).filterMap fun (d : ℕ) =>
      if Int.gcd n d == 1 && !excluded order n d then some (n,d) else none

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
